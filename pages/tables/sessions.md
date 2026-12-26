---
layout: schema
title: sessions.csv
permalink: /tables/sessions/
schema: sessions-table-schema
---

## Recording net effort

Effort can be entered at four levels of precision. Use the most precise one the original records allow, and never invent what was not recorded.

| Level | Recorded in the original data | Fill in `sessions` | `nets` table |
|---|---|---|---|
| 1 | which nets were open | `net_ids` (`net_count` and `net_length` left empty: they are computed) | one row per net, with its `length` or both poles |
| 2 | total net length, with or without the number of nets | `net_length` (and `net_count`) | not needed |
| 3 | only the number of nets | `net_count` | not needed |
| 4 | nothing | all three empty | not needed |

Rules:

1. **All nets of a session are open from start to end.** `net_ids`, `net_count` and `net_length` describe the nets that were open for the whole of `start_datetime` to `end_datetime`. If nets were opened or closed at other times, or the team moved nets during the day, make one session per period with a constant set of nets. Net-metre-hours are then the net length times the duration.
2. **Level 1 wins.** When `net_ids` is given, the count is the number of nets listed and the length is the sum of their lengths (`nets.length`, or the distance between the poles when `length` is empty). Leave `net_count` and `net_length` empty. Give `net_length` anyway only when the listed nets have no length; it is then the total.
3. **Empty means not recorded, `0` means no net.** Use `0` only when no net was used. Do not fill in the usual or the maximum number of nets for sessions where it was not noted. Do not compute a length from a count and a standard net length unless that standard is documented for the whole dataset.
4. **Lists are written in full.** A sheet note such as "Nets 1, 3-6, 8" becomes `mwamba-plot-28:1,mwamba-plot-28:3,mwamba-plot-28:4,mwamba-plot-28:5,mwamba-plot-28:6,mwamba-plot-28:8`, the `net_id` of each net, without spaces.
5. **Length is in metres, summed over nets**: ten 12 m nets are `net_length` 120. Height, shelves and mesh size are not part of it; they belong to `nets`.
6. **Captures are not effort.** `net_ids` is the nets that were open, not those that caught a bird, and `captures.net_id` does not have to be a listed net of the session. Do not derive effort from the captures.
7. **Other methods.** `net_count` and `net_length` are for mist nets. For a trap, a clap net or other devices, list them as rows of `nets` and in `net_ids` if their number matters (`captures.net_id` already names a trap); otherwise leave all three fields empty. Effort of these methods (trap-hours, number of rounds) is not described yet.

Each listed net must belong to the session's site. List each ID once and quote the CSV cell when it contains commas.

## Constant-effort and MAPS sessions

CES and MAPS analyses use only the standard visits and the standard nets, so a dataset must let the exporter keep them apart:

1. **A standard visit** has `protocol` `constant_effort` (or `maps`) and its `visit_period` number from the national programme.
2. **An additional visit** at the same site (outside the standard periods, or a second visit in one period) gets another `protocol` (`standardised` or `opportunistic`) and no `visit_period`.
3. **Extra nets** opened during a standard visit are a separate session at the same site and time, with its own `net_ids` and another `protocol`. Birds caught in them belong to that session, so the standard session keeps only its own nets and catch.
4. **Nets closed early** (wind, sun) split the session as in rule 1 above. A MAPS export adds up the net-hours of the pieces.

## Source data without sessions

Exchange formats such as EURING record single encounters. When converting them, make one session per site and day, leave the end time and all effort fields empty, and say in the package description that the sessions were inferred. Do not use inferred sessions to calculate effort.

See [Projects, scheme identifiers and permits]({{ '/extensions/#projects-scheme-identifiers-and-permits' | relative_url }}) for project and permit links.
