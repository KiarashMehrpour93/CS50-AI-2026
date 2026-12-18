# Testing and official verification

## Local checks

From the repository root, with the dependencies required by the project READMEs installed:

```bash
python -m compileall -q .
python -m unittest discover -s tests -v
```

The suite uses small fixtures and does not require IMDb's full Degrees data, GTSRB, or the official Shopping CSV. TensorFlow training on GTSRB is an optional integration exercise, not a normal CI job.

## Official CS50 checks (2024 slug family)

The current CS50 AI project specifications use the `ai50/projects/2024/x/<slug>` check50 identifiers. Run each command from the matching canonical project directory, after installing the official `check50` and `style50` tools and authenticating if requested:

| Project | check50 identifier | style50 target |
|---|---|---|
| Degrees | `ai50/projects/2024/x/degrees` | `degrees.py` |
| Tic-Tac-Toe | `ai50/projects/2024/x/tictactoe` | `tictactoe.py` |
| Knights | `ai50/projects/2024/x/knights` | `puzzle.py` |
| Minesweeper | `ai50/projects/2024/x/minesweeper` | `minesweeper.py` |
| Heredity | `ai50/projects/2024/x/heredity` | `heredity.py` |
| PageRank | `ai50/projects/2024/x/pagerank` | `pagerank.py` |
| Crossword | `ai50/projects/2024/x/crossword` | `generate.py` |
| Shopping | `ai50/projects/2024/x/shopping` | `shopping.py` |
| Nim | `ai50/projects/2024/x/nim` | `nim.py` |
| Traffic | `ai50/projects/2024/x/traffic` | `traffic.py` |
| Parser | `ai50/projects/2024/x/parser` | `parser.py` |
| Questions | `ai50/projects/2024/x/questions` | `questions.py` |

Example (Degrees):

```bash
cd 0-degrees
check50 ai50/projects/2024/x/degrees
style50 degrees.py
```

Repeat with the corresponding table entry. These are the course's documented 2024 slug family, not a claim that this repository has passed those checks. Verify that your enrolled term uses this specification before submitting. Some project specifications explicitly restrict imports and files; the official specification takes precedence over this repository's optional helpers.

## CI

GitHub Actions runs compilation and local unittest discovery on Python 3.12. It does not run check50/style50, access private course records, download large datasets, or establish an official grade.

## Recording results

Record the exact command, date, tool output, course term, and exit status. Use `NOT RUN` when no execution occurred; never convert local test success into an official check50 result.
