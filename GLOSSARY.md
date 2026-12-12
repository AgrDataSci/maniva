# Glossary

Plain explanations of the words used across maniva and its repositories. You do not need any of them to use maniva. Copy the link, paste it into an AI assistant and ask your question.

## Using maniva

**AI assistant.** A program you talk to in your own words, such as Claude or ChatGPT, on a website or a phone app. It reads what you give it, such as a link, and answers. maniva is tested with Claude and ChatGPT. Gemini and Copilot give weaker answers for now, and others such as DeepSeek are untested.

**Link.** The web address of maniva, `https://github.com/AgrDataSci/maniva`. Pasting it into an assistant lets the assistant read maniva and follow it to the right papers, protocols, data and code.

**Web search.** A setting in the assistant that lets it open web pages. maniva needs it, because the assistant has to open the link. If the assistant says it cannot open the link, turn on web search in its settings.

**Connector.** A small add-on that lets an assistant fetch data from outside, such as daily weather for your trial sites. You add it once, in two minutes, with one web address. Only the weather, soil and elevation data need it. [How to add it](https://github.com/AgrDataSci/environment-data#what-you-need).

**Repository.** A folder of files on GitHub, with every change recorded. Each part of maniva is one repository, for example tricot-data for the trial data.

**Layer.** One kind of content in maniva. There are four, what we know (published evidence), how we do it (protocols), what we found (data) and how we reason with it (analysis).

**Skill.** A short instruction file, `SKILL.md`, that tells an assistant what a repository holds and how to use it. You never need to open one. The assistant reads it for you.

**Agent.** An AI assistant that can also take actions, such as opening files or running code. `AGENTS.md` holds the rules agents follow in each repository.

## Trials and methods

**tricot.** Triadic comparison of technology options, always written in lowercase. Each farmer grows three varieties, or tests three other options, on their own farm and ranks them, best to worst, on traits such as yield or taste. Many farmers together give a clear picture of which variety does best where.

**Ranking.** The order a farmer gives the three varieties, from best to worst.

**Plackett-Luce model.** The statistical model that combines many farmers' rankings into one score per variety, with its uncertainty.

**ClimMob.** The free platform at [climmob.net](https://climmob.net) that sets up tricot trials, collects the farmers' answers and writes the first reports.

**Protocol, or SOP.** A standard operating procedure, the written steps for running a trial and the questions to ask farmers.

**Use case.** One analysis question with its tested code, such as "Do women and men prefer different varieties?", in tricot-analysis-workflows.

**Decision record.** A short note that says which method the team uses for a question, the alternatives and what the results cannot show.

**Paper card.** A one-page summary of a published paper in tricot-knowledge-base, with its main findings, key numbers and limits.

## Data and code

**Dataset, or trial file.** The records of one trial, the farms, the varieties and the farmers' answers.

**JSON and Parquet.** Two file formats for data. JSON holds one trial per file. Parquet holds all trials in three tables, which suits questions that span many trials.

**R and Python.** Two programming languages for analysing data. The team writes its methods in R, and Python versions checked against R let AI assistants run the same analysis.

**Port.** A copy of a program in another language. pyPlackettLuce, pygosset, pyclimatrends and pyClimMobTools are the Python ports of the R packages PlackettLuce, gosset, climatrends and ClimMobTools.

**Package.** A bundle of ready-made code for one job, such as gosset for ranking data.

**Template.** A ready-made project folder that keeps data, code and results in order, so others can rerun and check an analysis.

**FAIR.** Findable, accessible, interoperable and reusable, the principles that make data and code easy to find and reuse.

## Publishing

**DOI.** A permanent web address for a paper, dataset or piece of software, used to cite it.

**Zenodo.** The open archive where maniva's repositories keep their releases, each with a DOI.

**CGSpace.** The CGIAR's open repository of publications and reports.

**PRMS.** The CGIAR's system for reporting results to its funders.

**Licence.** The terms for reusing a file. maniva's data are free to reuse with no conditions (CC0), its code is MIT and its documents are CC BY 4.0, which asks you to credit the authors.
