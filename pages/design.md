---
title: Design proposal (v0.2)
permalink: /design/
---

**Status: draft v0.2, December 2026, for discussion.** Version 0.1 of Ringing DP stored RSEA codes; version 0.2 implements the scheme-neutral design below in the [table schemas]({{ '/tables/captures/' | relative_url }}), [vocabularies]({{ '/vocabularies/' | relative_url }}) and [translation tables]({{ '/crosswalk/' | relative_url }}). It builds on the [comparison of ringing schemes]({{ '/schemes/' | relative_url }}) and on the [GBIF and Darwin Core]({{ '/schemes/gbif/' | relative_url }}) review.

## Goals

1. **One format for every scheme.** Data from EURING, AFRING (SAFRING, RSEA), North America (BBL, MAPS), ABBBS, New Zealand and others fit without loss.
2. **Readable without a manual.** Values are words (`male`, `recapture`, `minimum`), not scheme codes.
3. **Easy conversion from each scheme.** Translation tables, one per scheme, turn old codes into Ringing DP values and back.
4. **GBIF-ready.** Every field maps to a Darwin Core term or to a MeasurementOrFact row, and the structure follows the [Darwin Core Data Package](https://dwc.tdwg.org/dp/) (DwC-DP, ratified 2026) so that a later move to DwC-DP is a renaming.
5. **Simple first.** Three tables; anything else is an optional extension.

## Principles

### 1. Words, not codes

Every categorical field takes short snake_case words from a Ringing DP vocabulary. Field forms and apps may still use single keys for speed; the key is translated when the record is saved.

### 2. One fact per field

Old codes often pack several facts into one character. Ringing DP splits them:

| Old code | Facts in it | Ringing DP fields |
|---|---|---|
| EURING *Condition* `8` | alive, healthy, released by a ringer | `vitality = alive`, `released = true` |
| EURING *Metal ring information* `2` | ring added, on the tarsus | `ring_action = added`, `ring_position = tarsus` |
| ABBBS `Status` | bird alive/dead × band action | `vitality`, `ring_action` |
| AFRING `Code` `L` | a ring, not a bird: ring lost | not a capture; a ring-stock record (extension) |
| BBL sex `6` | male, sexed at a later capture | `sex = male`, `sex_method = later_capture` |
| BBL 3-digit status | condition, origin, treatment, markers | `vitality`, `origin`, `manipulation`, marks |

### 3. Age systems kept apart

The schemes use three incompatible age systems. Ringing DP gives each its own field, and each scheme fills only what it actually knows:

| Field | Values | Filled by |
|---|---|---|
| `life_stage` | `pullus`, `juvenile`, `immature`, `adult`, `full_grown`, `unknown` | plumage systems (RSEA, SAFRING 1–4, Japan, NZ `P/J/A`), and EURING/BBL pullus and juvenile |
| `calendar_year` + `calendar_year_exact` | integer ≥ 1 + true/false (false = "this or older") | calendar-year systems (EURING, BBL) |
| `age_years_min`, `age_years_max` | numbers (max empty when open-ended) | age in years (ABBBS `1+`, NZ, SAFRING 5–9) |
| `molt_cycle` | WRP code as text, e.g. `FCF`, `DCB` | MAPS |

Examples: EURING `5` → `calendar_year = 2`, exact. EURING `6` → `3`, not exact. BBL `AHY` → `2`, not exact. RSEA `3` → `life_stage = immature`, calendar year empty. No age is guessed across systems.

### 4. Always keep the original code

Every coded field can be stored verbatim next to its translation: `verbatim_encounter`, `verbatim_age`, `verbatim_sex`, `verbatim_condition`, `verbatim_marks` plus one `code_system` per record (`euring_2020`, `rsea_2016`, `safring_2001`, `bbl`, `maps_2026`, `abbbs`, `nz_falcon`). This follows Darwin Core's own `verbatim…` pattern. Nothing is lost, an exact export back to the scheme stays possible, and a wrong translation can be fixed by re-running the lookup. A dataset collected directly in Ringing DP leaves the verbatim columns empty.

### 5. Scores keep their scale

Scores without a common meaning are stored as numbers with the name of their scale: `fat_score = 3`, `fat_scale = kaiser_1993`. Fat (Kaiser 0–8, MAPS 0–7, EURING), pectoral muscle and brood patch work this way. Moult strings (`5555432100`) are already shared and stay as they are.

### 6. The bird is an entity

`bird_id` identifies the individual across all its captures and ring changes. By default it is the EURING scheme code plus the first ring, e.g. `GPN:K58415`. It maps to Darwin Core `organismID` and DwC-DP `organism`. A ring change is a capture with `ring_action = replaced` and `previous_ring_number`.

### 7. Precision is explicit

- Dates and times are one ISO 8601 value, as in Darwin Core `eventDate`: a date (`2019-05-06`), or a date and time with its UTC offset (`2019-05-06T06:00:00+03:00`). A time without an offset is refused, so there is never a doubt about the time zone, and a session over midnight simply ends on the next day. A recovery may give a month (`2019-05`) or an interval (`2019-05-01/2019-05-10`), which replaces the schemes' date-accuracy codes.
- Coordinates are decimal WGS 84 with `coordinate_uncertainty` in metres. Minute squares, 10-minute blocks and accuracy classes are kept in `verbatim_coordinates` and converted to the centre of the cell, with its half-diagonal as uncertainty. A grid cell is named by its north-west corner (north edge, west edge), the convention of the African Bird Atlas pentads.

### 8. Effort is numeric

Net count, net length, open and close times are numbers and times, so net-metre-hours can be computed and exported to GBIF's Humboldt extension. Encounters without a session (public recoveries, scheme exports) are allowed.

## Tables

### `sites` (Darwin Core Location)

One place where birds are ringed or encountered: a netting site, a station, a registered scheme site, or the place of a single recovery.

| Field | Type | Required | Darwin Core |
|---|---|---|---|
| `site_id` | string, unique | yes | `locationID` |
| `locality` | string | yes | `locality` |
| `country_code` | ISO 3166-1 alpha-2 | yes | `countryCode` |
| `latitude`, `longitude` | number (WGS 84) | | `decimalLatitude`, `decimalLongitude` |
| `coordinate_uncertainty` | number (m) | | `coordinateUncertaintyInMeters` |
| `verbatim_coordinates` | string (e.g. `0313S 4005E`) | | `verbatimCoordinates` |
| `elevation` | number (m) | | `minimumElevationInMeters` |
| `habitat`, `site_remarks` | string | | `habitat`, `locationRemarks` |

### `sessions` (Darwin Core Event, `eventType = SiteVisit`)

One visit of a ringing team to one site, usually one day.

| Field | Type | Required | Darwin Core |
|---|---|---|---|
| `session_id` | string, unique | yes | `eventID` |
| `site_id` | → `sites` | yes | `locationID` |
| `start_datetime`, `end_datetime` | ISO 8601 with offset | start | `eventDate` interval |
| `protocol` | word: `constant_effort`, `maps`, `targeted`, `opportunistic`, … | | `samplingProtocol` |
| `catching_method` | word: `mist_net`, `trap`, `nest`, `hand`, … | | `samplingProtocol` |
| `net_count`, `net_length` | integer, number (m) | | `sampleSizeValue` |
| `recorded_by` | ringer in charge or group (→ `ringers` when present) | | `recordedBy` |
| `weather`, `session_remarks` | string | | `eco:reportedWeather`, `eventRemarks` |

### `captures` (Darwin Core Occurrence)

One encounter of one bird: first ringing, recapture, resighting or recovery.

| Field | Type | Required | Darwin Core |
|---|---|---|---|
| `capture_id` | string, unique | yes | `occurrenceID` |
| `session_id` | → `sessions` | if caught by the team | `eventID` |
| `bird_id` | string | yes | `organismID` |
| `ring_scheme`, `ring_number` | EURING scheme code, string | yes | eMoF `ring number` |
| `ring_action` | `added`, `present`, `replaced`, `removed` | yes | eMoF |
| `previous_ring_number` | string | if replaced | eMoF |
| `encounter_type` | `marking`, `recapture`, `resighting`, `recovery` | yes | eMoF, `occurrenceRemarks` |
| `datetime` | ISO 8601 with offset; month or interval allowed | if no session | `eventDate` |
| `site_id` | → `sites` | if no session, or away from the session site | `locationID` + location terms |
| `avibase_id` | → `taxa` | yes | `taxonConceptID` (+ names from `taxa`) |
| `vitality` | `alive`, `dead`, `unknown` | | `vitality` |
| `released` | boolean | | eMoF |
| `life_stage` | see above | | `lifeStage` |
| `calendar_year`, `calendar_year_exact` | integer, boolean | | eMoF |
| `age_years_min`, `age_years_max` | number | | eMoF |
| `molt_cycle` | WRP text | | eMoF |
| `age_method` | `plumage`, `skull`, `known_age`, `other` | | eMoF method |
| `sex`, `sex_certainty`, `sex_method` | `male`/`female`/`unknown`; `certain`/`probable`; `plumage`, `brood_patch`, `cloacal_protuberance`, `measurements`, `molecular`, … | | `sex` + eMoF |
| `wing`, `wing_method` | mm; `maximum_chord`, `natural_chord`, `flattened` | | eMoF + `measurementMethod` |
| `tarsus`, `tarsus_method` | mm; `maximum`, `minimum`, `with_toe`, … | | eMoF |
| `bill`, `bill_method` | mm; `to_skull`, `to_feathers`, `to_nostril`, … | | eMoF |
| `head`, `tail`, `p8`, `mass` | mm, g | | eMoF |
| `fat_score`, `fat_scale` | number; `kaiser_1993`, `maps`, `euring`, `safring`, … | | eMoF |
| `muscle_score`, `muscle_scale` | number; scale | | eMoF |
| `brood_patch`, `brood_patch_scale` | integer + scale | | eMoF, `reproductiveCondition` |
| `primary_moult`, `secondary_moult`, `tertial_moult`, `tail_moult`, `body_moult` | strings | | eMoF |
| `manipulation`, `marks` | one or more words, comma-separated | | eMoF |
| `catching_method` | as in `sessions` | | `samplingProtocol` |
| `circumstances` | `ringer_capture`, `field_reading`, `found_dead`, `shot`, `predator`, `collision`, … | recoveries | `causeOfDeath`, `occurrenceRemarks` |
| `net_id` (→ `nets` when present), `colour_marks`, `tag_id` | string | | eMoF, ResourceRelationship |
| `recorded_by` | string (code or ORCID; names only with consent) | | `recordedBy`, `recordedByID` |
| `code_system`, `verbatim_encounter`, `verbatim_age`, `verbatim_sex`, `verbatim_condition`, `verbatim_marks` | string | | `verbatimLifeStage`, eMoF |
| `capture_remarks` | string | | `occurrenceRemarks` |

### `taxa`

| Field | Type | Required | Darwin Core |
|---|---|---|---|
| `avibase_id` | `avibase-XXXXXXXX` | yes, unique | `taxonConceptID` |
| `scientific_name` | string | yes | `scientificName` |
| `vernacular_name` | string | | `vernacularName` |
| `taxon_rank` | `species`, `subspecies`, `genus`, … | | `taxonRank` |
| `checklist` | e.g. `eBird/Clements v2025`, `AviList v2025` | yes | `nameAccordingTo` |

### Optional tables: `nets` and `ringers`

Each fact has one home, so the optional tables hold only what is not elsewhere:

- `nets`: one row per fixed net position (`net_id`, `site_id`, `net_code`, pole coordinates, `length`, `height`, `shelves`, `mesh_size`). A moved net gets a new `net_id`, so rows never change. Session effort stays in `sessions`; which nets were open in a session would be a `session_nets` table (see below). `captures.net_id` names the net.
- `ringers`: one row per code used in `recorded_by` (`ringer_id`, `name` with consent, `orcid`). It is the only place for personal names; dataset credit stays in the package `contributors`.

Frictionless cannot declare a foreign key to a table that may be missing, so `captures.net_id` and `recorded_by` carry a `links_to` property instead, checked by the Ringing DP tests when the table is present. The optional tables point back to the core with normal foreign keys (`nets.site_id` → `sites`).

Scheme species numbers are not kept: their meaning changes between list versions, and the schemes are moving to name-based checklists (AFRING to AviList). A converter matches a scheme number to a taxon once, through the scheme's list of the time.

GBIF matches taxa by name and ignores Avibase IDs, so `scientific_name` is always required. Avibase has no API; IDs can be obtained from the Clements checklist download (`taxon_concept_id`) or Wikidata (P2026).

## Translation tables

Each scheme gets one folder of CSV files (`translations/<code_system>/`), one per concept, read both ways by converters and used to build the [crosswalk]({{ '/crosswalk/' | relative_url }}). Version 0.2 has tables for RSEA 2016, SAFRING 2001, EURING 2020, BBL (age, sex) and ABBBS (encounter):

```
translations/euring_2020/age.csv
code, life_stage, calendar_year, calendar_year_exact, match, note
1,    pullus,     1,             true,                exact,
2,    full_grown, 1,             false,               exact,
3,    full_grown, 1,             true,                exact,  includes juveniles
4,    full_grown, 2,             false,               exact,
5,    full_grown, 2,             true,                exact,
```

```
translations/rsea_2016/age.csv
code, life_stage, calendar_year, calendar_year_exact, match, note
0,    unknown,    ,              ,                    exact,
1,    pullus,     1,             true,                exact,
2,    juvenile,   ,              ,                    exact,  juvenile plumage; calendar year not implied
3,    immature,   ,              ,                    exact,
```

The `match` column (`exact`, `close`, `broad`, `none`) marks where a translation loses information, and the converter logs it. Adding a scheme means adding a folder, not changing the schemas.

## Does it work for every scheme?

| Scheme | Fits without loss? | What needs care |
|---|---|---|
| **EURING 2020** | yes | *Manipulated*, *Moved*, mentioned-vs-concluded pairs, place code: verbatim columns; date and coordinate accuracy classes → intervals and metres |
| **SAFRING** | yes | ages 5–9 → `age_years_min`/`age_years_max`; `Code` `0`, `L`, `X` are ring-stock records, not captures; minute-square corner → centre + uncertainty |
| **RSEA** | yes | ages stay as `life_stage`; `Code 2` split by `catching_method` into recapture/resighting; `S` → remarks; `Cond` 5 and 10 → verbatim |
| **North America (BBL)** | yes | 3-digit status → `vitality`, origin, manipulation + verbatim; inexact date codes → intervals; precision categories → metres; marker details → `colour_marks` (or the marks extension) |
| **MAPS** | yes, with the net extension | WRP → `molt_cycle`; skull and cloacal protuberance as extra columns; net-run effort needs the `session_nets` extension |
| **ABBBS** | yes | age with `+` → `age_years_min` only; time zone code → offset; Locode → `site_id` |
| **New Zealand (FALCON)** | yes | marks before/after an event → marks extension; age bounds `-` (younger than) → `age_years_max` |

## Optional extensions

Added only when a dataset needs them, as separate tables:

| Extension | For | DwC-DP equivalent |
|---|---|---|
| `session_nets` | effort per net and net run (MAPS, CES) | `survey` |
| `marks` | one row per mark per capture: type, colour, code, leg, position, action | `organism-identifier` |
| `measurements` | any other measurement, long format | `occurrence-assertion` |
| `ring_stock` | rings issued, lost, destroyed | – |

## Publishing to GBIF

1. **Now:** a converter writes a Darwin Core Archive: `sessions` → Event core (with Humboldt effort), `captures` → Occurrence (with `organismID`), measurements and scores → Extended MeasurementOrFact, tags → ResourceRelationship. Upload through an IPT as a sampling-event dataset. This is how Camtrap DP works today.
2. **Later:** when GBIF accepts DwC-DP, map directly: `sessions` → `event` + `survey`, `captures` → `occurrence` + `occurrence-assertion`, `bird_id` → `organism` + `organism-identifier`.

See [GBIF and Darwin Core]({{ '/schemes/gbif/' | relative_url }}) for the field-level mapping.

## Decisions taken in v0.2, and still open

1. **Names.** Taken: snake_case Darwin Core names where the meaning is identical (`life_stage`, `vitality`, `sex`, `country_code`), shorter names elsewhere (`latitude`, as in Camtrap DP); each field states its Darwin Core term in `dwc`.
2. **Wide or long biometrics.** Taken: common measurements as columns, anything else as extra columns now and in a `measurements` extension later.
3. **One captures table, or captures + recoveries.** Taken: one table; `encounter_type` and an optional session cover both.
4. **Places and times.** Taken: places are rows of `sites`, referenced by sessions and by encounters outside a session, so a session holds only `site_id`. Dates and times are single ISO 8601 values with a UTC offset (`start_datetime`, `end_datetime`, `datetime`) rather than separate date, time and offset columns.
5. **Species numbers.** Taken: not kept. Taxa are Avibase concepts with a name in a stated checklist.
6. **Where the vocabularies live.** Taken: CSV files in this repository. **Open**: a resolvable IRI per term (needed for GBIF `measurementTypeID` and `measurementValueID`), possibly through the GBIF vocabulary server or NERC.
7. **Open: governance.** To be proposed as a way forward to unify schemes, the vocabularies and translation tables should be reviewed by EURING, AFRING, the BBL and ABBBS. A first step could be a presentation to the EURING general meeting and the TDWG Machine Observations / Animal Movement groups.
