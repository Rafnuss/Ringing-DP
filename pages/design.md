---
title: Design rationale
permalink: /design/
---

**Status: draft, for discussion.** A first draft of Ringing DP stored RSEA codes; the current draft implements the scheme-neutral design below in the [table schemas]({{ '/tables/captures/' | relative_url }}), [vocabularies]({{ '/vocabularies/' | relative_url }}) and [translation tables]({{ '/crosswalk/' | relative_url }}). It builds on the [comparison of ringing schemes]({{ '/schemes/' | relative_url }}) and on the [GBIF and Darwin Core]({{ '/schemes/gbif/' | relative_url }}) review.

## Goals

1. **One format for every scheme.** Data from EURING, AFRING (SAFRING, RSEA), North America (BBL, MAPS), ABBBS, New Zealand and others fit without loss.
2. **Readable without a manual.** Values are words (`male`, `recapture`, `minimum`), not scheme codes.
3. **Easy conversion from each scheme.** Translation tables, one per scheme, turn old codes into Ringing DP values and back.
4. **GBIF-ready.** Every field maps to a Darwin Core term or to a MeasurementOrFact row, and the structure follows the [Darwin Core Data Package](https://dwc.tdwg.org/dp/) (DwC-DP, ratified 2026) so that a later move to DwC-DP is a renaming.
5. **Simple first.** Three required tables; anything else is optional.

## Principles

### 1. Words, not codes

Every categorical field takes short snake_case words from a Ringing DP vocabulary. Field forms and apps may still use single keys for speed; the key is translated when the record is saved.

### 2. One fact per field

Old codes often pack several facts into one character. Ringing DP splits them:

| Old code | Facts in it | Ringing DP fields |
|---|---|---|
| EURING *Condition* `8` | alive, healthy, released by a ringer | `vitality = alive`, `released = true` |
| EURING *Metal ring information* `2` | ring added, on the tarsus | `ring_action = added` (the position is kept in the verbatim code) |
| ABBBS `Status` | bird alive/dead × band action | `vitality`, `ring_action` |
| AFRING `Code` `L` | a ring, not a bird: ring lost | not an encounter; a ring-stock record (extension) |
| BBL sex `6` | male, sexed at a later capture | `sex = male`, `sex_method = known_sex` |
| BBL 3-digit status | condition, origin, treatment, markers | `vitality`, `manipulation`, `marks` |

### 3. Age systems kept apart

The schemes use three incompatible age systems. Ringing DP gives each its own field, and each scheme fills only what it actually knows:

| Field | Values | Filled by |
|---|---|---|
| `life_stage` | `pullus`, `juvenile`, `immature`, `subadult`, `adult`, `full_grown`, `unknown` | plumage systems (RSEA, SAFRING 1–4, Japan, NZ `P/J/A`), and the pullus (and, when noted, juvenile) codes of EURING and BBL |
| `calendar_year` + `calendar_year_exact` | integer ≥ 1 + true/false (false = "this or older") | calendar-year systems (EURING, BBL) |
| `age_years_min`, `age_years_max` | numbers (max empty when open-ended) | age in years (ABBBS `1+`, NZ, SAFRING 5–9) |
| `moult_cycle` | WRP code as text, e.g. `FCF`, `DCB` | MAPS |

Examples: EURING `5` → `calendar_year = 2`, exact. EURING `6` → `3`, not exact. BBL `AHY` → `2`, not exact. AFRING `3` → `life_stage = immature`, calendar year empty. No age is guessed across systems.

### 4. Always keep the original code

Every coded field can be stored verbatim next to its translation: `verbatim_encounter`, `verbatim_age`, `verbatim_sex`, `verbatim_condition`, `verbatim_marks` plus one `code_system` per record (`euring_2020`, `afring`, `bbl`, `maps`, `abbbs`, `nz_falcon`). This follows Darwin Core's own `verbatim…` pattern. Nothing is lost, an exact export back to the scheme stays possible, and a wrong translation can be fixed by re-running the lookup. A dataset collected directly in Ringing DP leaves the verbatim columns empty.

### 5. Scores keep their scale

Scores without a common meaning are stored as numbers with the name of their scale: `fat_score = 3`, `fat_scale = kaiser_1993`. Fat (Kaiser 0–8, MAPS 0–7, EURING), pectoral muscle and brood patch work this way. Moult strings (`5555432100`) are already shared and stay as they are.

### 6. The bird is an entity

`bird_id` identifies the individual across all its encounters (in `captures` and `reports`) and ring changes. By default it is the EURING scheme code plus the first ring, e.g. `GPN:K58415`. It maps to Darwin Core `organismID` and DwC-DP `organism`. A ring change is a recapture with `ring_action = replaced` and `previous_ring_number`.

### 7. Precision is explicit

- Dates and times are one ISO 8601 value, as in Darwin Core `eventDate`: a date (`2019-05-06`), or a date and time with its UTC offset (`2019-05-06T06:00:00+03:00`). A time without an offset is refused, so there is never a doubt about the time zone, and a session over midnight simply ends on the next day. A report may give a month (`2019-05`) or an interval (`2019-05-01/2019-05-10`), which replaces the schemes' date-accuracy codes.
- Coordinates are decimal WGS 84 with `coordinate_uncertainty` in metres. A place that is an area (a minute square, a 10-minute block, a reserve, a coarsened private place) is given as an optional GeoJSON `geometry`; `latitude`/`longitude` are then its centre and `coordinate_uncertainty` stays empty. The scheme's own square label is not kept: it can be recomputed from the geometry. A grid cell is named by its north-west corner (north edge, west edge), the convention of the African Bird Atlas pentads.

### 8. Effort is numeric

Net count, net length, open and close times are numbers and times, so net-metre-hours can be computed and exported to GBIF's Humboldt extension.

### 9. Effort decides the table

A bird caught and handled in a session of the dataset, that is under a recorded ringing effort, is a **capture**. Every other encounter (a resighting, a bird found by the public, a recapture by another ringer or a ringing by another scheme, as reported) is a **report**, in its own optional table with its own date and place. The two tables share the fields that describe the bird and its rings, and `bird_id` joins them into the bird's history. Effort and catch rates come from captures only, and a GBIF sampling-event export never mixes the two. The words are defined in the [glossary]({{ '/glossary/' | relative_url }}).

## Tables

Three required tables, `sites`, `sessions` and `captures`, and four optional ones, `reports`, `taxa`, `nets` and `ringers`. Their fields, types and Darwin Core terms are on the table pages ([sites]({{ '/tables/sites/' | relative_url }}), [sessions]({{ '/tables/sessions/' | relative_url }}), [captures]({{ '/tables/captures/' | relative_url }}), [reports]({{ '/tables/reports/' | relative_url }}), [taxa]({{ '/tables/taxa/' | relative_url }}), [nets]({{ '/tables/nets/' | relative_url }}), [ringers]({{ '/tables/ringers/' | relative_url }})); this page explains the choices behind them.

- **Places** where the dataset catches birds are rows of `sites`, referenced by sessions and nets, so a session holds only `site_id`.
- **Sessions** carry the time window (`start_datetime`, `end_datetime`) and the effort.
- **Captures** hold one bird caught in a session, with words from the vocabularies, the scheme's original codes in `verbatim_*` columns, and the method or scale next to each measurement and score.
- **Reports** (optional) hold the encounters outside the sessions, each with its own date and place (coordinates, or a `site_id` when it happened at a site of the dataset). A dataset that only holds reports, such as a scheme's export of birds found, leaves `sessions` and `captures` empty.
- **Taxa** are identified by `captures.avibase_id`, an Avibase taxon concept; names and ranks are computed from it and a checklist.

### Optional tables: `reports`, `taxa`, `nets` and `ringers`

Each fact has one home, so the optional tables hold only what is not elsewhere:

- `reports`: one row per encounter outside the sessions (see principle 9). It repeats the fields that describe the bird and its rings, not the measurements, effort or net of a capture; a report with measurements keeps them as extra columns.
- `taxa`: one row per taxon for which the dataset keeps a name or code of its own (`avibase_id`, `taxon_code`, `scientific_name` with its `checklist`, `vernacular_name`). Without it, names come from `avibase_id`.
- `nets`: one row per fixed net position (`net_id`, `site_id`, `net_code`, pole coordinates, `length`, `height`, `shelves`, `mesh_size`). A moved net gets a new `net_id`, so rows never change. Session effort stays in `sessions`; which nets were open in a session is `sessions.net_ids`. `captures.net_id` names the net.
- `ringers`: one row per code used in `recorded_by` (`ringer_id`, `name` with consent, `orcid`). It is the only place for personal names; dataset credit stays in the package `contributors`.

Frictionless cannot declare a foreign key to a table that may be missing, so `avibase_id`, `captures.net_id` and `recorded_by` carry a `links_to` property instead, checked by the Ringing DP tests when the table is present. The optional tables point back to the core with normal foreign keys (`nets.site_id` and `reports.site_id` → `sites`).

Scheme species numbers are not kept: their meaning changes between list versions, and the schemes are moving to name-based checklists (AFRING to AviList). A converter matches a scheme number to a taxon once, through the scheme's list of the time.

GBIF matches taxa by name and ignores Avibase IDs, so an export always writes `scientificName`: from `taxa` when given, otherwise looked up from `avibase_id` in the checklist. Avibase has no API; IDs can be obtained from the Clements checklist download (`taxon_concept_id`) or Wikidata (P2026).

## Translation tables

Each scheme gets one folder of CSV files (`translations/<code_system>/`), one per concept, read both ways by converters and used to build the [crosswalk]({{ '/crosswalk/' | relative_url }}). The draft has tables for AFRING (the codes of SAFRING and the RSEA), EURING 2020, BBL and ABBBS:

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
translations/afring/age.csv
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
| **SAFRING** | yes | ages 5–9 → `age_years_min`/`age_years_max`; `Code` `0`, `D`, `L` are ring-stock records, not encounters; `3` and `X` are reports (`found`); minute-square corner → centre + uncertainty |
| **RSEA** | yes | ages stay as `life_stage`; `Code 2` is a recapture in `captures`, or a resighting in `reports` when the bird was not caught; `S` → remarks; `Cond` 5 and 10 → verbatim |
| **North America (BBL)** | yes | 3-digit status → `vitality`, `manipulation` + verbatim; how obtained → `encounter_type` and `circumstances` (most codes are reports); inexact date codes → intervals; precision categories → metres; marker details → `colour_marks` (or the marks extension) |
| **MAPS** | yes, with the net extension | WRP → `moult_cycle`; skull and cloacal protuberance as extra columns; net-run times need the `session_nets` extension |
| **ABBBS** | yes | age with `+` → `age_years_min` only; time zone code → offset; Locode → `site_id` |
| **New Zealand (FALCON)** | yes | marks before and after each encounter → `mark_history` extension; age bounds `-` (younger than) → `age_years_max` |

## Optional extensions

Tables that could be added when a dataset needs them (`session_nets`, `mark_history`, `measurements`, `ring_stock`) are on the [extensions]({{ '/extensions/' | relative_url }}) page.

## Publishing to GBIF

1. **Now:** a converter writes a Darwin Core Archive: `sessions` → Event core (with Humboldt effort), `captures` → Occurrence (with `organismID`), `reports` → Occurrence with its own date and place (one event per report, without effort), measurements and scores → Extended MeasurementOrFact, tags → ResourceRelationship. Upload through an IPT as a sampling-event dataset. This is how Camtrap DP works today.
2. **Later:** when GBIF accepts DwC-DP, map directly: `sessions` → `event` + `survey`, `captures` and `reports` → `occurrence` + `occurrence-assertion`, `bird_id` → `organism` + `organism-identifier`.

See [GBIF and Darwin Core]({{ '/schemes/gbif/' | relative_url }}) for the field-level mapping.

## Decisions taken so far, and still open

1. **Names.** Taken: snake_case Darwin Core names where the meaning is identical (`life_stage`, `vitality`, `sex`, `country_code`), shorter names elsewhere (`latitude`, as in Camtrap DP); each field states its Darwin Core term in `dwc`.
2. **Wide or long biometrics.** Taken: common measurements as columns, anything else as extra columns now and in a `measurements` extension later.
3. **One encounter table, or two.** Taken: two, split by effort. `captures` holds the birds caught in a session of the dataset; the optional `reports` holds every other encounter (resightings, birds found, encounters reported by other ringers or schemes) with its own date and place. A first draft kept one table with an optional session, which needed a `sites` row for every one-off place and mixed effort-less records into a sampling-event export. *Recovery*, *control* and *retrap* are not used, because the schemes give them different meanings (see the [glossary]({{ '/glossary/' | relative_url }})).
4. **Places and times.** Taken: the places where the dataset catches birds are rows of `sites`, referenced by sessions and nets, so a session holds only `site_id`; a report holds its own coordinates. Dates and times are single ISO 8601 values with a UTC offset (`start_datetime`, `end_datetime`, `datetime`) rather than separate date, time and offset columns.
5. **Species numbers.** Taken: not kept. Taxa are Avibase concepts; names are computed, and the optional `taxa` table only keeps a dataset's own names or codes.
6. **Where the vocabularies live.** Taken: CSV files in this repository. **Open**: a resolvable IRI per term (needed for GBIF `measurementTypeID` and `measurementValueID`), possibly through the GBIF vocabulary server or NERC.
7. **Open: governance.** To be proposed as a way forward to unify schemes, the vocabularies and translation tables should be reviewed by EURING, AFRING, the BBL and ABBBS. A first step could be a presentation to the EURING general meeting and the TDWG Machine Observations / Animal Movement groups.
