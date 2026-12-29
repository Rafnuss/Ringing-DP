---
title: Ringing DP
permalink: /
description: Data exchange format for bird-ringing data
---

**Beta, for testing and discussion.** Ringing schemes use different codes for the same observations. The same digit means different things from one scheme to the next, so data cannot be combined or published together without careful, case-by-case conversion.

**Ringing Data Package** (Ringing DP) proposes one shared format. Values are readable words (`juvenile`, `recapture`, `maximum_chord`) from shared vocabularies. [Translation tables]({{ '/crosswalk/' | relative_url }}) show how each scheme’s codes map to these values. Keep the original codes alongside them to preserve details that the shared values cannot express. It is a [Frictionless Data Package](https://datapackage.org/) extension, like [Camtrap DP](https://camtrap-dp.tdwg.org/) and [GeoLocator DP](https://geopressure.org/GeoLocator-DP/), with a [proposed Darwin Core mapping for GBIF]({{ '/schemes/gbif/#6-recommended-gbif-mapping-for-ringing-dp' | relative_url }}).

## Get started

- **Prepare a dataset.** [Build and check a package]({{ '/datapackage/' | relative_url }}) or [inspect the example](#example).
- **Convert existing records.** [Choose a scheme](#your-scheme-in-ringing-dp) and check the [translation match levels]({{ '/crosswalk/#match-levels' | relative_url }}).
- **Reuse data.** [Explore the tables](#the-tables), [look up terms]({{ '/glossary/' | relative_url }}) or [plan an export]({{ '/schemes/exports/' | relative_url }}).

## Same digit, different meanings

The same age code, as defined by four ringing schemes, and the Ringing DP values it becomes:

<div class="age-figure" data-codes="1,2,3,4" data-systems="afring,euring_2020,bbl,abbbs"><p class="small text-muted">This figure needs JavaScript.</p></div>

Ringing DP keeps the three age systems apart (plumage stage, calendar year, age in years), so none of them is guessed from another.

## Your scheme in Ringing DP

Choose a scheme from the menu or the map to see its codes alongside Ringing DP values. Each interactive scheme page walks through one example record. The [scheme comparison]({{ '/schemes/' | relative_url }}) also covers formats without interactive examples.

<div class="scheme-map-wrap">{% include scheme-map.svg %}</div>

## The tables

Include sessions, reports or both. [Choose the tables for your dataset]({{ '/datapackage/#choose-the-tables' | relative_url }}).

| File | Contents | Darwin Core | Required? |
|---|---|---|---|
| [`sites.csv`]({{ '/tables/sites/' | relative_url }}) | one place: name, location (polygon, or coordinates with uncertainty) and habitat | Location | for sessions, nets or linked reports |
| [`sessions.csv`]({{ '/tables/sessions/' | relative_url }}) | one period of catching at one site with a constant set of nets, usually one morning: start and end, effort | Event | for captures |
| [`captures.csv`]({{ '/tables/captures/' | relative_url }}) | one bird caught in a session: marking, recapture or unringed bird, with its measurements | Occurrence + MeasurementOrFact | for birds handled in sessions |
| [`reports.csv`]({{ '/tables/reports/' | relative_url }}) | one encounter outside the sessions: a resighting, a bird found, or an encounter reported by another ringer or scheme, with its own date and place | Occurrence | for encounters outside sessions |
| [`taxa.csv`]({{ '/tables/taxa/' | relative_url }}) | one taxon, keyed by its Avibase concept, with the dataset's own name or code | (names copied to Occurrence) | optional |
| [`nets.csv`]({{ '/tables/nets/' | relative_url }}) | one fixed net position at a site: poles, length, height, shelves, mesh | effort derived for Event | for session net lists |
| [`measurements.csv`]({{ '/tables/measurements/' | relative_url }}) | one value measured on a captured bird that has no standard field in `captures` | MeasurementOrFact | optional |
| [`ringers.csv`]({{ '/tables/ringers/' | relative_url }}) | one ringer or group named in `ringer_id`: optional name, initials, affiliation, contact details and ORCID | `recordedBy`, `recordedByID` | optional |
| [`datapackage.json`]({{ '/datapackage/' | relative_url }}) | the manifest: resources, version, metadata | EML | required |

<div class="schema-diagram-wrap">{% include schema-diagram.svg %}</div>

## Example

The [example manifest]({{ '/example/datapackage.json' | relative_url }}) lists the six CSV files. The [`example/`](https://github.com/Rafnuss/Ringing-DP/tree/main/example) folder holds three mist-netting sessions (63 captures) of A Rocha Kenya at Mwamba and Gede Ruins, Watamu, converted from the A Rocha Kenya MS Access database with the AFRING translation tables for RSEA codes. Existing bird IDs retain their original prefixes. The [reports-only example]({{ '/datapackage/#write-the-manifest' | relative_url }}) shows a package with a single CSV.
