# modelComparisons

A lightweight, personal view of how AI models change across generations, starting with the Claude, GPT and Gemini families.

## What's here

- [`index.html`](index.html): one page that explains what changes across generations and shows each family's lineage. Search a family, tier or model; switch between a whole family and one tier across labs; click a model to see what changed, its predecessor and its source.
- [`data/lineage.json`](data/lineage.json): the data behind the page. Families → tier lines (each with a role such as flagship or small, so lines stay comparable across renames) → releases (date, predecessor, kind, what changed, source, confidence).
- [`scripts/validate_lineage.py`](scripts/validate_lineage.py): checks the JSON for unknown references, predecessors dated after their successors, and "sourced" entries without a source.
- [`docs/model-versions.md`](docs/model-versions.md) and [`data/models.csv`](data/models.csv): earlier notes on version differences and current prices/scores.

## Run it

```
python3 -m http.server
```

Then open http://localhost:8000. (Opening the file directly won't load the JSON.) With GitHub Pages turned on for `main`, the page is served at the repo's Pages URL.

## Updating the data

1. Add or edit a release in `data/lineage.json`. Set `predecessor` to the release it replaces, and `confidence` to `sourced` only when `source` points to a page you checked.
2. Run `python3 scripts/validate_lineage.py` and fix anything it lists.

The live tracker for task runs and costs is a Claude Sheet: https://claude.ai/artifact/WVwi7PxHUSbNoYhSTyuFv7
