---
title: Changes
permalink: /changelog/
---

Ringing DP is in beta: fields and values may change between versions. See the [manifest guide]({{ '/datapackage/' | relative_url }}) for how to reference a version.

## Unreleased

- `ringing_scheme` has every issuer of the EURING scheme table, 154 more values such as `poland_gdansk`. The six earlier values are unchanged.
- New `ringing_scheme` value `other`, for a ring of a scheme that is not in the list. Name the scheme in the remarks.
- New `ring_action` value `none`: a bird without a metal ring, known by other marks only.
- New EURING 2020 translation tables: species (every code for a bird has an Avibase concept, also species before a split), circumstances, type of other marks and accuracy of co-ordinates. EURING catching method `O` is a `broad` match, so `other` is no longer written back as `O`.
- [How to read a EURING file]({{ '/crosswalk/#reading-a-euring-file' | relative_url }}).
- New BBL translation tables: species numbers and 4-letter codes, disposition, band status and coordinate precision. The tables for how obtained, how aged, how sexed and auxiliary markers also have the codes that the BBL no longer uses.
- [How to read a BBL file]({{ '/crosswalk/#reading-a-bbl-file' | relative_url }}).
- `fat-score-range` and `brood-patch-score-range` also check the EURING scales (maximum 8 and 5).
- New warnings: `encounter-before-marking`, `encounter-after-death`, `bird-several-sexes`, `bird-ages-conflict` and `wing-outlier`.
- `ring-several-birds` ignores ring numbers that are not valid.
- New `encounter_type` value `unringed` in `captures`, for a bird caught but not ringed, so that catch rates count every bird. `bird_id`, `ring_scheme`, `ring_number` and `ring_action` are now required for all other captures by the new error `ring-missing`, and must be empty for an `unringed` bird (new error `unringed-with-ring`).
- `third_primary` is no longer a suggested extra column: it is the same feather as `p8`.
- New column `body_moult_scale`, required with `body_moult`: `rsea` (three digits), `maps` (one digit) or `other`. The digits of `rsea` stand for head, upperparts and underparts. New errors `body-moult-scale-missing` and `body-moult-score-format`.
- New errors for records that contradict themselves: `marking-with-old-ring`, `resighting-ring-handled`, `resighting-dead`, `resighting-caught`, `dead-released`, `found-dead-alive`, `previous-ring-unexpected`, `previous-ring-same`, `sex-missing`, `ages-contradict`, `measurement-zero`, `bill-not-below-head`, `p8-not-below-wing`, `date-in-future` and `session-zero-nets`.
- New warnings for unlikely records: `mark-missing`, `detail-without-value`, `mark-type-missing`, `male-by-brood-patch`, `young-moult-or-brood-patch`, `stage-too-old`, `capture-repeated`, `bird-stage-reversed` and `bird-wing-differs`. `measurement-outlier` replaces `mass-outlier` and `wing-outlier`, and also checks `p8`, `tarsus`, `bill`, `head` and `tail`. New note `method-missing`.
- The checker prints one line per check with examples, and saves the identifier and the values of each problem with `--csv`. `rules.csv` has a new column `fields`.
- Extensions: names `moult`, `primary_moult_state`, `brood_size` and `pullus_age`, and the AFRING scale for `body_moult_condition`.

## v0.2.0-beta

[Release](https://github.com/Rafnuss/Ringing-DP/releases/tag/v0.2.0-beta)

- The checker gives the same warnings in every time zone when a time lacks its UTC offset.
- `sites`: give either `geometry`, or `latitude`, `longitude` and `coordinate_uncertainty`. If both are given, `geometry` is used.
- `coordinate_uncertainty` of a site is the radius that contains every net and capture place, including the error of the coordinates.
- New error `net-outside-site`: a net pole lies outside the polygon or radius of its site.
- New optional table `measurements`: one row per value, for measurements without a standard field in `captures`.
- New error `measurement-in-captures`: a `measurement_type` is also a column of `captures`.
- New note `extra-column`: an extra column is not described in an inline schema.
- The example, the test package and the documentation use readable site names in `site_id` and `net_id`, such as `mwamba-plot-28`.
- EURING ringing scheme codes are in `translations/euring_2020/ringing_scheme.csv`, with the columns of the other translation tables. They were in `_data/ringing_scheme_aliases.csv`.
- EURING condition `7` and `8`, metal ring information `2` and `3`, and manipulated `N` and `U` are `broad` matches: both codes of each pair give the same values.
- A scheme code is written back only when it is the single `exact` match.
- `mass-outlier` uses 3 interquartile ranges beyond the quartiles of each taxon, with at least 20 birds weighed.

## v0.1.0-beta

[Release](https://github.com/Rafnuss/Ringing-DP/releases/tag/v0.1.0-beta)

Scheme-neutral redesign, based on a review of EURING, AFRING (SAFRING, RSEA), North America (BBL, MAPS), ABBBS, New Zealand and GBIF practice.

- Rules across columns and tables are DuckDB queries in `rules.csv`, with levels error, warning and note. New warnings: captures outside their session, birds with several taxa, rings on several birds, birds marked twice and mass outliers.
- The earlier `recorded_by` column is now `ringer_id` in `sessions`, `captures` and `reports`, matching the identifier in `ringers`. To migrate a draft package, rename the CSV header and update any inline schemas or import/export scripts that reference it.
- `ring_scheme`, `previous_ring_scheme` and `ringer_scheme` share a readable vocabulary. Convert three-letter issuer codes in draft data using the [EURING crosswalk]({{ '/crosswalk/#ring-issuer-codes' | relative_url }}), for example `GPN` becomes `eastern_african_ringing`. Keep existing `bird_id` values stable.
- Values are snake_case words from [vocabularies]({{ '/vocabularies/' | relative_url }}) (`vocabularies/*.csv`), not RSEA codes.
- Scheme codes are kept in `verbatim_*` columns with `code_system`; [translation tables]({{ '/crosswalk/' | relative_url }}) (`translations/<code_system>/*.csv`) for RSEA 2016, SAFRING 2001, EURING 2020, BBL and ABBBS.
- `captures.avibase_id` (Avibase taxon concept) identifies the taxon; names are computed from it. New optional table `taxa` keeps a dataset's own names or codes (`taxon_code`, `scientific_name` + `checklist`, `vernacular_name`). Scheme species numbers are not kept.
- New optional tables `nets` (fixed net positions) and `ringers` (codes used in `ringer_id`, with names only with consent and ORCID). `captures.net` becomes `net_id`. `sessions.net_ids` lists the nets open in a session (all open from start to end), from which `net_count` and `net_length` are computed; those two remain for sessions where only a total was recorded. A net is located by two poles, by one point (`start_*` only, with `length`) or by its site alone; `length` is left empty when both poles are given. Links into optional tables use the `links_to` field property.
- Packages can omit unused tables. Reports with their own locations can stand alone. Sessions without captures still require sites. See the [table selection guide]({{ '/datapackage/#choose-the-tables' | relative_url }}).
- New table `sites`: name, coordinates, uncertainty, elevation and habitat move out of `sessions`. Sites and reports require coordinates with uncertainty, directly or through the report’s linked site. Derive country for exports that need it.
- `captures`: new `bird_id` (Darwin Core `organismID`), `ring_action`, `previous_ring_number`, `encounter_type`, `vitality`, `released`, `circumstances`, `manipulation`, `marks`; age split into `life_stage`, `calendar_year` (+ `calendar_year_exact`), `age_years_min`/`age_years_max` and `moult_cycle`; `sex_certainty` and `sex_method`; methods and scales for selected measurements and scores; `datetime` for the capture or net-round time.
- Captures and reports split by effort: `captures` only holds birds caught in a session (`session_id` required, `encounter_type` `marking` or `recapture`). New optional table `reports` for every other encounter (resighting, bird found, encounter reported by another ringer or scheme), with its own date, coordinates (or `site_id`), `circumstances` and `circumstances_presumed`. `encounter_type` value `recovery` becomes `found`; `captures.site_id` and `captures.circumstances` move to `reports`. Fields may restrict their vocabulary with `vocabulary_subset`.
- New [glossary]({{ '/glossary/' | relative_url }}): one meaning per word; *recovery*, *control*, *retrap*, *condition*, *status* and *first year* are explained but not used. `molt_cycle` becomes `moult_cycle` (British spelling throughout).
- New [exports]({{ '/schemes/exports/' | relative_url }}) page: which platforms to export to (EuroCES, MAPS, eBird, Trektellen, Movebank, national entry systems), where each mapping lives, and the field mappings. Exporters are not part of this repository.
- `sessions.visit_period` (CES or MAPS period) and rules for additional visits and extra nets, needed by EuroCES, MAPS and GRIEL.
- `sessions.sound_lure` (sound lure played during the session) and optional structured weather columns ([extensions]({{ '/extensions/' | relative_url }})), from the Trektellen count form.
- `sessions`: `start_datetime` and `end_datetime` (ISO 8601 with UTC offset) replace date, start and end time; `protocol`, `ringer_id`; the ring scheme moves to `captures`.
- `sites`: optional GeoJSON `geometry` (polygon) replaces `verbatim_coordinates`; a grid cell or coarsened place is a polygon, with `latitude`/`longitude` as a representative point and an uncertainty radius that covers the area.
- Mapped fields give their Darwin Core term or eMoF measurement (`dwc`) and, where needed, how it is written (`dwc_rule`). The mapping tables of the [GBIF page]({{ '/schemes/gbif/' | relative_url }}) are drawn from these properties.
- Website: a scheme selector shows each scheme's own fields and codes next to Ringing DP; each scheme page opens with its coverage and one record translated field by field; home page with the age figure, a scheme map and a table diagram (`scripts/build_figures.py`). Translation tables for SAFRING, North America (BBL) and ABBBS completed as far as public sources allow.

## First draft (RSEA codes)

- Two required tables: `sessions` (one visit to one site on one day) and `captures` (one encounter of a ring).
- Columns and code lists follow the RSEA e-schedule (template of March 2016) and its `Lookups` sheet.
- Every field and code is mapped to EURING (exchange code 2020) and SAFRING (Bird Ringing Manual, 2001), with a match level.
- `age_euring` and `euring_species_code` hold EURING values recorded or derived by the data provider, next to the RSEA ones.
- Example: three sessions of A Rocha Kenya at Watamu, Kenya.
