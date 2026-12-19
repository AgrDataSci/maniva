<!-- badges: start -->
[![ProjStatus](https://www.repostatus.org/badges/latest/active.svg)](https://www.repostatus.org/#active)
[![Lifecycle](https://img.shields.io/badge/lifecycle-experimental-orange.svg)](https://lifecycle.r-lib.org/articles/stages.html#experimental)
[![License](https://img.shields.io/badge/license-CC%20BY%204.0-blue.svg)](https://creativecommons.org/licenses/by/4.0/)
[![History verified](https://github.com/AgrDataSci/maniva/actions/workflows/verify-history.yml/badge.svg)](PROVENANCE.md)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24011051.svg)](https://doi.org/10.5281/zenodo.24011051)
<!-- badges: end -->

<p align="center"><img src="docs/logo/maniva-logo-horizontal.svg" alt="maniva" width="380"></p>

# maniva

*An open commons for agricultural research*

Visit the website at [maniva.cgiar.org](https://maniva.cgiar.org/).

> Kauê de Sousa, Marie-Angélique Laporte, Brayden Youngberg, Almendra Cremaschi, Rachel Chase, Mathieu Rouard, Valentin Guignon, Jacob van Etten

Agricultural research produces papers, protocols, data and code, but they sit in separate places with nothing linking them. Using them well takes an insider, someone who knows which paper backs a method, which protocol produced a dataset and which script analyses it. Breeders in national programmes, students, modellers, other research teams and funders have to ask that insider. AI assistants fill the gap with generic or invented answers. maniva links these assets and documents them so that anyone, and any AI assistant, can use them without the insider.

maniva makes each asset AI-ready, which means each one comes with a lightweight skill that tells an AI assistant what the asset contains, how to use it and how to cite it. A breeder can ask how many farms a tricot trial needs, get the answer from published evidence, follow the matching protocol and load the open data behind it. An agronomist can ask what mulching did to maize yields in East Africa and get the published studies behind the answer. Both happen in one conversation.

## Use it

You need no installation and no code.

1. Copy this link.
   ```text
   https://github.com/AgrDataSci/maniva
   ```
2. Paste it into Claude or ChatGPT, on the website or the phone app. These are the assistants we test maniva with. Gemini and Copilot give weaker answers for now, and others such as DeepSeek are untested. If you try one, [tell us how it went](https://docs.google.com/forms/d/e/1FAIpQLSfEV-ACWzNHEGawA_L97bf2nCP_tdHEGPMYFJTyaBGNUCodxg/viewform).
3. Ask your question in your own words, for example "Which sweetpotato varieties did farmers in Ghana prefer, and how sure can we be?"

The assistant answers from the published evidence, protocols, data and analysis in maniva, says which part each statement comes from, and links the sources. When it computes a result, it shows the code it ran. Weather and soil data need a one-time connector, explained in [environment-data](https://github.com/AgrDataSci/environment-data#what-you-need). The [glossary](GLOSSARY.md) explains the words used across maniva, such as layer, skill and connector.

Something wrong or missing? [Open an issue](https://github.com/AgrDataSci/maniva/issues/new/choose) with one of its forms, so the answer helps the next person too. If you have no GitHub account, or the matter is private, write to [k.desousa@cgiar.org](mailto:k.desousa@cgiar.org).

**AI assistants.** Read [`AGENTS.md`](AGENTS.md), then [`SKILL.md`](SKILL.md). They route the question to the right layer and load only what it needs.

---

*The rest of this page is for people who want to know how maniva is built, or who work with its files and code directly.*

## Skills and plugins

The same link keeps working as layers are added. Every skill is plain markdown, so any AI tool can read it, starting from the `SKILL.md` of the layer you need.

**In Claude.** Upload this repository's `SKILL.md` as a skill to reach every layer from one place, or download the skill of a single layer from its repository. Each skill loads only a small index and opens detailed files when a question needs them.

**In Claude Code.** This repository will become a plugin marketplace, so a single command installs every layer. Until then, clone the layer repositories into your skills directory.

## The repositories

maniva belongs to the Alliance of Bioversity International and CIAT, a CGIAR research organization. It covers five domains side by side.

- **On-farm testing.** tricot (triadic comparison of technology options) trial data on more than 30 crops in more than 25 countries since 2011, with standard operating procedures in several languages and a body of peer-reviewed evidence.
- **Environment.** Daily rainfall (CHIRPS), temperature (CHIRTS, AgERA5), elevation and soil (SoilGrids) for any point.
- **Socioeconomic.** Published household surveys, starting with RHoMIS, that describe who farms around a place.
- **Agronomy.** Published experiments on farming practices, starting with ERA, and carob next.
- **Agrobiodiversity.** Trees, crops and livestock, starting with trees measured one by one on farms in Honduras and Nicaragua.

The data domains link to each other by place, through link tables that every layer writes in the same format. Breeding data and further domains join as they meet the same standards. maniva grew out of ten years of tricot research, which set the pattern every layer follows.

<p align="center"><img src="docs/coverage-map.png" alt="World map in the Equal Earth projection showing where the data of maniva come from, in 64 countries. Sky blue squares mark ERA experiment sites in agronomy-data, mostly in Africa and Latin America. Blue circles mark RHoMIS households in socioeconomic-data, in Africa, South and Southeast Asia and Latin America. Vermillion diamonds mark tricot trial sites in tricot-data, in East and West Africa, India and Central America. Green triangles mark tree plots in tree-data, in Honduras and Nicaragua." width="900"></p>

The map shows where the data come from. Each mark is a 0.5 degree cell that holds at least one record with coordinates, and each product keeps its colour and shape in every maniva map. [`tools/coverage-map.py`](tools/coverage-map.py) redraws it from the files the layers publish.

Each layer lives in its own repository, with its own versions, license and DOI. This repository links them.

| Repository | Layer | What it holds | Status |
|---|---|---|---|
| [tricot-knowledge-base](https://github.com/AgrDataSci/tricot-knowledge-base) | Literature | Verified cards for the open-access tricot literature, with an expert skill | Active, skill available |
| [tricot-protocols](https://github.com/AgrDataSci/tricot-protocols) | Methods | Standard operating procedures, surveys and trait metadata, in five languages | Available, skill planned |
| [tricot-workshop](https://github.com/AgrDataSci/tricot-workshop) | Methods | Open materials for the Experimental Design Workshop, design of agricultural and food experiments with farmers and consumers. Session slides draw on every layer, and the [site](https://agrdatasci.github.io/tricot-workshop/) shows them | Active, skill available |
| [tricot-data](https://github.com/AgrDataSci/tricot-data) | Data | Harmonized trial data in JSON and Parquet, archived on Zenodo | Available, skill available |
| [environment-data](https://github.com/AgrDataSci/environment-data) | Data | Daily weather, elevation and soil properties for any point, from CHIRPS, CHIRTS, AgERA5, Copernicus DEM and SoilGrids, as agent skills | Active, skill available |
| [socioeconomic-data](https://github.com/AgrDataSci/socioeconomic-data) | Data | Who farms around a place, from published household surveys redistributed as small tables, starting with RHoMIS (53,144 farm households in 33 countries), and household surveys of tricot trial participants linked to their trial sites. Each dataset keeps the credit and license of its producers. Agent skills match the households to trial sites or any other points | Active, skill available |
| [agronomy-data](https://github.com/AgrDataSci/agronomy-data) | Data | Published evidence on farming practices, redistributed as analysis-ready tables, starting with ERA, the Evidence for Resilient Agriculture compendium (198,310 observations from 2,916 studies in 57 countries, CC BY 4.0), with carob on the way. Each ERA site is linked by place to tricot trial sites and RHoMIS households. Each dataset keeps the credit and license of its producers | Active |
| [tree-data](https://github.com/AgrDataSci/tree-data) | Data, agrobiodiversity | Trees on farms and in forests, measured one tree at a time and followed over the years. The first dataset holds permanent sample plots in coffee and cocoa agroforestry, silvopastoral systems and living fences of Honduras and Nicaragua, 2010 to 2014 (1,046 trees in 30 plots). Each dataset keeps its own license and is cited through its papers | Under construction, skill available |
| cropdiversity-data | Data, agrobiodiversity | Crop diversity, starting with genebank passport data | Planned |
| livestock-data | Data, agrobiodiversity | Livestock diversity | Planned |
| [tricot-analysis-workflows](https://github.com/AgrDataSci/tricot-analysis-workflows) | Analysis | The team's analytical approaches, as curated use cases with decision records on methods and their limits, including how trial data link with climate, soil and other environmental data. R scripts are the source of truth, and every use case but one carries a Python translation checked against R | Active, skill available |
| [gosset](https://github.com/AgrDataSci/gosset), [ClimMobTools](https://github.com/AgrDataSci/ClimMobTools), [climatrends](https://github.com/AgrDataSci/climatrends), [chirps](https://github.com/AgrDataSci/chirps) and [ClimMob-analysis](https://github.com/AgrDataSci/ClimMob-analysis) | Analysis | The R packages the workflows run on, for ranking models, ClimMob data, climate indices and rainfall, plus the workflow behind ClimMob reports | Active, packages on CRAN, report workflow on GitHub |
| [pyPlackettLuce](https://github.com/AgrDataSci/pyPlackettLuce), [pygosset](https://github.com/AgrDataSci/pygosset), [pyclimatrends](https://github.com/AgrDataSci/pyclimatrends) and [pyClimMobTools](https://github.com/AgrDataSci/pyClimMobTools) | Analysis | Python ports of the R packages PlackettLuce, gosset, climatrends and ClimMobTools, for people and AI agents that cannot run R. Each mirrors its R package function by function and is tested against values computed in R | Experimental, installed from GitHub |
| [maniva-reports](https://github.com/AgrDataSci/maniva-reports) | Analysis | The report standard, page layout and R workflow that turn trial data into technical reports, annual reports for CGIAR and PRMS and key result stories, delivered as PDF and Word, machine-readable for CGIAR reporting tools | Under construction, skill available |
| [template-repo-data-analysis](https://github.com/AgrDataSci/template-repo-data-analysis) | Analysis | A template for FAIR and reproducible analysis projects, with decision records, tests and provenance linking outputs to data, protocols and evidence | Active, skill available |

## How it works

```
                                    maniva
                    (index of the layers, one entry point)
                                       │
       ┌────────────────┬──────────────┴────┬───────────────────────────────────────┐
       │                │                   │                                       │
knowledge base      protocols             data                                  analysis
 what we know     how we do it        what we found                       how we reason with it
                                            │                                       │
    ┌────────────┬───────────┬──────────────┼───────────────┬────────────┐          │
    │            │           │              │               │            │          │
 on-farm     breeding    agronomy     environmental  socio-economic   agrobio-      │
 testing                     ERA      CHIRPS, CHIRTS,  RHoMIS, trial   diversity     │
 tricot                  carob next       soil          surveys       trees first   │
available      under      available     available       available     started       │
            development                                                             │
    │            │           │              │               │            │          │
    └────────────┴───────────┬──────────────┴───────────────┴────────────┘          │
                             │                                                      │
                        shared keys                                                 │
                     what, where, when                                              │
                             │                                                      │
                             │              ┌───────────────┬───────────────┬───────┴───────┐
                             │              │               │               │               │
                             └────────► workflows       packages        template         reports
                                      use cases and    R, with       reproducible   technical and
                                    decision records  Python ports    FAIR projects  annual reports
```

Each layer holds one repository per domain, and repositories are named by their domain, so the tricot repositories keep their names as other domains join. A domain adds a repository to a layer only when it has that kind of content, and most domains will add data and workflows alone.

The data layer grows by domain. On-farm testing with tricot, environment, socio-economic and agronomy data are available today, and agrobiodiversity has started with tree data. Agrobiodiversity is one domain with three sub-layers, trees (tree-data), crops (cropdiversity-data, starting with genebank passport data) and livestock (livestock-data). Each is its own repository, and a question on agrobiodiversity goes to one sub-layer or to all of them. Agronomy data are available in agronomy-data, starting with ERA, published experiments on farming practices, and carob comes next. Breeding data are under development, and will live in their own repository that also works on its own. The socio-economic and agronomy layers redistribute published household surveys and experiments, so the credit and the license stay with the people who produced them, and they link to tricot trial sites by place. The trees sub-layer publishes measurements of trees on farms and in forests, and each dataset is cited through the papers that first used it. The domains connect through shared keys, what was tested, where and when. Where joins by place through link tables that every data layer writes in the same format, with shared criteria of 1 km, 5 km and the same 0.1° cell, as [`docs/design/cross-layer-links.md`](docs/design/cross-layer-links.md) describes. A fourth key for the participant or household is proposed. The analysis workflows hold the use cases that join the domains.

### Agrobiodiversity

Agrobiodiversity is one data domain with three sub-layers. Each keeps its own repository, version, license and citation, and works on its own.

| Sub-layer | Repository | What it holds | Status |
|---|---|---|---|
| Trees | [tree-data](https://github.com/AgrDataSci/tree-data) | Trees on farms and in forests, measured one tree at a time over the years | Under construction, skill available |
| Crops | cropdiversity-data | Crop diversity, starting with genebank passport data, such as the accessions compiled in [crop-trust-niches](https://github.com/AgrDataSci/crop-trust-niches) | Planned |
| Livestock | livestock-data | Livestock diversity, species and breeds | Planned |

The router in `SKILL.md` sends a question on one group to its sub-layer, and a question across groups, such as how diverse a farm or a landscape is, to every sub-layer it needs. The answer keeps the rules, license and citation of each. While a sub-layer is not published, the assistant says so and does not fill the gap from memory.

The sub-layers join on the same shared keys as the rest of the data layer. Where is WGS84 coordinates and administrative units, when is the date of the survey or the collection, and what is the taxon. A common taxonomic backbone for the three sub-layers, and a breed list for livestock, are open points to settle before livestock-data starts.

Passport data describe genebank accessions and where they were collected. They show diversity conserved ex situ, not what farmers grow today, so maniva never presents them as on-farm diversity.

The key called what depends on a common identity for germplasm. The design, and the points open for discussion with partners, are in [`docs/design/germplasm-integration.md`](docs/design/germplasm-integration.md). How the suite stays readable for AI assistants as the data grow, including a proposed agent layer of trial cards and CSV files, is in [`docs/design/agent-access-and-scale.md`](docs/design/agent-access-and-scale.md).

The layers connect through shared identifiers. A paper card names the dataset its findings rest on, a dataset names the protocol that produced it, and protocols and data share trait definitions from the Crop Ontology. An assistant can follow those links from a finding to the trials behind it.

The analysis layer has four parts. The workflows say which method to use and why, in R with a Python translation checked against R, the R packages run it, and their Python ports run it for agents and wherever R is not available, the template packages a new analysis so others can rerun, trace and cite it, and maniva-reports turns the results into technical and annual reports. Every request for a report goes through maniva-reports, which sets the sections, the layout, the CGIAR reporting fields and the statement that the report was generated with AI through maniva. The template draws on the other layers too, since its provenance entries link each output to the data, protocol and evidence behind it.

## Principles

- **One repository per layer.** Each stays the single source of truth and keeps its own citation and DOI. Nothing is copied into this repository.
- **The same skeleton everywhere.** Every layer has a `SKILL.md`, a `README.md`, a `CITATION.cff` and a `LICENSE`.
- **Light skills.** Skills travel between users, so they load a short index first and detailed files only on demand. Large source files stay in the repository, out of the skill.
- **Verified content.** Numbers are checked against their sources and carry their primary citation. Uncertainty and disagreement are stated, not smoothed over.
- **History is never rewritten.** Corrections are new commits logged in [`CHANGELOG.md`](CHANGELOG.md), and anyone can check our history against an independent archive. See [`PROVENANCE.md`](PROVENANCE.md).
- **Open by default.** Content is released under open licenses, and every skill tells the user how to cite the work it draws on.

## Add a layer

1. Create the repository with the shared skeleton.
2. Write a `SKILL.md` with a short description of when to use it, instructions for the assistant, and an index of the detailed files.
3. Keep the skill under about 20 KB of index, with detail in files opened on demand.
4. Add the repository to the table above, to the routing table in `SKILL.md` and to `llms.txt`.

[`metadata/layer-guidance.md`](metadata/layer-guidance.md) says what each layer should document so that claims can be traced back to their sources.

## Why maniva?

maniva is pronounced ma-NEE-va. The word comes from Old Tupi *mani'yba*, the stem of the manioc plant. Cassava is propagated from these stem cuttings, and each one carries the potential for new growth. The crop began in South America and travelled from the Amazon to Africa and Asia, adapting to new environments on the way. maniva is meant to work the same way, so that knowledge developed in one place can take root, adapt and create value elsewhere. Cassava is also one of the crops in the trial data. The full reasoning, and the other names we considered, are in [`metadata/naming.md`](metadata/naming.md).

Rooted in biodiversity. Growing through collaboration.

## Cite

To cite this documentation as a whole, use [`CITATION.cff`](CITATION.cff).

> de Sousa K, Laporte MA, Youngberg B, Cremaschi A, Chase R, Rouard M, Guignon V, van Etten J (2026). maniva. An open commons for agricultural research. Version 1.0.0. https://doi.org/10.5281/zenodo.24011051

This DOI always resolves to the latest version. To cite one version exactly, use its own DOI on Zenodo. Version 1.0.0 is https://doi.org/10.5281/zenodo.24011052.

When you use a specific layer, cite that repository too, and cite the original papers for any finding.

## License

Documentation in this repository is released under [CC BY 4.0](LICENSE), with rights held by the International Plant Genetic Resources Institute (Bioversity International). Across the suite, data are released under CC0 1.0, software under the MIT License, and documentation, protocols and methods under CC BY 4.0.
