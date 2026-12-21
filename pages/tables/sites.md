---
layout: schema
title: sites.csv
permalink: /tables/sites/
schema: sites-table-schema
---

Use WGS 84 decimal degrees for both coordinates. A footprint uses longitude first, then latitude. If you supply both a footprint and a point, place the point inside the footprint and leave `coordinate_uncertainty` empty. For a one-off encounter away from a site, record the location in [reports]({{ '/tables/reports/' | relative_url }}).
