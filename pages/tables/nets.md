---
layout: schema
title: nets.csv
permalink: /tables/nets/
schema: nets-table-schema
---

| Known location | What to record |
|---|---|
| Both poles | Give both coordinate pairs. Derive length from the poles and omit `length`. |
| One point | Give `start_latitude` and `start_longitude`. Describe the point in `net_remarks` and supply `length` if known. |
| Site only | Give `site_id` and any known dimensions. |

Keep latitude and longitude together. Never duplicate a point to fill the second pole. If a recorded length disagrees with two pole positions, use the poles.

How a net row relates to the effort recorded in `sessions` (`net_ids`, `net_count`, `net_length`) is explained in [Recording net effort]({{ '/tables/sessions/#recording-net-effort' | relative_url }}).
