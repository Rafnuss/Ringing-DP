---
layout: schema
title: measurements.csv
permalink: /tables/measurements/
schema: measurements-table-schema
---

Wing, mass and the other common measurements stay in their standard fields of [captures]({{ '/tables/captures/' | relative_url }}). For anything else, choose by dataset:

| The measurement is | Where to record it |
|---|---|
| Recorded regularly, one value per capture | An [extra column]({{ '/extensions/#extra-columns' | relative_url }}) in `captures` |
| Rarely recorded, repeated, or with its own method or unit | One row per value in `measurements` |

Record each measurement in one of the two, never both.
