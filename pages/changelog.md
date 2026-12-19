---
title: Changes
permalink: /changelog/
---

Ringing DP is a draft and has no released version. A data package points to the current draft through the package-level [`$schema`](https://datapackage.org/standard/data-package/#dollar-schema):

```json
{
  "$schema": "https://raw.githubusercontent.com/Rafnuss/Ringing-DP/main/ringing-dp-profile.json"
}
```

Versions will be tagged only if ringing schemes take up the format.

## Current draft

Scheme-neutral redesign, based on a review of EURING, AFRING (SAFRING, RSEA), North America (BBL, MAPS), ABBBS, New Zealand and GBIF practice.

- Values are snake_case words from [vocabularies](/Ringing-DP/vocabularies/) (`vocabularies/*.csv`), not RSEA codes.
- Scheme codes are kept in `verbatim_*` columns with `code_system`; [translation tables](/Ringing-DP/crosswalk/) (`translations/<code_system>/*.csv`) for RSEA 2016, SAFRING 2001, EURING 2020, BBL and ABBBS.
- New required table `taxa`, keyed by Avibase taxon concept (`avibase_id`), with the checklist version. Scheme species numbers are not kept.
- New optional tables `nets` (fixed net positions) and `ringers` (codes used in `recorded_by`, with names only with consent and ORCID). `captures.net` becomes `net_id`. Links into optional tables use the `links_to` field property.
- New required table `sites`: name, country, coordinates, uncertainty, verbatim coordinates, elevation and habitat move out of `sessions`, which keeps only `site_id`.
- `captures`: new `bird_id` (Darwin Core `organismID`), `ring_action`, `previous_ring_number`, `encounter_type`, `vitality`, `released`, `circumstances`, `manipulation`, `marks`; age split into `life_stage`, `calendar_year` (+ `calendar_year_exact`), `age_years_min`/`age_years_max` and `molt_cycle`; `sex_certainty` and `sex_method`; a method or scale next to each measurement and score; `datetime` and `site_id` for encounters outside a session.
- `sessions`: `start_datetime` and `end_datetime` (ISO 8601 with UTC offset) replace date, start and end time; `protocol`, `recorded_by`; the ring scheme moves to `captures`.
- `sites`: optional GeoJSON `geometry` (polygon) replaces `verbatim_coordinates`; a grid cell or coarsened place is a polygon, with `latitude`/`longitude` as its centre and no `coordinate_uncertainty`.
- Each field gives its Darwin Core term (`dwc`).
- Website: a scheme selector shows each scheme's own fields and codes next to Ringing DP; each scheme page opens with its coverage and one record translated field by field; home page with the age figure, a scheme map and a table diagram (`scripts/build_figures.py`). Translation tables for SAFRING, North America (BBL) and ABBBS completed as far as public sources allow.

## First draft (RSEA codes)

First draft.

- Two required tables: `sessions` (one visit to one site on one day) and `captures` (one encounter of a ring).
- Columns and code lists follow the RSEA e-schedule (template of March 2016) and its `Lookups` sheet.
- Every field and code is mapped to EURING (exchange code 2020) and SAFRING (Bird Ringing Manual, 2001), with a match level.
- `age_euring` and `euring_species_code` hold EURING values recorded or derived by the data provider, next to the RSEA ones.
- Example: three sessions of A Rocha Kenya at Watamu, Kenya.
