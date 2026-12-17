# Official CS50 AI course assets

The numbered folders at the repository root are the canonical project implementations. The nested `CS50-AI-12-Projects/` directory is an older snapshot retained for comparison.

## Restore missing official starter files

Run from the repository root:

```bash
python scripts/restore_official_assets.py
```

The script downloads official CS50 distribution ZIPs and extracts only files that do not already exist. It never overwrites existing code or data.

## Large GTSRB dataset

Traffic's starter ZIP and its image dataset are separate downloads. To fetch the full GTSRB dataset into `9-traffic/gtsrb/`, run:

```bash
python scripts/restore_official_assets.py --project traffic --include-traffic-data
```

The GTSRB download is large and should remain local, outside Git commits. The official page also offers a smaller three-class dataset for quick experiments.

## Included local sample data

- `0-degrees/data/sample/`: small hand-written actor/movie graph for BFS demonstrations; not the official IMDb data.
- `6-crossword/data/`: tiny 2×2 crossword fixture.
- `7-shopping/data/sample.csv`: synthetic CSV for checking the loading/training path; not the official shopping dataset.
- `9-traffic/generate_sample_data.py`: creates synthetic two-class images for loader tests only.
- `10-parser/corpus/sentences.txt`: example sentences covered by the included grammar.
- `4-heredity/data/`, `5-pagerank/corpus/`, and `11-questions/corpus/`: small example inputs.

The official distributions also provide Degrees' `small/` and `large/`, Tic-Tac-Toe and Minesweeper graphical runners, Crossword structure/word files, Shopping's `shopping.csv`, and Nim's `play.py`. The repository has simple console runners for the games where noted in their README files.

After restoring, run `python -m compileall -q .` and `python -m unittest discover -s tests -v`. Then run the exact `check50` and `style50` commands for your enrolled term. Local tests do not constitute an official grade.
