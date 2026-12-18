# Project status — CS50 AI

Last repository review: 2026-12-18.

## Canonical layout

The 12 numbered root folders are canonical. `CS50-AI-12-Projects/` is an older nested snapshot with all 12 project directories and its own README/tests. It is retained unchanged for historical comparison; no deletion or migration was performed in this repair because a full file-by-file content comparison has not been completed. New changes belong in the numbered root folders.

## Repair status

| Project | Current repository state | Local test coverage | Official check50/style50 |
|---|---|---|---|
| Degrees | BFS implementation and local sample data | Regression tests exist | Not run in this repair |
| Tic-Tac-Toe | Minimax implementation and local runner | Regression tests exist | Not run in this repair |
| Knights | Logic engine and puzzle knowledge base | Regression tests exist | Not run in this repair |
| Minesweeper | Game model, AI and local runner | Regression tests exist | Not run in this repair |
| Heredity | Probability inference implementation | Regression tests exist | Not run in this repair |
| PageRank | Sampling and iterative PageRank | Regression tests exist | Not run in this repair |
| Crossword | CSP solver and local puzzle fixture | Regression tests exist | Not run in this repair |
| Shopping | KNN implementation and synthetic fixture | Regression tests exist | Not run in this repair |
| Nim | Q-learning agent and play script | Regression tests exist | Not run in this repair |
| Traffic | Train/validation/test separation added; leakage regression tests added | New focused tests added; CI run observed | Not run in this repair |
| Parser | NLTK CFG parser | Regression tests exist | Not run in this repair |
| Questions | TF-IDF retrieval | Regression tests exist | Not run in this repair |

## Traffic data split

Traffic now creates reproducible, class-wise disjoint training, validation and test partitions (seed 42). Classes with at least three examples are represented in all three splits. Classes with fewer than three examples are retained in training only; this limitation is warned about. Training uses only validation data for `validation_data`; the independent test partition is passed to `evaluate` after fitting.

Test loss and accuracy are printed only after an actual call to model evaluation. No model performance result is asserted by this repository change.

## Assets

The asset restoration script is hardened for atomic downloads, ZIP/CRC validation, traversal and symlink rejection, and no-overwrite extraction. Asset downloads were not run during this repair; no official dataset or missing runner is claimed restored. See `OFFICIAL_COURSE_ASSETS.md`.

## Verification boundaries

- GitHub Actions run 31 for the Traffic implementation/tests completed successfully (see workflow history). Run 32, triggered by the subsequent asset-script change, was queued when first inspected; check its latest status before treating the full branch as green.
- This repair environment did not execute `compileall`, unittest discovery, check50, style50, or TensorFlow training locally.
- check50/style50 results remain unverified. Local tests are not official grading.
- Exact enrolled-term compatibility and every assignment API/edge case still require a full per-project comparison with the course specifications.
