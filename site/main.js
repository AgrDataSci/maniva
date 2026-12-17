// maniva site behaviour: copy buttons, one-click ask links, role tabs, the question router, the home page counts, and the live version.
// Interface messages come from the #i18n block, which the build fills per language.

(function () {
  "use strict";

  var t = {
    copied: "Copied. Paste it into your assistant.",
    copyFail: "Select the text and copy it with your keyboard.",
    citationCopied: "Citation copied.",
    routeTo: "maniva sends this question to ",
    and: " and ",
    commit: "commit",
    layers: { knowledge: "the knowledge base", protocols: "protocols", data: "data", analysis: "analysis" }
  };
  try {
    var block = document.getElementById("i18n");
    if (block) {
      var custom = JSON.parse(block.textContent);
      Object.keys(custom).forEach(function (k) { t[k] = custom[k]; });
    }
  } catch (e) {}
  var root = document.documentElement.getAttribute("data-root") || "";

  // Copy buttons
  document.querySelectorAll("[data-copy]").forEach(function (button) {
    button.addEventListener("click", function () {
      var source = document.querySelector(button.getAttribute("data-copy"));
      var status = button.parentElement.parentElement.querySelector(".copy-status") ||
        button.parentElement.querySelector(".copy-status");
      var text = "value" in source ? source.value : source.textContent.trim();
      var done = function (ok) {
        if (!status) return;
        status.textContent = ok ? t.copied : t.copyFail;
        if (ok && button.getAttribute("data-copy") === "#citation") status.textContent = t.citationCopied;
      };
      if (navigator.clipboard && window.isSecureContext) {
        navigator.clipboard.writeText(text).then(function () { done(true); }, function () { done(false); });
      } else {
        if (source.select) source.select();
        done(false);
      }
    });
  });

  // Question router: highlight the layers that answer the chosen question
  var router = document.querySelector(".router");
  var note = document.querySelector(".route-note");
  var questions = router ? router.querySelectorAll(".q") : [];

  questions.forEach(function (q) {
    q.addEventListener("click", function () {
      var wasOn = q.getAttribute("aria-pressed") === "true";
      questions.forEach(function (other) { other.setAttribute("aria-pressed", "false"); });
      router.querySelectorAll(".layer").forEach(function (l) { l.classList.remove("is-lit"); });

      if (wasOn) {
        router.classList.remove("is-routing");
        note.textContent = "";
        return;
      }

      q.setAttribute("aria-pressed", "true");
      router.classList.add("is-routing");
      var wanted = q.getAttribute("data-layers").split(" ");
      wanted.forEach(function (key) {
        var row = router.querySelector('.layer[data-layer="' + key + '"]');
        if (row) row.classList.add("is-lit");
      });
      var list = wanted.map(function (k) { return t.layers[k]; });
      var phrase = list.length > 1 ? list.slice(0, -1).join(", ") + t.and + list[list.length - 1] : list[0];
      note.textContent = t.routeTo + phrase + ".";
    });
  });

  // One-click ask: open the assistant with the maniva link and the question already typed
  var askBase = { claude: "https://claude.ai/new?q=", chatgpt: "https://chatgpt.com/?q=" };
  document.querySelectorAll("[data-ask][data-prompt]").forEach(function (a) {
    var base = askBase[a.getAttribute("data-ask")];
    if (!base) return;
    var prompt = a.getAttribute("data-prompt").replace(/^(https:\/\/github\.com\/AgrDataSci\/maniva)\s+/, "$1\n\n");
    a.href = base + encodeURIComponent(prompt);
    a.target = "_blank";
    a.rel = "noopener";
  });

  // Role tabs
  var tabs = document.querySelectorAll('.role-tabs [role="tab"]');
  var select = function (tab) {
    tabs.forEach(function (t) {
      var on = t === tab;
      t.setAttribute("aria-selected", on ? "true" : "false");
      t.tabIndex = on ? 0 : -1;
      var panel = document.getElementById(t.getAttribute("aria-controls"));
      if (panel) panel.hidden = !on;
    });
  };
  tabs.forEach(function (tab, i) {
    tab.addEventListener("click", function () { select(tab); });
    tab.addEventListener("keydown", function (e) {
      var next = e.key === "ArrowRight" ? tabs[(i + 1) % tabs.length] : e.key === "ArrowLeft" ? tabs[(i - 1 + tabs.length) % tabs.length] : null;
      if (next) { e.preventDefault(); select(next); next.focus(); }
    });
  });

  // Section tabs: reading progress and the section in view
  var subnav = document.querySelector(".subnav");
  if (subnav) {
    var bar = subnav.querySelector(".subnav-progress");
    var links = Array.prototype.slice.call(subnav.querySelectorAll("a[href^='#']"));
    var onScroll = function () {
      var doc = document.documentElement;
      var max = doc.scrollHeight - window.innerHeight;
      if (bar) bar.style.width = (max > 0 ? Math.min(100, (window.scrollY / max) * 100) : 0) + "%";
      var here = null;
      links.forEach(function (a) {
        var sec = document.querySelector(a.getAttribute("href"));
        if (sec && sec.getBoundingClientRect().top < 120) here = a;
      });
      links.forEach(function (a) { a.classList.toggle("is-here", a === here); });
    };
    window.addEventListener("scroll", onScroll, { passive: true });
    onScroll();
  }

  // Home page counts from counts.json, deployed with the site. The numbers in the page are the fallback.
  if (document.querySelector("[data-count]")) {
    fetch(root + "counts.json")
      .then(function (r) { if (!r.ok) throw new Error(); return r.json(); })
      .then(function (c) {
        document.querySelectorAll("[data-count]").forEach(function (el) {
          var path = el.getAttribute("data-count").split(".");
          var v = c[path[0]] && c[path[0]][path[1]];
          if (typeof v === "number") el.textContent = v >= 1000 && path[1] !== "since" ? v.toLocaleString(document.documentElement.lang || "en") : String(v);
        });
      })
      .catch(function () {});
  }

  // Live version from version.json on main, with the copy deployed alongside the site as fallback
  var show = function (v) {
    if (!v || !v.version) return;
    document.querySelectorAll("[data-version]").forEach(function (el) { el.textContent = v.version; });
    if (v.commit) {
      document.querySelectorAll("[data-commit]").forEach(function (el) {
        el.innerHTML = ", " + t.commit + " <a href=\"https://github.com/AgrDataSci/maniva/commit/" + v.commit + "\">" + v.commit.slice(0, 7) + "</a>";
      });
    }
  };
  fetch("https://raw.githubusercontent.com/AgrDataSci/maniva/main/version.json", { cache: "no-store" })
    .then(function (r) { if (!r.ok) throw new Error(); return r.json(); })
    .catch(function () { return fetch(root + "version.json").then(function (r) { return r.json(); }); })
    .then(show)
    .catch(function () {});
})();
