---
layout: profile
title: datapackage.json
permalink: /datapackage/
---

Every Ringing Data Package has a `datapackage.json` manifest that lists its resources and declares the Ringing DP version it follows through `$schema`. Descriptive metadata (`title`, `contributors`, `licenses`, `temporal`, `spatial`, `taxonomic`) follow the general [Data Package](https://datapackage.org/standard/data-package/) standard; give the version of the AFRING species list used for `afring_species_number` in `description` or `sources` (see [issues](../issues/#species-numbers)). An [example](https://github.com/Rafnuss/Ringing-DP/blob/main/example/datapackage.json) is in the repository.
