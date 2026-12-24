# Google Dork Generator

Builds search queries from Google operators and preset templates. It returns the query string. It does not run the search.

The Python module is `google_dork_generator.py`. The CLI can list operators and presets, apply a preset to a domain, list saved dorks by category, and export generated queries.

## Requirements

Python 3.10 or later.

## Commands

```sh
python google_dork_generator.py list-presets
python google_dork_generator.py list-operators
python google_dork_generator.py apply-preset infrastructure_recon example.com
python google_dork_generator.py list-dorks infrastructure
python google_dork_generator.py export json
```

The available preset names and categories are printed by the list commands. Review each query before using it.
