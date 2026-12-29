---
layout: schema
title: reports.csv
permalink: /tables/reports/
schema: reports-table-schema
---

## Captures or reports?

A row goes to `captures` when the bird was caught and handled during one of the dataset's [sessions]({{ '/tables/sessions/' | relative_url }}), that is under a recorded ringing effort. Every other encounter of a ringed bird goes to `reports`, wherever it comes from. See the [glossary]({{ '/glossary/' | relative_url }}) for the terms.

| Encounter | Table | `encounter_type` |
|---|---|---|
| bird ringed in a session of the dataset | `captures` | `marking` |
| bird with a ring (own or foreign) caught in a session of the dataset | `captures` | `recapture` |
| bird caught in a session of the dataset but not ringed (escaped, released or died before ringing) | `captures` | `unringed` |
| colour rings or ring number read on a free bird, by a ringer or anyone else | `reports` | `resighting` |
| bird found dead, sick or injured, shot, trapped or caught by someone who was not ringing | `reports` | `found` |
| bird caught by a ringer outside the dataset's sessions (another station, another scheme), as reported | `reports` | `recapture` |
| ringing of a bird marked outside the dataset (e.g. by another scheme), as reported with one of its encounters | `reports` | `marking` |

Rules:

1. **A report holds its own place.** Give a coordinate pair and its uncertainty in metres, or use `site_id` to inherit all three from a site. When georeferencing a place name, use a radius that reflects the precision of the source. A one-off place needs no site row.
2. **A report holds its own date.** `datetime` is required. An uncertain date is a month, a year or an interval, not a code.
3. **The bird links the two tables.** `bird_id` is the same in `captures` and `reports`, so the history of a bird is the rows of both tables with its `bird_id`, sorted by date.
4. **No effort.** Reports never count towards effort and must not be used to compute catch rates.
5. **Names of finders and observers are not published.** `ringer_id` holds a code; a ringer who reports a bird can be a row of `ringers`.
