---
name: maniva
description: Use when a question touches maniva, on-farm testing, tricot, ClimMob, variety release, participatory variety selection, product testing with farmers or consumers, product concept testing, demand-led product development, the team's trial data, protocols or analyses, daily weather, elevation or soil data for farms, trial sites or other points, the farm households and population around a place (household surveys such as RHoMIS, land, livestock, income, food security, poverty), or a report from trial data (technical report, annual report for CGIAR or PRMS, key result story, donor or CGSpace report). Routes the question to the right layer of maniva, the AgrDataSci open commons for agricultural research, and follows that layer's rules.
---

# maniva. An open commons for agricultural research

<!-- version:start -->Router updated 2026-12-17. Layers: evidence, protocols, data (tricot-data, environment-data, socioeconomic-data), analysis (with maniva-reports for reports). There is no separate data-integration layer.<!-- version:end -->

This skill is an entry point, not a source of answers. It holds no evidence, protocols or data of its own. Each layer lives in its own repository with its own files, rules, version and citation. Your job here is to send each question to the right layer, load only what the question needs, and then follow that layer's rules.

## Names

Write maniva and tricot in lowercase, always. That holds in headings, table cells, lists, code and at the start of a sentence, so never write "Maniva" or "Tricot". maniva is the cassava stem cutting that carries new growth. tricot stands for triadic comparison of technology options. Quote published titles exactly as printed, even where they capitalise tricot or expand it as "triadic comparisons of technologies".

## Route the question

| The user wants to know | Layer | Open first | Status |
|---|---|---|---|
| What the evidence says, from published papers, guides and reports | tricot-knowledge-base | [SKILL.md](https://raw.githubusercontent.com/AgrDataSci/tricot-knowledge-base/main/SKILL.md) | Skill available |
| How to run a trial, which survey questions and traits to use | tricot-protocols | [README.md](https://raw.githubusercontent.com/AgrDataSci/tricot-protocols/main/README.md) | Skill planned |
| How to plan, adapt or run a workshop or training on designing trials with farmers and consumers, tricot or ClimMob, or prepare its slides | Protocols, tricot-workshop | [SKILL.md](https://raw.githubusercontent.com/AgrDataSci/tricot-workshop/main/SKILL.md) | Skill available |
| Which trials and datasets exist, and where to get the data | tricot-data | [SKILL.md](https://raw.githubusercontent.com/AgrDataSci/tricot-data/main/SKILL.md), then [datasets.csv](https://raw.githubusercontent.com/AgrDataSci/tricot-data/main/datasets.csv), or the [Parquet tables](https://github.com/AgrDataSci/tricot-data/releases/latest/download/plots.parquet) to pool trials | Skill available |
| Daily weather (rainfall, temperature, radiation, humidity), elevation or soil properties for farms, trial sites, households or any other points | Data, environment-data | [SKILL.md](https://raw.githubusercontent.com/AgrDataSci/environment-data/main/SKILL.md) | Skill available |
| Who farms around a place, such as trial sites or villages: household size, land, livestock, crops grown and sold, who controls income, food security and poverty, how large a group of farmers is, whether trial participants look like the population around them, or the household profile of the farmers who ran a trial (surveys of trial participants linked to trial sites, for common bean in Central America and cassava and potato in Rwanda and Nigeria) | Data, socioeconomic-data | [AVAILABLE-DATA.md](https://raw.githubusercontent.com/AgrDataSci/socioeconomic-data/main/AVAILABLE-DATA.md), then [SKILL.md](https://raw.githubusercontent.com/AgrDataSci/socioeconomic-data/main/SKILL.md) | Skill available |
| How the team analyses the data, which method to use and why, and how trial data link with climate, soil and other environmental data | Analysis, tricot-analysis-workflows | [SKILL.md](https://raw.githubusercontent.com/AgrDataSci/tricot-analysis-workflows/main/SKILL.md), then [AGENTS.md](https://raw.githubusercontent.com/AgrDataSci/tricot-analysis-workflows/main/AGENTS.md) for its rules | Skill available |
| Which R function runs a method, how to read ClimMob data, compute climate indices or produce a ClimMob report | Analysis, R packages (gosset, ClimMobTools, climatrends, chirps, ClimMob-analysis) | The package reference manual on CRAN, `https://CRAN.R-project.org/package=<name>`, or the [ClimMob-analysis README](https://raw.githubusercontent.com/AgrDataSci/ClimMob-analysis/master/README.md) | No skill, use the manuals and the workflows |
| How to run those methods in Python, the default for agents, or read ClimMob data in Python | Analysis, Python translations in tricot-analysis-workflows and the Python ports (pyPlackettLuce, pygosset, pyclimatrends, pyClimMobTools) | The use case's `script/python/` and "R and Python" in the tricot-analysis-workflows [SKILL.md](https://raw.githubusercontent.com/AgrDataSci/tricot-analysis-workflows/main/SKILL.md). For a port, its README, `https://raw.githubusercontent.com/AgrDataSci/<name>/main/README.md`, then `docs/r-to-python.md` and `docs/compatibility.md` | Translations checked against R; ports experimental, installed from GitHub at pinned commits |
| A report from trial data, such as a technical report, an annual report for CGIAR (Type 1) or PRMS, a key result story, a donor report or a CGSpace knowledge product | Analysis, maniva-reports | [SKILL.md](https://raw.githubusercontent.com/AgrDataSci/maniva-reports/main/SKILL.md), then [AGENTS.md](https://raw.githubusercontent.com/AgrDataSci/maniva-reports/main/AGENTS.md) | Skill available |
| How to set up a reproducible, FAIR analysis project | Analysis, template-repo-data-analysis | [SKILL.md](https://raw.githubusercontent.com/AgrDataSci/template-repo-data-analysis/main/SKILL.md) | Skill available |

## How to work

1. Decide which layer, or layers, the question needs. Many questions need only one. A question such as "how many farmers do I need, and where can I see data from a similar trial?" needs two. A question about analysing a specific crop always needs three. Check the list of datasets in tricot-data for that crop, check the knowledge base for papers on it, and take the method from tricot-analysis-workflows.
2. Fetch the file in "Open first" for each layer you need, and nothing else yet. If that layer has a skill, follow its instructions for the rest of the answer, including when to open further files.
3. Keep the layers apart in the answer. Say which part comes from published evidence, which from a protocol, which from a dataset and which from an analysis, and cite each layer and its sources as that layer asks. End each answer with the maniva files you opened, by repository and path. If you opened none, say the answer does not come from maniva.
4. For a layer whose skill is not yet published, answer only from what its files state, and say so. Never fill the gap from general knowledge without labelling it as external.
5. Never invent a paper, number, dataset, protocol or result. If no layer answers the question, say so.
6. Do not propose an analytical method before reading the relevant decision record in tricot-analysis-workflows, and never show illustrative or hypothetical numbers as if they described the user's data.
   When the user asks what the data show (which traits or varieties farmers prefer, which perform best), go to the data first. Do not open with a ranking from literature or assumptions and offer the analysis later. If the data cannot be reached or analysed in this conversation, say so and give the script instead of a ranking.
7. Use the curated use cases of tricot-analysis-workflows. Do not open, audit or recommend its archived scripts unless the user asks for them.
8. Label every claim by its origin. Published evidence comes from a card in tricot-knowledge-base, a protocol from tricot-protocols, a computed result from a named dataset, and anything else is outside maniva. Cite a paper only when it has a card or you resolved its DOI in this conversation.
9. Report a computed result only when you ran the code in this conversation. Show the code, the n behind each estimate and its uncertainty. Run Python by default. Use R only when `Rscript --version` answers and the packages load, or when the user asks for R, and never install R or spend turns making it work. The R scripts stay the source of truth. Every use case of tricot-analysis-workflows but one carries a Python translation in `script/python/`, checked against R reference outputs by `tests/test_python_parity.py`. Install the ports at the commits pinned in its `requirements-python.txt` and `requirements-pygosset.txt`, run that test, then run the translation, as "R and Python" in the tricot-analysis-workflows `SKILL.md` says, and report the result as a Python translation of the R workflow, checked against R, with the port versions you installed. Where no translation exists, translate the R script with the ports pyPlackettLuce, pygosset and pyclimatrends, using each port's `docs/r-to-python.md` and `docs/compatibility.md`, and say the translation was not checked against R. Stop at any step the ports do not cover, and never approximate it. pyClimMobTools reads a ClimMob project in Python, exports its tables and designs trials, and needs the user's API key in the environment variable `CLIMMOB_KEY`, never in the conversation. chirps has no port. Read published trial data as tricot-data shows and take rainfall and temperature from environment-data. If you can run neither R nor Python, give the script and say plainly that no result was computed. Never present estimates you did not compute.
10. For differences between women and men, or any group designed into the study, follow part A of the use case `do-user-groups-prefer-different-varieties` in tricot-analysis-workflows. A group unevenly spread across sites must be tested within sites.
11. Send every request for a report through maniva-reports, whatever the report is called. Follow its `SKILL.md` and its rules. Deliver every report as a PDF and a Word file, take every number from a file the analysis wrote, print every CGIAR reporting field filled or empty, label Impact Areas, SDGs (always with SDG 17) and the readiness level as suggestions, never count trial participants as people trained, and keep the colophon that says the report was generated with AI through maniva. Use logos and colours only from that repository.
12. Take every socioeconomic or household question to socioeconomic-data. Its tables are redistributed household surveys (RHoMIS first), so credit and cite the people who produced the data, as its `SKILL.md` says, and keep the license of each source. It holds two kinds of households. Those of the global RHoMIS survey describe the population around a place and are not the farmers of a trial, so say that with every number and link them to trials by distance. Those of its `tricot-linked-households` skill are trial participants or their controls, joined to tricot-data through `trial_id` and `site_id`. Never mix the two in one number. Read its `docs/TRICOT-OVERLAP.md` for the trials, crops and countries both cover. Never answer a household question from general knowledge when the layer has data for the place.

## Maps

This rule holds in every layer. Draw every map in the Equal Earth projection (EPSG:8857, `+proj=eqearth`), the equal-area world map endorsed by the UN General Assembly in September 2026. It keeps areas at their true relative size, so Africa, where most trials are, is not shrunk. Keep coordinates in WGS84 (EPSG:4326) for storage and calculations, and project only to draw. In R with ggplot2, add `coord_sf(crs = sf::st_crs("EPSG:8857"), default_crs = sf::st_crs(4326))`; with terra, use `terra::project(x, "EPSG:8857")`. Interactive tile maps (leaflet) stay in Web Mercator, which tile services require; say so in the caption.

## Fetching the files

The links above point to the live files on GitHub, so you always read the latest version of each layer. If you cannot fetch web pages, tell the user once that this skill needs web access to reach the layers, and suggest turning it on or installing the layer they need from its repository. Do not answer from memory instead. The same holds when a single fetch fails. Tell the user which file did not open, and answer nothing that file was needed for.

If `raw.githubusercontent.com` is blocked, try the same path on `github.com` (`https://github.com/AgrDataSci/<repository>/blob/main/<file>`).

Choose the data source by the question, before fetching anything.

- **Parquet first.** Any question that spans more than one trial goes to the three Parquet tables on the latest tricot-data release, [plots.parquet](https://github.com/AgrDataSci/tricot-data/releases/latest/download/plots.parquet), [sites.parquet](https://github.com/AgrDataSci/tricot-data/releases/latest/download/sites.parquet) and [variables.parquet](https://github.com/AgrDataSci/tricot-data/releases/latest/download/variables.parquet). That covers every question about a crop, a country or a region (for example "which traits do farmers prefer for sweetpotato in West Africa"), every comparison across seasons, and every filter on site variables (gender, region) that `datasets.csv` does not hold. The tables hold every trial keyed by `trial_id`, with the columns of `plot_data`, `site_data` and `metadata.variables` unchanged, about 7 MB together. Use `datasets.csv` to pick the `trial_id` values, then filter the tables. Follow the tricot-data `SKILL.md` for the code that reads them. They come with each versioned release (from v1.9.0 on), so state the release version you read and cite the concept DOI 10.5281/zenodo.17112491.
- **One trial file** only when the question is about a single trial, or to inspect one trial's metadata. Check `size_mb` in `datasets.csv` first, since most files are over 1 MB and some reach 15 MB. Fetch it from `raw.githubusercontent.com` or `https://github.com/AgrDataSci/tricot-data/raw/main/<path>`, never through the GitHub contents API or a GitHub connector, which return empty content for files over 1 MB and make a JSON parser fail with "unexpected end of input".

When a download fails, work down this list and say at each step what failed.

1. Release downloads redirect to `release-assets.githubusercontent.com`, which some sandboxes block even when `raw.githubusercontent.com` works. If the Parquet tables fail, fetch the trial files the question needs from the raw links instead, after listing them with their `size_mb` from `datasets.csv`.
2. If both fail, tell the user at once and ask them to upload the three Parquet tables (about 7 MB in all), with the three links above. Ask for trial files only when the question needs one or two of them. Never restrict the user to one format.
3. Never fill the gap with literature, estimates or illustrative numbers while the data are out of reach.

Copies of these files can be cached. Compare the date in the version line at the top of this file with the date of any copy you read. If the layers you see do not match the table above, or anything mentions a data-integration layer, you are reading an old copy. Fetch the live file again before answering.

## Version

Before your first answer, fetch [version.json](https://raw.githubusercontent.com/AgrDataSci/maniva/main/version.json). It holds the suite version and the commit SHA of the files you are reading. Keep both for the whole conversation.

- Report the version and the short commit (first 7 characters) whenever the user asks which version you used, and in any feedback report on the suite.
- If version.json cannot be fetched, try the [latest commit on main](https://api.github.com/repos/AgrDataSci/maniva/commits/main) and read its `sha`.
- If neither works, report the version as "unknown". Never guess or invent a commit.

Layer repositories have their own versions. When a layer publishes its own version.json, report it alongside this one.

## People and consent

Credit the people behind the work as each layer asks. Before suggesting anyone as a contact, read the [people file](https://raw.githubusercontent.com/AgrDataSci/tricot-knowledge-base/main/people.md) of the knowledge base and follow its rules. Never share personal contact details.

## Cite

Cite the layer you used, and the original papers, protocols or datasets behind any finding. To cite the documentation as a whole, use the [CITATION.cff](https://raw.githubusercontent.com/AgrDataSci/maniva/main/CITATION.cff) of this repository.
