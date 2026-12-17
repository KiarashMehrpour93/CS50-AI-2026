"""Restore missing official CS50 AI support files and datasets without overwriting work.

The official course distribution archives are downloaded from cdn.cs50.net.
Existing files are never replaced. Large datasets are intentionally not committed
to Git; run this script locally when you need the original course assets.
"""
from __future__ import annotations

import argparse
import io
import sys
import urllib.error
import urllib.request
import zipfile
from pathlib import Path, PurePosixPath

ROOT = Path(__file__).resolve().parents[1]

PROJECTS = {
    "degrees": ("0-degrees", "https://cdn.cs50.net/ai/2023/x/projects/0/degrees.zip"),
    "tictactoe": ("1-tictactoe", "https://cdn.cs50.net/ai/2023/x/projects/0/tictactoe.zip"),
    "knights": ("2-knights", "https://cdn.cs50.net/ai/2023/x/projects/1/knights.zip"),
    "minesweeper": ("3-minesweeper", "https://cdn.cs50.net/ai/2023/x/projects/1/minesweeper.zip"),
    "heredity": ("4-heredity", "https://cdn.cs50.net/ai/2023/x/projects/2/heredity.zip"),
    "pagerank": ("5-pagerank", "https://cdn.cs50.net/ai/2023/x/projects/2/pagerank.zip"),
    "crossword": ("6-crossword", "https://cdn.cs50.net/ai/2023/x/projects/3/crossword.zip"),
    "shopping": ("7-shopping", "https://cdn.cs50.net/ai/2023/x/projects/4/shopping.zip"),
    "nim": ("8-nim", "https://cdn.cs50.net/ai/2023/x/projects/4/nim.zip"),
    "traffic": ("9-traffic", "https://cdn.cs50.net/ai/2023/x/projects/5/traffic.zip"),
    "parser": ("10-parser", "https://cdn.cs50.net/ai/2023/x/projects/6/parser.zip"),
    "questions": ("11-questions", "https://cdn.cs50.net/ai/2023/x/projects/6/questions.zip"),
}


def safe_member_path(name: str) -> PurePosixPath | None:
    path = PurePosixPath(name)
    if path.is_absolute() or ".." in path.parts:
        return None
    return path


def restore(name: str) -> tuple[int, int]:
    folder, url = PROJECTS[name]
    destination = ROOT / folder
    destination.mkdir(parents=True, exist_ok=True)
    request = urllib.request.Request(url, headers={"User-Agent": "CS50-AI-course-assets/1.0"})

    print(f"Downloading {name}: {url}")
    with urllib.request.urlopen(request, timeout=60) as response:
        archive_bytes = response.read()

    added = skipped = 0
    with zipfile.ZipFile(io.BytesIO(archive_bytes)) as archive:
        for member in archive.infolist():
            if member.is_dir():
                continue
            relative = safe_member_path(member.filename)
            if relative is None:
                print(f"Skipping unsafe archive path: {member.filename}", file=sys.stderr)
                skipped += 1
                continue

            parts = relative.parts
            # Official archives commonly wrap files in a folder named after the project.
            if parts and parts[0].lower() in {name, folder.lower()}:
                relative = PurePosixPath(*parts[1:])
            if not relative.parts:
                continue

            target = destination.joinpath(*relative.parts)
            if target.exists():
                skipped += 1
                continue

            target.parent.mkdir(parents=True, exist_ok=True)
            with archive.open(member) as source, target.open("wb") as output:
                output.write(source.read())
            added += 1

    print(f"{name}: added {added} missing files; preserved {skipped} existing files.")
    return added, skipped


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Restore missing support files and datasets from official CS50 AI distributions."
    )
    parser.add_argument(
        "--project",
        choices=["all", *PROJECTS.keys()],
        default="all",
        help="Project to restore (default: all).",
    )
    args = parser.parse_args()
    selected = PROJECTS.keys() if args.project == "all" else [args.project]

    total_added = total_skipped = 0
    for name in selected:
        try:
            added, skipped = restore(name)
            total_added += added
            total_skipped += skipped
        except (urllib.error.URLError, TimeoutError, zipfile.BadZipFile, OSError) as error:
            print(f"ERROR restoring {name}: {error}", file=sys.stderr)
            return 1

    print(f"Finished. Added {total_added} files; preserved {total_skipped} existing files.")
    print("Review the restored assets and run the project's tests before relying on them.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
