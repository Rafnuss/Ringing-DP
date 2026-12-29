# Ringing DP

Ringing DP (Ringing Data Package) is a [Frictionless Data Package](https://datapackage.org/) extension for bird-ringing data. It is scheme-neutral: values are words from shared vocabularies, and each ringing scheme's codes (EURING, AFRING/SAFRING/RSEA, North American BBL, ABBBS, ...) are kept verbatim and translated with published translation tables. It is designed to be published to GBIF as Darwin Core.

**Status: beta (v0.2.0-beta), for testing with example datasets and discussion with ringing schemes. Fields and values may still change.**

## Documentation

- Website: https://raphaelnussbaumer.com/Ringing-DP/ (tables, vocabularies, translation tables, comparison of ringing schemes, GBIF mapping, known issues)

## Repository contents

- `ringing-dp-profile.json`: package profile (required resources, versioning)
- `*-table-schema.json` defines each table. Include sessions, reports or both. Captures need sessions. Sessions and nets need sites. Measurements need captures. Reports can stand alone when they supply their own locations.
- `rules.csv`: the rules across columns and tables, one DuckDB query each
- `vocabularies/*.csv`: the allowed values (`value`, `label`, `definition`); copied into the schemas by `scripts/sync_vocabularies.py`
- `translations/<code_system>/*.csv`: scheme codes → Ringing DP values (`code`, fields…, `match`, `note`)
- `example/`: an example package (three sessions of A Rocha Kenya, Watamu)
- `pages/`, `_layouts/`, `_includes/`, `_data/`: the Jekyll website (`_data/` holds symlinks to the schemas, vocabularies and translations)
- `tests/`: validation of the profile, schemas, vocabularies, translations and example; `tests/cases.csv` lists edits of `tests/full_package/` (synthetic, every field filled) with the rules each must trigger
- `scripts/format_json.py`: formats the schemas (code lists one per line)

## Local development

Validate:

```bash
python3 -m venv .venv && source .venv/bin/activate
python -m pip install -r tests/requirements.txt
python scripts/fetch_code_lists.py
python tests/validate_profile_and_schemas.py
python tests/check_cases.py
python scripts/validate_package.py example/datapackage.json
```

Each query in `rules.csv` returns the `row` numbers that break the rule (the header is row 1). `{table}` stands for each table listed in `tables`. Queries see every standard table with all its columns, typed as in the schema; absent tables are empty, absent values and values that break their column's type or pattern are null (the column `unreadable` lists the names of the latter, to tell them from absent values), and dates stay text. The table `columns` lists the columns of each table (`table`, `name`), standard and extra. The table `package` holds the manifest as JSON in `descriptor`. Other rule names in the checker's output are `profile`, `file`, `inline-schema`, `schema` (column rules and keys), `link` (`links_to`) and `extra-column`. Every rule needs a case in `tests/cases.csv`.

The package checker uses the schemas and rules of this checkout for standard tables in uncompressed CSV files. See the [package guide](pages/datapackage.md) for inline schema checks and limitations.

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
