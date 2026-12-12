"""Check the llms.txt of every maniva layer.

Some AI assistants read llms.txt before anything else, so each layer's file
must name maniva and keep working links. The layers are read from the
"## Layers" section of maniva's own llms.txt: every repository linked there
through its SKILL.md or AGENTS.md is a layer and must carry an llms.txt.

For each layer the check fetches llms.txt from its default branch, then
confirms that
  - it links maniva's SKILL.md
  - every raw.githubusercontent.com link in it answers 200

Standard library only. Exits 1 and writes a Markdown report to the file
named by the first argument (default llms-report.md) when a check fails.

Usage
    python3 tools/check-llms.py [report.md]
"""
import os
import re
import sys
import urllib.error
import urllib.request

RAW = "https://raw.githubusercontent.com/AgrDataSci"
MANIVA_SKILL = f"{RAW}/maniva/main/SKILL.md"
UA = {"User-Agent": "maniva-llms-check"}


def fetch(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30) as r:
        return r.read().decode("utf-8")


def status(url):
    try:
        req = urllib.request.Request(url, headers=UA, method="HEAD")
        with urllib.request.urlopen(req, timeout=30) as r:
            return r.status
    except urllib.error.HTTPError as e:
        return e.code
    except Exception as e:  # network error, reported as text
        return str(e)


def layers(text):
    """Repositories linked in the Layers section through SKILL.md or AGENTS.md, with their branch."""
    section = text.split("## Layers", 1)[1]
    found = re.findall(r"raw\.githubusercontent\.com/AgrDataSci/([^/]+)/([^/]+)/(?:SKILL|AGENTS)\.md", section)
    return list(dict.fromkeys(found))


def main():
    report_path = sys.argv[1] if len(sys.argv) > 1 else "llms-report.md"
    local = os.path.join(os.path.dirname(__file__), "..", "llms.txt")
    root = open(local, encoding="utf-8").read() if os.path.exists(local) else fetch(f"{RAW}/maniva/main/llms.txt")
    problems = []
    targets = [("maniva", "main", root)] + [(repo, branch, None) for repo, branch in layers(root)]
    for repo, branch, text in targets:
        url = f"{RAW}/{repo}/{branch}/llms.txt"
        if text is None:
            try:
                text = fetch(url)
            except Exception as e:
                problems.append(f"- **{repo}**. No llms.txt at {url} ({e}).")
                continue
        if repo != "maniva" and MANIVA_SKILL not in text:
            problems.append(f"- **{repo}**. llms.txt does not link maniva's SKILL.md.")
        for link in sorted(set(re.findall(r"https://raw\.githubusercontent\.com[^\s)]+", text))):
            code = status(link)
            if code != 200:
                problems.append(f"- **{repo}**. {link} answers {code}.")
        print(f"{repo}: checked")
    if problems:
        with open(report_path, "w", encoding="utf-8") as f:
            f.write("The weekly check of the llms.txt files of maniva found problems.\n\n")
            f.write("\n".join(problems) + "\n\n")
            f.write("Fix the file in the layer named, keeping its Related layers section in step with the maniva README table. "
                    "This issue updates on every run and closes when the check passes.\n")
        print("\n".join(problems))
        sys.exit(1)
    print("all llms.txt files pass")


if __name__ == "__main__":
    main()
