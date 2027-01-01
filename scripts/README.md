# ⚙ `scripts/` — Automatic README & Chart Generator

> **Navigation:** [← Repository Root](../README.md)

Contains the zero-dependency Python script run automatically by [`.github/workflows/update-readme.yml`](../.github/workflows/update-readme.yml) whenever a `.cpp` file is added, modified, or removed inside `CODES/`.

| File | Purpose |
| :--- | :--- |
| `update_readme.py` | Pure Python stdlib script that parses `CODES/{Easy,Medium,Hard}/*.cpp` headers (with filename fallback) and regenerates all README tables, counts, badges, `lc_hero.svg`, `lc_difficulty_split.svg`, and `lc_topics_chart.svg`. |

## Run Locally
```bash
python3 scripts/update_readme.py
```
