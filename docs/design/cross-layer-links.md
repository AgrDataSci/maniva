# Links between maniva data layers

*Design note, 19 December 2026. Agreed for tricot-data, socioeconomic-data and agronomy-data.*

## Status

This note records how the maniva data layers join each other by place, and how each layer tells people and agents about those joins. The rules are in use in socioeconomic-data and in the first release branch of agronomy-data. tricot-data holds no links and is the anchor the others point to. environment-data and tree-data do not link yet.

agronomy-data starts with ERA, and carob is on the way once its authors agree.

## The problem

The layers describe the same farms from different angles. tricot-data says which varieties farmers preferred, socioeconomic-data says who farms around the trial, and agronomy-data says what published experiments found nearby. A question that spans them needs to know which records sit close together, and every layer has to agree on what close means.

Two things make that hard. The sources publish locations at very different precision. RHoMIS gives only 0.1 degree cells, the tricot-data-raw coordinates are rounded to about 1 km, and an ERA site can carry a location uncertainty of tens of km. And distance means something on the ground. 50 km in Ghana spans several ethnic groups and one or two hours by road, so a household 50 km away does not describe the farm of a trial.

## The link rules

Every layer uses the same three criteria, and every link table reports the distance in km and in degrees (deg = km / 111.195).

| Criterion | Distance | Used for |
|---|---|---|
| Within 1 km | ≈0.009° | Records at the same place, as far as the coordinates allow |
| Within 5 km | ≈0.045° | Records in the same local area, one village or its neighbour |
| Same 0.1° cell | ≈11 km across | Any link to RHoMIS, since RHoMIS publishes only cells |

The cell criterion is not nested in the distance criteria. Two points 1 km apart can sit in neighbouring cells, and two points 12 km apart can share one.

Records too vague to place are left out. An ERA site with a location uncertainty over 5 km is not linked. Where a household survey names the trial its farmers ran, the link is by household id and needs no distance at all.

Only released tricot trials are linked. The trial ids and site coordinates come from `docs/trial-xy.csv` in tricot-data-raw, filtered to status `release`, so pending and embargoed trials never appear in another layer. At the time of writing that is 764 trials and 121,572 sites.

## Who holds which links

A link is held by the layer that adds the newer source, so the anchor never changes when a layer joins.

| Layer | Holds | Criteria |
|---|---|---|
| tricot-data | none, it is the anchor | |
| socioeconomic-data | RHoMIS to tricot, trial participants to tricot | same cell, household id |
| agronomy-data | ERA to tricot, ERA to RHoMIS | 1 km, 5 km, same cell |

```mermaid
flowchart LR
  T["tricot-data<br/>trial sites"]
  S["socioeconomic-data<br/>RHoMIS, trial participants"]
  A["agronomy-data<br/>ERA, carob on the way"]
  S -- "same 0.1° cell, household id" --> T
  A -- "1 km, 5 km" --> T
  A -- "same 0.1° cell" --> S
```

## One format for every link table

Each layer writes its links as plain CSV in `links/` at the root of the repository, named `<from>-<to>.csv`, so anyone can open them on GitHub without code. Every file has the same columns.

| Column | Meaning |
|---|---|
| from_layer, from_source, from_id | The record that holds the link |
| to_layer, to_source, to_id, to_trial_id | The record it points to, with its tricot trial where there is one |
| by_id | true when the link is by household id |
| within_1km, within_5km, same_cell | The criteria the pair meets |
| km, deg | Distance between the two points |
| same_crop, crop | Whether both records concern the same crop, through each layer's crop crosswalk |
| iso3 | Country |
| households | RHoMIS households in the cell, where the link is to RHoMIS |

Each layer also writes a `LINKS.md` from its link files with the same script, `links-md.py`. It states the rules, who holds which links, the count of links by criterion and the countries with the most links, so a person or an agent learns what joins what by reading one page. Each README carries the diagram above.

## Names and colours on maps

Every source is named by its product, on maps, in legends, alt text and link files. tricot, RHoMIS, ERA and carob, never a generic label such as on-farm trials, so a reader always sees where a mark comes from.

Each product keeps one Okabe-Ito colour in every maniva map, and the link criterion is shown by the marker shape.

| Product | Colour | Mark |
|---|---|---|
| tricot | vermillion #d55e00 | diamond, linked within 1 km or by household id |
| RHoMIS | blue #0072b2 | circle sized by households |
| ERA | sky blue #56b4e9 | circle sized by observations |
| tree-data | bluish green #009e73 | triangle |
| carob | reserved, to be set when it joins | |

On the maniva coverage map, which draws no links, each product also takes its own shape, tricot diamonds, RHoMIS circles, ERA squares and tree triangles, all with a black edge.

Two marks carry the link criteria. Black triangles with a white edge show a link within 5 km, and small yellow squares (#f0e442) with a black edge show a link in the same 0.1° cell. Under simulated deuteranopia, protanopia and tritanopia every pair of colours on one map stays at least 30 CAM02-UCS units apart, and RHoMIS blue and ERA sky blue at least 22.

## Formats

Every Parquet table in these layers has a CSV beside it, gzipped where the CSV is large, so people who do not use Parquet can still read the data. The link tables are CSV only, since they are small.

## Citation and DOIs

A layer that only points to data elsewhere needs no DOI of its own. A layer that redistributes and integrates data does, because the harmonised tables and the links are new work that others will cite. socioeconomic-data and agronomy-data therefore each get a Zenodo DOI through `CITATION.cff` and `.zenodo.json`. The record names each source with `isDerivedFrom`, tricot-data with `references` and maniva with `isPartOf`. The sources keep their own DOIs and licenses, and every value is cited to its source first.

## What an agent does with this

An agent that answers a question across layers reads `LINKS.md` in the layer that holds the link, filters the link table by the criterion that fits the question, and says which criterion it used with every number. A household figure from a cell link describes the farm population around a trial site, not the farmers of the trial. A household id link describes the farmers themselves. An agent never mixes the two in one number and never widens a criterion to get more links.

## Open points

- The tricot-data README will show a map of the links from the other layers once agronomy-data and socioeconomic-data are public.
- environment-data and tree-data may join with the same rules when a use case needs them.
- A fourth shared key for the participant or household is proposed in the README and would replace some cell links with id links.
