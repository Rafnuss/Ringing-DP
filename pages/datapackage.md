---
layout: profile
title: Build and check a package
permalink: /datapackage/
---

Every Ringing Data Package has a `datapackage.json` manifest that lists its resources and declares the Ringing DP version it follows through `$schema`. Descriptive metadata (`title`, `contributors`, `licenses`, `temporal`, `spatial`, `taxonomic`) follow the general [Data Package](https://datapackage.org/standard/data-package/) standard.

## Choose the tables

| If you have | Include |
|---|---|
| Birds handled during sampling | [Captures]({{ '/tables/captures/' | relative_url }}), [sessions]({{ '/tables/sessions/' | relative_url }}) and [sites]({{ '/tables/sites/' | relative_url }}) |
| Effort with zero captures | Sessions and sites. Keep each visit, even if no birds were caught. |
| Only [reports]({{ '/tables/reports/' | relative_url }}) with their own locations | Reports alone |
| Reports that use `site_id` | Reports and sites |
| Both captures and reports | Combine the relevant tables once each. Use the same `bird_id` for the same individual. |

Add [nets]({{ '/tables/nets/' | relative_url }}) and their sites when listing `sessions.net_ids`. Include [taxa]({{ '/tables/taxa/' | relative_url }}) or [ringers]({{ '/tables/ringers/' | relative_url }}) for lookup details, and [measurements]({{ '/tables/measurements/' | relative_url }}) for values without a standard field. When a directory is included, every reference to it must resolve.

## Write the manifest

Start from the [example manifest]({{ '/example/datapackage.json' | relative_url }}). Keep one resource for each included file. Match its `name`, `path` and table `schema`. Use the same version throughout. The package and each resource have different [`$schema` values](#manifest).

For example, this complete manifest describes a package with one file, `reports.csv`.

```json
{
  "$schema": "https://raw.githubusercontent.com/Rafnuss/Ringing-DP/v0.2.0-beta/ringing-dp-profile.json",
  "resources": [
    {
      "$schema": "https://datapackage.org/profiles/2.0/dataresource.json",
      "name": "reports",
      "path": "reports.csv",
      "type": "table",
      "schema": "https://raw.githubusercontent.com/Rafnuss/Ringing-DP/v0.2.0-beta/reports-table-schema.json"
    }
  ]
}
```

```csv
report_id,bird_id,ring_scheme,ring_number,ring_action,encounter_type,datetime,locality,latitude,longitude,coordinate_uncertainty
R1,eastern_african_ringing:K58415,eastern_african_ringing,K58415,unknown,resighting,2019-05,Gede,-3.31,40.02,5000
```

Use exact column names. Include all starred columns and leave missing optional values empty. Use vocabulary values exactly as written. Read identifiers as text to preserve leading zeros. See [extensions]({{ '/extensions/' | relative_url }}) for project-specific fields.

## Rules across columns

- Locate each [site]({{ '/tables/sites/' | relative_url }}) with a polygon, or with a WGS 84 coordinate pair and an uncertainty radius in metres that contain all its nets.
- Locate each [report]({{ '/tables/reports/' | relative_url }}) with a coordinate pair and uncertainty, or through a linked site. Use an uncertainty radius that covers the plausible area.
- Leave records without a defensible location in the source data.
- Times of day require a UTC offset or `Z` for UTC. Date-only records remain valid when the time is unknown.
- Follow the [net effort rules]({{ '/tables/sessions/#recording-net-effort' | relative_url }}).

The checks below complement the column rules of the table schemas. An **error** makes the package invalid. A **warning** marks valid but suspicious records to review. A **note** suggests useful metadata.

| Rule | Level | Tables | Check |
|---|---|---|---|
{% for rule in site.data.rules %}| `{{ rule.id }}` | {{ rule.level }} | {{ rule.tables | replace: ",", ", " }} | {{ rule.message }} |
{% endfor %}
The rules are SQL queries for DuckDB in [`rules.csv`]({{ site.github.repository_url }}/blob/main/rules.csv), so any software can run the same ones. Each query returns the rows that break the rule. The column `fields` lists the columns to show with them; a query can return its own `fields` for a row, and a `detail` to compare the values with.

## Check the package

From a checkout of [Ringing DP]({{ site.github.repository_url }}) at the version your package declares (`git checkout v0.2.0-beta`), run the following commands in a Python environment.

```bash
python -m pip install -r tests/requirements.txt
python scripts/validate_package.py example/datapackage.json
```

Replace the example path with your own manifest. The command fails only on errors. It prints one line per check, with the number of problems and three examples: the identifier of the record and the values to look at. Notes are only counted; add `--notes` to list them. Add `--csv problems.csv` to save every problem with its table, row, identifier, columns and values; row 1 is the header. The checker uses this checkout’s standard schemas for local, uncompressed CSV files. It checks the Ringing DP part of the manifest, required columns, values, keys and relationships between fields. It does not fetch remote files or validate custom resources. An inline schema lists column rules inside the manifest. The checker compares its standard fields against the original schema and checks the CSV against the original rules, so an extension cannot silently weaken them. Use a Data Package v2 validator for the base profile and project-specific constraints.

## Ringing schemes

A source package will usually come from one ringing programme. Name that programme in the package description when known. The same Ringing DP table schemas also serve packages that combine several sources. Programme metadata provides context, while these fields describe the individual records.

| Field | What it identifies |
|---|---|
| `ring_scheme` in captures and reports | Required issuer of the ring in `ring_number`. The pair identifies the ring. |
| `previous_ring_scheme` in captures and reports | The issuer of the ring in `previous_ring_number` when a ring was replaced or removed. |
| `code_system` in captures and reports | The coding rules used for that encounter's `verbatim_*` values. |
| `ringers.ringer_scheme` | The scheme that assigned the accompanying `scheme_ringer_id`. |

Use only values in the [ringing scheme vocabulary]({{ '/vocabularies/#ringing_scheme' | relative_url }}) for scheme identifiers. The list is part of the Ringing DP version. Map external codes using the [EURING issuer crosswalk]({{ '/crosswalk/#ring-issuer-codes' | relative_url }}). `code_system` has its own vocabulary for encoding standards such as EURING 2020 or AFRING, which can serve several schemes. Use `other` for a scheme that is not in the list, and name it in `capture_remarks` or `report_remarks`.

For example, a bird ringed in Kenya can be encountered in Europe wearing the same ring. Both rows retain `eastern_african_ringing` and the original ring number. If the bird is re-ringed by the BTO, record `british_irish_ringing` as the new issuer and `eastern_african_ringing` as the previous issuer. Keep the same `bird_id` when the link has been confirmed.

When merging packages, preserve source provenance and reconcile package-local keys such as `ringer_id`, `site_id` and `session_id` before combining tables. Update their references together. Keep one resource per standard table, with rows from the contributing packages.
