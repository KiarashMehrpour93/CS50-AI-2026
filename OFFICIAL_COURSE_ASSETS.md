# Official CS50 AI course assets

This repository contains the 12 project implementations and lightweight sample inputs, but it does not currently contain every file from the official course distribution. In particular, the large IMDb and GTSRB datasets should not be committed to Git because of their size and data licensing.

## Restore missing official support files and data

From the repository root, run:

```bash
python scripts/restore_official_assets.py
```

To restore only one project's missing files:

```bash
python scripts/restore_official_assets.py --project degrees
python scripts/restore_official_assets.py --project crossword
python scripts/restore_official_assets.py --project traffic
```

The script downloads the official CS50 AI distribution ZIP for each project and extracts only files that do not already exist. It does **not** overwrite existing code, README files, or datasets. Review the downloaded contents before use. The course distribution links are maintained by CS50; the course's current project specification takes precedence over any older distribution.

## Known missing assets in the repository snapshot

- **Degrees:** official `small/` and `large/` folders, each with `people.csv`, `movies.csv`, and `stars.csv`; also the lecture helper `util.py`.
- **Tic-Tac-Toe:** graphical `runner.py` and its Pygame dependency.
- **Knights:** compare the included files with the official distribution for the selected course version.
- **Minesweeper:** graphical `runner.py`.
- **Heredity:** additional official family CSV examples.
- **PageRank:** additional official HTML corpus folders.
- **Crossword:** `data/structure*.txt` and `data/words*.txt`; Pillow is needed only when saving an image.
- **Shopping:** the official `shopping.csv` dataset.
- **Nim:** interactive `play.py`.
- **Traffic:** the GTSRB image dataset (class folders `0` through `42`); it is large and should remain local.
- **Parser / Questions:** official starter support files and sample corpora, if present in the selected distribution.

## Important distinction

Passing this repository's unit tests is not the same as passing Harvard's `check50` or receiving a CS50 certificate. Use the exact course page and check50 identifier for the term in which you are enrolled. Do not submit AI-generated or copied solutions unless the current course policy explicitly permits it.
