# Ringing DP

Ringing DP (Ringing Data Package) is a [Frictionless Data Package](https://datapackage.org/) extension for bird-ringing data. It is scheme-neutral: values are words from shared vocabularies, and each ringing scheme's codes (EURING, AFRING/SAFRING/RSEA, North American BBL, ABBBS, ...) are kept verbatim and translated with published translation tables. It is designed to be published to GBIF as Darwin Core.

**Status: draft proposal, for discussion with ringing schemes. There is no released version.**

## Documentation

- Website: https://raphaelnussbaumer.com/Ringing-DP/ (tables, vocabularies, translation tables, comparison of ringing schemes, GBIF mapping, known issues)

## Repository contents

- `ringing-dp-profile.json`: package profile (required resources, versioning)
- `*-table-schema.json` defines each table. Include sessions, reports or both. Captures need sessions. Sessions and nets need sites. Reports can stand alone when they supply their own locations.
- `vocabularies/*.csv`: the allowed values (`value`, `label`, `definition`); copied into the schemas by `scripts/sync_vocabularies.py`
- `translations/<code_system>/*.csv`: scheme codes → Ringing DP values (`code`, fields…, `match`, `note`)
- `example/`: an example package (three sessions of A Rocha Kenya, Watamu)
- `pages/`, `_layouts/`, `_includes/`, `_data/`: the Jekyll website (`_data/` holds symlinks to the schemas, vocabularies and translations)
- `tests/`: validation of the profile, schemas, vocabularies, translations and example
- `scripts/format_json.py`: formats the schemas (code lists one per line)

## Local development

Validate:

```bash
python3 -m venv .venv && source .venv/bin/activate
python -m pip install -r tests/requirements.txt
python scripts/fetch_code_lists.py
python tests/validate_profile_and_schemas.py
python scripts/validate_package.py example/datapackage.json
```

The package checker uses the local draft for standard tables in uncompressed CSV files. See the [package guide](pages/datapackage.md) for inline schema checks and limitations.

Website (Ruby 3.3.4, see `.ruby-version`). Fetch the scheme code lists as shown above before building the site.

```bash
bundle install
bundle exec jekyll build
python tests/check_site.py _site /Ringing-DP
bundle exec jekyll serve --livereload
```

Each schema field may carry, besides the Table Schema properties: `vocabulary` (name of a file in `vocabularies/`), `vocabulary_subset` (the values of that vocabulary the field allows, e.g. `captures.encounter_type`), `multiple` (comma-separated values) and `dwc` (Darwin Core term or MeasurementOrFact type) and `links_to` (a conditional reference to another table’s primary key. Inside `links_to`, `required` means a populated cell requires the target table, and `multiple` means the cell lists comma-separated IDs). Match levels in translation tables: `exact`, `close`, `broad`, `related`, `none`.

After changing a vocabulary:

```bash
python scripts/sync_vocabularies.py
```
