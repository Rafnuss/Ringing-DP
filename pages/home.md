---
title: Ringing DP
permalink: /
description: Data exchange format for bird-ringing data
---

**Ringing Data Package** (Ringing DP) is a data exchange format for bird-ringing (banding) data. It is a [Frictionless Data Package](https://datapackage.org/) extension, like [Camtrap DP](https://camtrap-dp.tdwg.org/) for camera traps and [GeoLocator DP](https://geopressure.org/GeoLocator-DP/) for geolocators.

Ringing DP is **scheme-neutral**: data from EURING, AFRING (SAFRING, RSEA), the North American Bird Banding Program, ABBBS and other schemes fit in the same tables. Values are readable words (`male`, `recapture`, `maximum_chord`) instead of scheme codes; each scheme's codes are kept verbatim next to them and translated with published [translation tables]({{ '/crosswalk/' | relative_url }}). It is designed to be published to **GBIF** as Darwin Core and follows the structure of the [Darwin Core Data Package](https://dwc.tdwg.org/dp/).

{:.alert .alert-warning}
**Draft (v0.2, unreleased).** The [design]({{ '/design/' | relative_url }}) is a proposal for discussion with ringing schemes. The [comparison of schemes]({{ '/schemes/' | relative_url }}) explains the choices, and the [issues page]({{ '/issues/' | relative_url }}) lists inconsistencies found in the schemes' own formats.

## Data Package structure

| File | One row is | Darwin Core | |
|---|---|---|---|
| [`sites.csv`]({{ '/tables/sites/' | relative_url }}) | one place: name, country, coordinates and their uncertainty, habitat | Location | required |
| [`sessions.csv`]({{ '/tables/sessions/' | relative_url }}) | one visit of a ringing team to one site, usually one day: start and end, effort | Event | required (may be empty) |
| [`captures.csv`]({{ '/tables/captures/' | relative_url }}) | one encounter of one bird: first marking, recapture, resighting or recovery | Occurrence + MeasurementOrFact | required |
| [`taxa.csv`]({{ '/tables/taxa/' | relative_url }}) | one taxon, keyed by its Avibase concept, with its name in a stated checklist | (names copied to Occurrence) | required |
| [`nets.csv`]({{ '/tables/nets/' | relative_url }}) | one fixed net position at a site: poles, length, height, shelves, mesh | (eMoF) | optional |
| [`ringers.csv`]({{ '/tables/ringers/' | relative_url }}) | one ringer or group named in `recorded_by`: name (with consent), ORCID | `recordedBy`, `recordedByID` | optional |
| [`datapackage.json`]({{ '/datapackage/' | relative_url }}) | the manifest: resources, version, metadata | EML | required |

```
sites ──< sessions ──< captures >── taxa
 site_id     session_id       capture_id                 avibase_id
 locality    site_id → sites  session_id → sessions      scientific_name
 country     start_datetime   site_id → sites (if away)  vernacular_name
 latitude    end_datetime     datetime (if no session)   checklist
 longitude   net effort       bird_id, ring_scheme,
 uncertainty                  ring_number, ring_action
                              encounter_type, vitality
                              avibase_id → taxa
                              life_stage, calendar_year, age_years_min/max
                              sex, biometrics + method, scores + scale
                              code_system, verbatim_* codes
```

## Principles

1. **Words, not codes**, from [vocabularies]({{ '/vocabularies/' | relative_url }}) shared by all schemes.
2. **One fact per field.** Scheme codes that mix several facts (alive or dead, released, ring action, treatment) are split.
3. **Three age systems kept apart**: plumage (`life_stage`), calendar year (`calendar_year`) and age in years (`age_years_min`, `age_years_max`). No age is guessed across systems.
4. **Original codes kept**: `code_system` and `verbatim_*` columns, so a record can be written back to its scheme.
5. **Scores keep their scale** (`fat_score` + `fat_scale`) and measurements their method (`wing` + `wing_method`).
6. **The bird is an entity**: `bird_id` is the same on every encounter, also after a ring change (Darwin Core `organismID`).
7. **Validate what can be validated**, with any Frictionless tool:

```bash
pip install frictionless
frictionless validate datapackage.json
```

## Example

The [`example/`](https://github.com/Rafnuss/Ringing-DP/tree/main/example) folder holds three mist-netting sessions (63 captures) of A Rocha Kenya at Mwamba and Gede Ruins, Watamu, converted from the A Rocha Kenya MS Access database with the RSEA translation tables.
