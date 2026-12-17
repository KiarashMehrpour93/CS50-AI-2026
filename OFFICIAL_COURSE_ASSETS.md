# Official CS50 AI course assets

The numbered folders at the repository root are the canonical project implementations. The nested `CS50-AI-12-Projects/` directory is an older snapshot retained for comparison.

## Restore missing starter files and datasets

Run from the repository root:

```bash
python scripts/restore_official_assets.py
```

Restore one project only:

```bash
python scripts/restore_official_assets.py --project degrees
python scripts/restore_official_assets.py --project crossword
python scripts/restore_official_assets.py --project traffic
```

The script downloads the official CS50 distribution ZIPs and extracts only files that do not already exist. It never overwrites existing code or data. The course's public pages currently point to the 2023 distribution archives while using the 2024 check50 submission slugs; confirm the exact course term before submitting.

## Important assets supplied by the official distributions

- **Degrees:** `small/` and `large/`, each containing `people.csv`, `movies.csv`, and `stars.csv`; the distribution may also include `util.py`.
- **Tic-Tac-Toe:** graphical `runner.py`.
- **Knights:** puzzle/logic starter materials.
- **Minesweeper:** graphical `runner.py`.
- **Heredity:** sample family CSV files.
- **PageRank:** sample HTML corpus.
- **Crossword:** `data/structure*.txt` and `data/words*.txt`.
- **Shopping:** `shopping.csv`.
- **Nim:** interactive `play.py`.
- **Traffic:** GTSRB image dataset, typically class folders `0` through `42`.
- **Parser:** sample sentence corpus and starter files.
- **Questions:** text corpus and starter files.

## Large data and Git

Do not commit the full IMDb or GTSRB datasets to Git. They are large and are not required in a code-only submission. Download them locally using the restoration script, and keep local data paths out of commits. Always review extracted files before running them.

## Verification

After restoring:

```bash
python -m compileall -q .
python -m unittest discover -s tests -v
```

Then run the exact `check50` and `style50` commands listed on the official project pages for your enrolled course term. Passing local tests is not proof of an official grade.
