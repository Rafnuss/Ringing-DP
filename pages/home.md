---
title: Ringing DP
permalink: /
description: Data exchange format for bird-ringing data
---

Every ringing scheme records the same birds, rings and measurements, but in its own codes. The same digit means different things from one scheme to the next, so data cannot be combined or published together without careful, case-by-case conversion.

**Ringing Data Package** (Ringing DP) proposes one shared format. Values are readable words (`juvenile`, `recapture`, `maximum_chord`) instead of codes, each scheme's own codes are kept next to them, and published translation tables convert in both directions, so **no scheme loses information**. It is a [Frictionless Data Package](https://datapackage.org/) extension, like [Camtrap DP](https://camtrap-dp.tdwg.org/) and [GeoLocator DP](https://geopressure.org/GeoLocator-DP/), and publishes to **GBIF** as Darwin Core.

## The problem: same digit, different meanings

The same age code, as defined by four ringing schemes, and the Ringing DP values it becomes:

<div class="age-figure" data-codes="1,2,3,4" data-systems="afring,euring_2020,bbl,abbbs"><p class="small text-muted">This figure needs JavaScript.</p></div>

Ringing DP keeps the three age systems apart (plumage stage, calendar year, age in years), so none of them is guessed from another.

## Your scheme in Ringing DP

Choose a scheme in the bar at the top of the page, or click it on the map: the whole site then shows that scheme's own fields and codes next to the Ringing DP ones, and its page walks through one of its records, field by field.

<div class="scheme-map-wrap">{% include scheme-map.svg %}</div>

## The tables

| File | One row is | Darwin Core | |
|---|---|---|---|
| [`sites.csv`]({{ '/tables/sites/' | relative_url }}) | one place: name, a point and/or an area (polygon), uncertainty, habitat; country optional | Location | required |
| [`sessions.csv`]({{ '/tables/sessions/' | relative_url }}) | one period of catching at one site with a constant set of nets, usually one morning: start and end, effort | Event | required (may be empty) |
| [`captures.csv`]({{ '/tables/captures/' | relative_url }}) | one bird caught in a session: marking or recapture, with its measurements | Occurrence + MeasurementOrFact | required (may be empty) |
| [`reports.csv`]({{ '/tables/reports/' | relative_url }}) | one encounter outside the sessions: a resighting, a bird found, or an encounter reported by another ringer or scheme, with its own date and place | Occurrence | optional |
| [`taxa.csv`]({{ '/tables/taxa/' | relative_url }}) | one taxon, keyed by its Avibase concept, with the dataset's own name or code | (names copied to Occurrence) | optional |
| [`nets.csv`]({{ '/tables/nets/' | relative_url }}) | one fixed net position at a site: poles, length, height, shelves, mesh | (eMoF) | optional |
| [`ringers.csv`]({{ '/tables/ringers/' | relative_url }}) | one ringer or group named in `recorded_by`: name (with consent), ORCID | `recordedBy`, `recordedByID` | optional |
| [`datapackage.json`]({{ '/datapackage/' | relative_url }}) | the manifest: resources, version, metadata | EML | required |

<div class="schema-diagram-wrap">{% include schema-diagram.svg %}</div>

## Principles

1. **Words, not codes**, from [vocabularies]({{ '/vocabularies/' | relative_url }}) shared by all schemes.
2. **One fact per field.** Scheme codes that mix several facts (alive or dead, released, ring action, treatment) are split.
3. **Three age systems kept apart**: plumage (`life_stage`), calendar year (`calendar_year`) and age in years (`age_years_min`, `age_years_max`). No age is guessed across systems.
4. **Original codes kept**: `code_system` and `verbatim_*` columns, so a record can be written back to its scheme.
5. **Scores keep their scale** (`fat_score` + `fat_scale`) and measurements their method (`wing` + `wing_method`).
6. **The bird is an entity**: `bird_id` is the same on every encounter, in `captures` and `reports`, also after a ring change (Darwin Core `organismID`).
7. **Effort decides the table**: birds caught in a session are captures; resightings, birds found and other reports go to `reports`, so effort is never mixed with chance encounters. Words such as *recovery* or *control*, which schemes use differently, are avoided (see the [glossary]({{ '/glossary/' | relative_url }})).
8. **Validate what can be validated**, with any Frictionless tool:

```bash
pip install frictionless
frictionless validate datapackage.json
```

## Example

The [`example/`](https://github.com/Rafnuss/Ringing-DP/tree/main/example) folder holds three mist-netting sessions (63 captures) of A Rocha Kenya at Mwamba and Gede Ruins, Watamu, converted from the A Rocha Kenya MS Access database with the RSEA translation tables.
