# Official CS50 AI course assets

## Course version and source policy

The restoration manifest currently points to the public CS50 AI 2023 distribution ZIPs under `https://cdn.cs50.net/ai/2023/x/projects/`. The current public project pages identify the course's 2024 check50 slug family, while their Getting Started sections continue to link to those 2023 ZIPs for several assignments. This is not proof that every archived starter file is identical to every enrolled term. Compare the downloaded starter files with the exact specification in your CS50 account before using them.

Manifest paths and ZIP URLs are maintained in `scripts/restore_official_assets.py`. Do not describe synthetic fixtures as official course datasets.

## Restore starter files

Run from the repository root:

```bash
python scripts/restore_official_assets.py --project degrees
python scripts/restore_official_assets.py --project tictactoe
python scripts/restore_official_assets.py --project minesweeper
python scripts/restore_official_assets.py --project crossword
python scripts/restore_official_assets.py --project shopping
python scripts/restore_official_assets.py --project nim
python scripts/restore_official_assets.py --project traffic
```

Use `--project all` to request all 12 starter distributions. The script now downloads to a temporary `.part` file, validates ZIP structure and CRCs, then atomically promotes the archive. Extraction rejects traversal paths and symlinks, and creates files exclusively. Existing files are skipped, never silently replaced.

A download is considered restored only after the script reports success and the owner inspects the extracted files. This repository update did not execute asset downloads; therefore no missing official asset is claimed as restored here. The download date should be recorded locally when the owner runs the script.

## Important assets

| Project | Expected official files/data | Notes |
|---|---|---|
| Degrees | `small/`, `large/`, `degrees.py`, `util.py` | IMDb data is large; do not commit it. |
| Tic-Tac-Toe | `runner.py`, `tictactoe.py` | Official ZIP includes graphical runner/dependencies. |
| Minesweeper | `runner.py`, `minesweeper.py` | Official ZIP includes graphical runner/dependencies. |
| Crossword | `data/structure*.txt`, `data/words*.txt`, starter modules | Preserve the official structure/word pair. |
| Shopping | `shopping.csv` | Repository's `sample.csv` is synthetic, not official. |
| Nim | `nim.py`, `play.py` | Compare the downloaded official `play.py` with local files before merging. |
| Traffic | starter code and GTSRB image data | Dataset download is separate and large. |

The full GTSRB download is requested separately:

```bash
python scripts/restore_official_assets.py --project traffic --include-traffic-data
```

It is placed under `9-traffic/gtsrb/`, which is ignored by Git. No sample images are substituted for GTSRB.

## Local fixtures (not official)

- `0-degrees/data/sample/`: tiny demonstration graph, not IMDb.
- `6-crossword/data/`: tiny local puzzle fixture.
- `7-shopping/data/sample.csv`: synthetic test rows, not the official Shopping dataset.
- `9-traffic/generate_sample_data.py`: synthetic images for loader tests only.
- Other small corpus/CSV examples are local test inputs unless explicitly labelled otherwise.

## Manual fallback

If a download fails, preserve the exact URL and HTTP/network error printed by the script. Open the corresponding Getting Started page linked from https://cs50.harvard.edu/ai/projects/ and download the distribution ZIP manually. Extract it locally, compare its contents with the expected table above, and copy only missing official assets after backing up existing files. For GTSRB, use the dataset source linked from the official Traffic assignment. Do not rename unrelated data to make it appear official.
