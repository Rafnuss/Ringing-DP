---
title: Export to Trektellen
permalink: /schemes/trektellen/
---

[Trektellen](https://www.trektellen.org) is an online platform for migration counts, run since 2001. Ringing stations use it too: each station is a Trektellen site, and for each day or period it enters a count with a header (time, weather, effort) and the number of birds of each species newly ringed, retrapped and ringed elsewhere. Its graphs and phenology pages then put ringing totals next to visual migration counts.

Trektellen holds **totals, not individual birds**, so the route is one-way: a Ringing DP can be summarised into Trektellen counts, but Trektellen counts cannot be turned back into captures. Ring numbers, biometrics and moult stay in the Ringing DP.

{:.alert .alert-info}
Checked on 19 December 2026 on the count-header and species-entry forms of a Trektellen test ringing site. Data are entered there through web forms; whether Trektellen accepts a file upload or an API for ringing counts was not checked (**unverified**).

## Count header ← `sessions`

One Trektellen count per session. A session with a constant set of nets maps directly to one count with its start and end time.

| Trektellen | Ringing DP | Rule |
|---|---|---|
| Date | `start_datetime` | local date of the start |
| Start, to | `start_datetime`, `end_datetime` | local times; Trektellen writes `24:00` for a full day |
| Count type | `protocol`, `catching_method` | `standardised` → *Standardised ringing scheme*; `constant_effort`, `maps` → *CES / MAPS*; `catching_method` `dazzling` → *Dazzle-netting*; otherwise `-` (see below) |
| Comments weather | `weather` | |
| Wind direction, force, cloud cover, altitude (cloud cover), precipitation, during, humidity, air pressure, visibility, temperature | the [weather columns]({{ '/extensions/' | relative_url }}#extra-columns-in-sessionscsv) of `sessions` | units are the same (Beaufort, oktas, m, %, hPa, °C); left empty when the columns are absent |
| Meters nets open | `net_length`, or the sum of the lengths of the `net_ids` nets | |
| Sound | `sound_lure` | species played; empty when `none` |
| Observers | `recorded_by` | the names from `ringers` only with the ringers' consent, otherwise the code |
| Comments | `session_remarks` | |

The Trektellen count types *migration* and *winter* are seasons, *ducks* is a target group, and *incomplete* means a partial count or one not at the main location. None of these is a Ringing DP protocol; the exporter leaves the count type empty for them, or the user picks it. *RAS* (Retrapping Adults for Survival, BTO) corresponds to `protocol` `targeted`.

## Species totals ← `captures`

For each count, the captures of the session are grouped by taxon. Each bird (`bird_id`) is counted once per count, at its first capture in the session.

| Trektellen | Ringing DP | Rule |
|---|---|---|
| Species | `avibase_id` | matched by scientific name to the Trektellen species list (which follows IOC); taxa that do not match are listed for the user |
| Newly ringed | `encounter_type` = `marking` | |
| Retraps | `encounter_type` = `recapture`, and the bird has a `marking` capture in the dataset | ringed by the station itself |
| Other ringed | `encounter_type` = `recapture`, and the bird has no `marking` capture in the dataset | ringed elsewhere (another station or scheme) |

## Details per bird (optional)

Trektellen can also record birds one by one under *All details*: age, sex, plumage, time, group and type. These come from single captures:

| Trektellen | Ringing DP | Rule |
|---|---|---|
| Age: *1cy*, *2cy*, *3cy*, *4cy* | `calendar_year` 1–4 with `calendar_year_exact` = `true` | |
| Age: *>1cy (imm)* | `calendar_year` = 2, `calendar_year_exact` = `false` | |
| Age: *juvenile*, *subadult*, *adult*, *non-adult* | `life_stage` `juvenile`, `subadult`, `adult`, `immature` | when `calendar_year` is empty; `pullus` and `full_grown` (which may be a juvenile) give `-`, and *non-juv* is not produced |
| Sex: *male*, *female* | `sex` | *female type* is not produced |
| Plumage: summer, winter, morphs, eclipse | – | not in Ringing DP |
| Time | `datetime` | local time |
| Type: *Bird died* | `vitality` = `dead` | |
| Type: *Caught, not ringed* | – | Ringing DP has no capture without a ring |
| Remarks | `capture_remarks` | |

## What Ringing DP took from Trektellen

- **`sessions.sound_lure`.** A sound lure changes what is caught, so it belongs with the effort. It was missing from Ringing DP.
- **Weather columns.** Trektellen's structured weather became optional [extra columns]({{ '/extensions/' | relative_url }}#extra-columns-in-sessionscsv) of `sessions`, with the same units; `weather` stays free text.
