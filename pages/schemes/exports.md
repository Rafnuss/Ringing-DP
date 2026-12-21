---
title: Exports
permalink: /schemes/exports/
---

A Ringing DP is the master copy of a dataset. The files that other platforms need are derived from it. This page says which platforms are worth an export and how each one maps. Exports go one way only: none of these platforms holds enough to rebuild a Ringing DP. Exporters are not part of this repository. It defines the format and the mappings, and code built on them lives in separate packages.

{:.alert .alert-info}
Checked on 19 December 2026 from help pages, manuals, public APIs and source code, without logging in. euring.org was down for maintenance that day. Points not confirmed in a primary source are marked **unverified**: check them with the platform before relying on them.

* Contents
{:toc}

## Where mappings live

Each fact has one home, so the documentation and any code built on it cannot disagree.

| What | Home | Used by |
|---|---|---|
| Fields, types, rules; the Darwin Core term and rule of each field (`dwc`, `dwc_rule`) | the table schemas (`*-table-schema.json`) | validation, the table pages, the [GBIF]({{ '/schemes/gbif/' | relative_url }}) mapping tables, exporters |
| Allowed values | `vocabularies/*.csv`, copied into the schemas by a script | as above |
| Scheme codes ↔ values | `translations/<code_system>/*.csv` (the [translation tables]({{ '/crosswalk/' | relative_url }})) | import from and export to the schemes; the EURING codes also serve EuroCES and GRIEL |
| Which field goes where on a platform | this page, naming fields as `table.field` (the tests check that each one exists) | exporters |

An exporter reads the schemas and translation tables; it does not copy them. A platform code list that no scheme shares, such as the Trektellen count types or the eBird protocol code, is given below as a rule. It is not stored as a table.

## General rules for any export

1. **Effort comes from `sessions` only.** Never derive it from the captures. Reports never count as effort.
2. **One bird counts once per session.** Totals count distinct `captures.bird_id`, at the bird's first capture in the session.
3. **Retrap or ringed elsewhere.** A recapture is a retrap when the same `captures.bird_id` has a `marking` capture in the dataset; otherwise the bird was ringed elsewhere.
4. **Local time.** Platforms that want a date and clock time get the local time of the ISO 8601 value, using its UTC offset.
5. **Taxa.** Map `captures.avibase_id` to the platform's checklist (EURING species code, Clements for eBird, the Trektellen list, ITIS for Movebank) through the Avibase concept. List what does not match; do not guess.
6. **Codes.** Take scheme codes from the translation tables, read backwards. Where several codes give the same value, use the code the table marks `exact`.
7. **What does not fit stays behind.** Fields the platform cannot hold stay in the Ringing DP. They go into a comment field only where this page says so.
8. **Names.** With consent, use `ringers.name` or format the available name parts as described in the [ringer table]({{ '/tables/ringers/' | relative_url }}). Use the ringer code when no publishable name is available. Omit email, phone and postal address from public exports.

## Summary

| Target | Unit | Route | Status |
|---|---|---|---|
| [GBIF]({{ '/schemes/gbif/' | relative_url }}) | session (event) + captures (occurrences) | Darwin Core Archive through an IPT | mapped on its own page |
| EURING 2020 | one encounter | pipe-delimited text file | mapped on the [EURING]({{ '/schemes/euring/' | relative_url }}) page and in `translations/euring_2020/` |
| [EuroCES](#euroces) | one capture in a standard visit | flat file | mapped below |
| [MAPS effort](#maps-effort) | one session (net group × date) | MAPSNet CSV template | mapped below |
| [eBird](#ebird) | checklist with counts per species | eBird Record Format CSV | mapped below |
| [Trektellen](#trektellen) | count with totals per species | web form | mapped below |
| [Movebank](#movebank) | one tag deployment | reference-data CSV | mapped below |
| [National entry systems](#national-entry-systems) | one capture | per scheme (GRIEL XML, DemOn CSV, …) | EURING codes plus a thin adapter |
| [Not worth an export](#not-worth-an-export) | – | – | Observation.org, ornitho, cr-birding, iNaturalist, … |

## EuroCES

The EURING Pan-European Constant Effort Sites database pools national CES data. It takes one row per capture, with the site and visit fields repeated on each row. Only captures from standard visits in the standard nets count. Field list from the BTO's `cesr` package, which reads EuroCES files ([`readces.R`](https://github.com/btorobrob/cesr/blob/master/R/readces.R)); analysis in Robinson (2024), *Ringing & Migration* 38: 29–37.

Rows: captures in sessions with `sessions.protocol` `constant_effort` and a `sessions.visit_period`. Additional visits and extra nets are separate sessions (see [sessions]({{ '/tables/sessions/' | relative_url }}#constant-effort-and-maps-sessions)), so they drop out.

| EuroCES | Ringing DP | Rule |
|---|---|---|
| `countryID`, `siteID` | site coordinates, `sites.site_id` | resolve the country from the site location and look up the national CES codes |
| `lat`, `long` | `sites.latitude`, `sites.longitude` | |
| `habitat` | – | one of `DS`, `FA`, `GN`, `RB`, `WD`, `WS`, chosen per site when exporting (`sites.habitat` is free text) |
| `visit` | `sessions.visit_period` | 1–13 |
| `day`, `month`, `year` | `sessions.start_datetime` | local date |
| `netlength` | `sessions.net_length`, or the sum over `sessions.net_ids` | metres; the same on every visit |
| `StartTime`, `EndTime` | `sessions.start_datetime`, `sessions.end_datetime` | local, 24 h |
| `scheme`, `ring` | `captures.ring_scheme`, `captures.ring_number` | Convert the scheme value to its [EURING code]({{ '/crosswalk/#ring-issuer-codes' | relative_url }}). |
| `species` | `captures.avibase_id` | EURING species code |
| `sex` | `captures.sex` | EURING code from `translations/euring_2020/sex.csv` |
| `age` | `captures.calendar_year`, `captures.calendar_year_exact`, `captures.life_stage` | EURING code from `translations/euring_2020/age.csv`, then codes above 4 become 4 (adult); 3 is the juvenile |
| `wing`, `weight`, `fat` | `captures.wing`, `captures.mass`, `captures.fat_score` | fat on the national scheme's scale (`captures.fat_scale`) |
| `brood`, `moult` | `captures.brood_patch`, `captures.primary_moult` | scale and coding **unverified** |
| `weighTime` | `captures.datetime` | local time |
| `p3` | the extra column `third_primary` ([extensions]({{ '/extensions/' | relative_url }})) | |

## MAPS effort

The MAPS banding file is covered on the [North America]({{ '/schemes/north-america/' | relative_url }}) page. The effort file has one row per date and group of nets with the same opening and closing times ([MAPS Manual 2026](https://www.birdpop.org/docs/misc/MAPSManual26.pdf), pp. 31–33). That group is a Ringing DP session, so the file has one row per session with `sessions.protocol` `maps`. The column headers of the MAPSNet template are **unverified**.

| MAPS | Ringing DP | Rule |
|---|---|---|
| location and station code (4 characters each) | `sessions.site_id` | the MAPS codes, if `site_id` is not already one |
| intended period | `sessions.visit_period` | 1–12; the sub-period (A–J) is not stored |
| date | `sessions.start_datetime` | local date |
| net numbers | `nets.net_code` of the nets in `sessions.net_ids` | |
| open and close time | `sessions.start_datetime`, `sessions.end_datetime` | local, rounded to 10 minutes |
| net hours | `nets.length` (or `sessions.net_length`) and the session duration | Σ length / 12 m × hours, to 0.01 |

## eBird

eBird has a *Banding/Ringing* protocol (`P33`) for birds recorded because they were caught. For each session eBird asks for two checklists: a complete list of birds seen and heard, and a banding list of the caught birds only, flagged as not complete ([eBird protocols](https://support.ebird.org/support/solutions/articles/48000950859-guide-to-ebird-protocols)). Ringing DP can give the second list. Import is through the [eBird Record Format](https://support.ebird.org/support/solutions/articles/48000907878) CSV: one row per species, no header, no age or sex. Whether imported `P33` checklists are still accepted unchanged is **unverified**.

| eBird | Ringing DP | Rule |
|---|---|---|
| common name, genus, species | `captures.avibase_id` | eBird (Clements) taxon |
| number | `captures.bird_id` | distinct birds of the taxon in the session (new and retrapped) |
| location name, latitude, longitude | `sites.locality`, `sites.latitude`, `sites.longitude` | |
| country code | site coordinates | derive from the location where unambiguous |
| date, start time | `sessions.start_datetime` | local |
| duration | `sessions.start_datetime`, `sessions.end_datetime` | minutes |
| protocol | – | `Banding` |
| all observations reported | – | `N` |
| number of observers | – | not in Ringing DP; asked when exporting |
| checklist comments | `sessions.net_length`, `sessions.sound_lure`, `sessions.weather` | short text |

## Trektellen

[Trektellen](https://www.trektellen.org) is a platform for migration counts that ringing stations also use. Each station is a Trektellen site. A count has a header (time, weather, effort) and, per species, the number of birds newly ringed, retrapped and ringed elsewhere. Data are entered through web forms; a file upload was not found (**unverified**). Checked on a Trektellen test ringing site.

One count per session:

| Trektellen | Ringing DP | Rule |
|---|---|---|
| date, start, to | `sessions.start_datetime`, `sessions.end_datetime` | local; `24:00` for a full day |
| count type | `sessions.protocol`, `sessions.catching_method` | `standardised` → *Standardised ringing scheme*; `constant_effort`, `maps` → *CES / MAPS*; `dazzling` → *Dazzle-netting*; otherwise empty. *Migration*, *winter*, *ducks* and *incomplete* are not protocols; *RAS* corresponds to `targeted` |
| comments weather | `sessions.weather` | |
| wind, cloud, precipitation, humidity, pressure, visibility, temperature | the weather columns of `sessions` ([extensions]({{ '/extensions/' | relative_url }}#extra-columns-in-sessionscsv)) | same units |
| meters nets open | `sessions.net_length`, or the sum over `sessions.net_ids` | |
| sound | `sessions.sound_lure` | empty when `none` |
| observers | `sessions.ringer_id` | |
| comments | `sessions.session_remarks` | |
| species | `captures.avibase_id` | Trektellen list (IOC) |
| newly ringed | `captures.encounter_type` | `marking` |
| retraps, other ringed | `captures.encounter_type` | `recapture`, split by general rule 3 |

Birds can also be entered one by one (*All details*). Age then comes from `captures.calendar_year` when it is exact (*1cy* … *4cy*; *>1cy* when not exact from year 2), otherwise from `captures.life_stage` (*juvenile*, *subadult*, *adult*, `immature` as *non-adult*). Sex is *male* or *female* from `captures.sex`. *Bird died* comes from `captures.vitality`. *Caught, not ringed* has no Ringing DP equivalent, and neither has plumage (morphs, eclipse).

## Movebank

Movebank reference data hold one row per tag deployment ([attribute dictionary](https://www.movebank.org/cms/movebank-content/movebank-attribute-dictionary)). A `captures.tag_id` identifies the physical device and can recur across deployments. Use the device, bird and encounter dates to match an existing deployment. Use documented fitting or removal events for the start and end dates where known.

| Movebank | Ringing DP | Rule |
|---|---|---|
| tag ID | `captures.tag_id` | |
| animal ID | `captures.bird_id` | |
| animal ring ID | `captures.ring_scheme`, `captures.ring_number` | |
| animal marker ID | `captures.colour_marks` | |
| animal taxon | `captures.avibase_id` | scientific name (ITIS) |
| animal sex, life stage, mass | `captures.sex`, `captures.life_stage`, `captures.mass` | sex as `m`, `f`, `u` |
| deploy-on timestamp, latitude, longitude | `captures.datetime` (or `sessions.start_datetime`), `sites.latitude`, `sites.longitude` | UTC |
| deploy-on person | `captures.ringer_id` | |
| deploy-on measurements | `captures.wing`, `captures.fat_score`, … | key:value list |
| deploy-off timestamp | `captures.datetime` or `reports.datetime` of the retrieval | |

Tag mass and attachment are properties of the tag, not of the capture. They belong in the tag's own package ([GeoLocator DP](https://geopressure.org/GeoLocator-DP/) or Movebank).

## National entry systems

Most European schemes take records from ringers through their own software or portal, and send EURING to the EURING Data Bank. They use EURING code values, but rarely a plain EURING file, and none takes session or effort data. The route is therefore the same everywhere: take the EURING code of each value from `translations/euring_2020/`, then write the scheme's file layout.

| Scheme | Route | Format |
|---|---|---|
| Netherlands, Vogeltrekstation **GRIEL** | bulk upload (extra right needed) | XML against a public XSD, one capture per element, EURING 2000 codes, ISO dates, decimal coordinates; per capture also the net number (`nets.net_code` of `captures.net_id`) and the CES period (`sessions.visit_period`); a project ID given by the ringer ([manual](https://cdn.shopify.com/s/files/1/0707/3100/6267/files/Handleiding_Bulkupload.pdf)) |
| Denmark, Copenhagen Ringing Centre | upload by agreement, for stations with their own database | Excel form, or CSV in EURING 2000 ([guide 2024](https://rc.ku.dk/til-ringmaerkeren/ringmaerker/Vejledning_afrapportering_2024.pdf)) |
| UK & Ireland, BTO **DemOn** | bulk upload (**unverified**) | CSV with DemOn columns and BTO codes (**unverified**); provisional sex maps to `captures.sex_certainty` `probable` |
| Germany (Helgoland, Radolfzell) | desktop program RING | its own export; "a comparable format" allowed by Radolfzell ([guidelines](https://www.ab.mpg.de/328733/Richtlinien-Stand-2021-05-27.pdf)) |
| Norway | desktop program RingAccess | its own exchange format based on EURING 2000 ([manual](https://nhm.uio.no/kunnskapsunivers/zoologi/fugl/ringmerking/Programmer/RingAccess_English.pdf)) |
| Switzerland | desktop program RingExt, uploaded to the ringing centre; online successor in development | EURING fields; import of other files **unverified** |
| Sweden, Finland, France, Spain, Austria, Italy | own programs, portals or Excel templates | not documented publicly (**unverified**) |

EURING 2000 and 2020 share most code values; check the few that differ before writing a 2000-coded file.

## Not worth an export

- **Observation.org** has fields that suit handled birds (method *caught, measured and released*, activity *ring bearing*; [public API](https://observation.org/api/v1/species-groups/1/attributes/)), but no documented bulk import.
- **ornitho / Biolovision** records a ring inscription per sighting. Its [xlsx import](https://help.biolovision.net/Importing_your_data) has no ring or capture columns, and in Switzerland ringing data go to the ringing centre, not to ornitho.
- **cr-birding.org** has an import for colour-ring projects, but its format is not published. It would also need structured colour marks (`mark_history` on the [extensions]({{ '/extensions/' | relative_url }}) page).
- **iNaturalist, migraction.net, BirdLasser, EuroBirdPortal**: nothing specific to ringing. EuroBirdPortal is fed through eBird, Observation.org, ornitho and Trektellen.
- **BTO CES and RAS** reach EuroCES through the BTO, so the EuroCES export covers them.
