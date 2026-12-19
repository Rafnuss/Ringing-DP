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
- `captures.avibase_id` (Avibase taxon concept) identifies the taxon; names are computed from it. New optional table `taxa` keeps a dataset's own names or codes (`taxon_code`, `scientific_name` + `checklist`, `vernacular_name`). Scheme species numbers are not kept.
- New optional tables `nets` (fixed net positions) and `ringers` (codes used in `recorded_by`, with names only with consent and ORCID). `captures.net` becomes `net_id`. `sessions.net_ids` lists the nets open in a session (all open from start to end), from which `net_count` and `net_length` are computed; those two remain for sessions where only a total was recorded. A net is located by two poles, by one point (`start_*` only, with `length`) or by its site alone; `length` is left empty when both poles are given. Links into optional tables use the `links_to` field property.
- New required table `sites`: name, country, coordinates, uncertainty, verbatim coordinates, elevation and habitat move out of `sessions`, which keeps only `site_id`. A site needs `latitude`/`longitude` (representative point), `geometry` (GeoJSON polygon of the nets or study site) or both; `country_code` is optional since it can be computed.
- `captures`: new `bird_id` (Darwin Core `organismID`), `ring_action`, `previous_ring_number`, `encounter_type`, `vitality`, `released`, `circumstances`, `manipulation`, `marks`; age split into `life_stage`, `calendar_year` (+ `calendar_year_exact`), `age_years_min`/`age_years_max` and `moult_cycle`; `sex_certainty` and `sex_method`; a method or scale next to each measurement and score; `datetime` for the capture or net-round time.
- Captures and reports split by effort: `captures` only holds birds caught in a session (`session_id` required, `encounter_type` `marking` or `recapture`). New optional table `reports` for every other encounter (resighting, bird found, encounter reported by another ringer or scheme), with its own date, coordinates (or `site_id`), `circumstances` and `circumstances_presumed`. `encounter_type` value `recovery` becomes `found`; `captures.site_id` and `captures.circumstances` move to `reports`. Fields may restrict their vocabulary with `vocabulary_subset`.
- New [glossary](/Ringing-DP/glossary/): one meaning per word; *recovery*, *control*, *retrap*, *condition*, *status* and *first year* are explained but not used. `molt_cycle` becomes `moult_cycle` (British spelling throughout).
- New [exports](/Ringing-DP/schemes/exports/) page: which platforms to export to (EuroCES, MAPS, eBird, Trektellen, Movebank, national entry systems), where each mapping lives, and the field mappings. Exporters are not part of this repository.
- `sessions.visit_period` (CES or MAPS period) and rules for additional visits and extra nets, needed by EuroCES, MAPS and GRIEL.
- `sessions.sound_lure` (sound lure played during the session) and optional structured weather columns ([extensions](/Ringing-DP/extensions/)), from the Trektellen count form.
- `sessions`: `start_datetime` and `end_datetime` (ISO 8601 with UTC offset) replace date, start and end time; `protocol`, `recorded_by`; the ring scheme moves to `captures`.
- `sites`: optional GeoJSON `geometry` (polygon) replaces `verbatim_coordinates`; a grid cell or coarsened place is a polygon, with `latitude`/`longitude` as its centre and no `coordinate_uncertainty`.
- Each field gives its Darwin Core term or eMoF measurement (`dwc`) and, where needed, how it is written (`dwc_rule`). The mapping tables of the [GBIF page](/Ringing-DP/schemes/gbif/) are drawn from these properties.
- Website: a scheme selector shows each scheme's own fields and codes next to Ringing DP; each scheme page opens with its coverage and one record translated field by field; home page with the age figure, a scheme map and a table diagram (`scripts/build_figures.py`). Translation tables for SAFRING, North America (BBL) and ABBBS completed as far as public sources allow.

## First draft (RSEA codes)

First draft.

- Two required tables: `sessions` (one visit to one site on one day) and `captures` (one encounter of a ring).
- Columns and code lists follow the RSEA e-schedule (template of March 2016) and its `Lookups` sheet.
- Every field and code is mapped to EURING (exchange code 2020) and SAFRING (Bird Ringing Manual, 2001), with a match level.
- `age_euring` and `euring_species_code` hold EURING values recorded or derived by the data provider, next to the RSEA ones.
- Example: three sessions of A Rocha Kenya at Watamu, Kenya.
