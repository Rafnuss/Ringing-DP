---
layout: schema
title: taxa.csv
permalink: /tables/taxa/
schema: taxa-table-schema
---

Use `avibase_id` for the taxonomic concept. The scientific name can change while the concept stays the same, so record the checklist and version that supplied the name. For an unidentified bird, leave the ID blank unless a broader concept can be assigned confidently.

To generate a lookup table, download a specific release of the **integrated eBird/Clements checklist** as CSV and join the distinct IDs from your captures and reports to its taxon concept IDs. [Cornell checklist downloads](https://www.birds.cornell.edu/clementschecklist/download/)

```bash
python scripts/build_taxa.py --checklist /path/to/clements-v2025.csv \
  --checklist-version "eBird/Clements v2025" example/captures.csv > taxa.generated.csv
```

Pass your reports CSV as another input if you have one. The script flags IDs missing from the chosen release or matching conflicting entries. Review those using the original checklist or Avibase before assigning names. If you already have local names or codes, join them back by `avibase_id` before replacing your `taxa.csv`. List the resulting resource in the manifest if you include it in the package.
