# Google Dork Generator

A Python utility for constructing Google search queries from supported operators and reusable investigation presets.

## Run

```sh
python google_dork_generator.py list-operators
python google_dork_generator.py list-presets
python google_dork_generator.py apply-preset admin_discovery example.org
```

Use the Python class directly to build queries from operator dictionaries. Unsupported operators and missing values raise `ValueError`.

## Test

```sh
python -m pip install pytest
pytest
```
