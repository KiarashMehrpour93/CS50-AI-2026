# Official CS50 AI course assets

The numbered folders at the repository root are the canonical project implementations. The nested `CS50-AI-12-Projects/` directory is an older snapshot retained for comparison.

## Restore missing starter files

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

The script downloads official CS50 distribution ZIPs and extracts only files that do not already exist. It never overwrites existing code or data.

## Large GTSRB dataset

Traffic's starter ZIP and its image dataset are separate downloads. To fetch the full GTSRB dataset into `9-traffic/gtsrb/`, run:

```bash
python scripts/restore_official_assets.py --project traffic --include-traffic-data
```

The GTSRB download is large and should remain local, outside Git commits. The official page also offers a smaller three-class dataset for quick experiments.

## Main supporting files and datasets

- **Degrees:** `small/` and `large/`, each with `people.csv`, `movies.csv`, and `stars.csv`.
- **Tic-Tac-Toe:** graphical `runner.py`.
- **Knights:** logic and puzzle starter files.
- **Minesweeper:** graphical `runner.py`.
- **Heredity:** sample family CSV files.
- **PageRank:** sample HTML corpus.
- **Crossword:** `data/structure*.txt` and `data/words*.txt`.
- **Shopping:** `shopping.csv`.
- **Nim:** interactive `play.py`.
- **Traffic:** separate GTSRB image dataset, class folders `0` through `42`.
- **Parser:** sample sentence corpus.
- **Questions:** text corpus.

After restoring:

```bash
python -m compileall -q .
python -m unittest discover -s tests -v
```

Then run the exact `check50` and `style50` commands listed on the official project pages for your enrolled course term. Local tests do not constitute an official grade.
