---
layout: schema
title: sites.csv
permalink: /tables/sites/
schema: sites-table-schema
---

Every site needs a location that contains all its nets and capture places. Use WGS 84.

| Known location | What to record |
|---|---|
| Outline of the site | Give `geometry`. The point and radius can be computed from it, so leave them empty. |
| A point | Give `latitude`, `longitude` and `coordinate_uncertainty`, with a radius that reaches the furthest net and includes the error of the coordinates. |
| Only a vague place | Give the point with a large radius, or the polygon of the area. |

If both are given, `geometry` is used. When `nets` gives positions, the checker verifies that each pole lies inside the site.

For a one-off encounter away from a site, record the location in [reports]({{ '/tables/reports/' | relative_url }}).
