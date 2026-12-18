"""Restore missing official CS50 AI starter files and selected datasets.

Existing files are never overwritten. Large data such as GTSRB is downloaded
only when explicitly requested and is intended to remain outside Git.
"""
from __future__ import annotations

import argparse
import shutil
import sys
import tempfile
import urllib.error
import urllib.request
import zipfile
from pathlib import Path, PurePosixPath

ROOT = Path(__file__).resolve().parents[1]
TRAFFIC_DATA_URL = "https://cdn.cs50.net/ai/2023/x/projects/5/gtsrb.zip"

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


def download_archive(url: str, destination: Path) -> None:
    """Download atomically; reject HTTP errors and incomplete ZIP payloads."""
    request = urllib.request.Request(
        url, headers={"User-Agent": "CS50-AI-course-assets/1.0"}
    )
    partial = destination.with_suffix(destination.suffix + ".part")
    try:
        with urllib.request.urlopen(request, timeout=120) as response:
            status = getattr(response, "status", 200)
            if not 200 <= status < 300:
                raise OSError(f"Unexpected HTTP status {status} for {url}")
            with partial.open("wb") as output:
                shutil.copyfileobj(response, output)
        if not zipfile.is_zipfile(partial):
            raise zipfile.BadZipFile(f"Downloaded response is not a ZIP archive: {url}")
        with zipfile.ZipFile(partial) as archive:
            bad_member = archive.testzip()
            if bad_member is not None:
                raise zipfile.BadZipFile(
                    f"CRC verification failed for archive member: {bad_member}"
                )
        partial.replace(destination)
    finally:
        partial.unlink(missing_ok=True)


def extract_missing(archive_path: Path, destination: Path, strip_roots=()) -> tuple[int, int]:
    added = skipped = 0
    destination.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(archive_path) as archive:
        for member in archive.infolist():
            if member.is_dir():
                continue
            relative = safe_member_path(member.filename)
            if relative is None:
                print(f"Skipping unsafe archive path: {member.filename}", file=sys.stderr)
                skipped += 1
                continue

            parts = relative.parts
            if parts and parts[0].lower() in {root.lower() for root in strip_roots}:
                relative = PurePosixPath(*parts[1:])
            if not relative.parts:
                continue

            # ZIP external attributes can encode symlinks; never materialize them.
            unix_mode = member.external_attr >> 16
            if (unix_mode & 0o170000) == 0o120000:
                print(f"Skipping symbolic link in archive: {member.filename}", file=sys.stderr)
                skipped += 1
                continue

            target = destination.joinpath(*relative.parts)
            resolved_root = destination.resolve()
            resolved_target = target.resolve()
            if resolved_target != resolved_root and resolved_root not in resolved_target.parents:
                print(f"Skipping unsafe archive destination: {member.filename}", file=sys.stderr)
                skipped += 1
                continue
            if target.exists():
                skipped += 1
                continue
            target.parent.mkdir(parents=True, exist_ok=True)
            with archive.open(member) as source, target.open("xb") as output:
                shutil.copyfileobj(source, output)
            added += 1
    return added, skipped


def restore_project(name: str) -> tuple[int, int]:
    folder, url = PROJECTS[name]
    destination = ROOT / folder
    print(f"Downloading {name} starter distribution: {url}")
    with tempfile.TemporaryDirectory(prefix="cs50-ai-") as temporary:
        archive_path = Path(temporary) / f"{name}.zip"
        download_archive(url, archive_path)
        added, skipped = extract_missing(
            archive_path, destination, strip_roots=(name, folder)
        )
    print(f"{name}: added {added} files; preserved {skipped} existing files.")
    return added, skipped


def restore_traffic_data() -> tuple[int, int]:
    destination = ROOT / "9-traffic" / "gtsrb"
    print(f"Downloading the separate GTSRB dataset: {TRAFFIC_DATA_URL}")
    with tempfile.TemporaryDirectory(prefix="cs50-gtsrb-") as temporary:
        archive_path = Path(temporary) / "gtsrb.zip"
        download_archive(TRAFFIC_DATA_URL, archive_path)
        added, skipped = extract_missing(
            archive_path, destination, strip_roots=("gtsrb",)
        )
    print(f"GTSRB: added {added} files; preserved {skipped} existing files.")
    return added, skipped


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Restore missing official CS50 AI starter files and datasets."
    )
    parser.add_argument(
        "--project", choices=["all", *PROJECTS.keys()], default="all",
        help="Project to restore (default: all)."
    )
    parser.add_argument(
        "--include-traffic-data", action="store_true",
        help="Also download the large GTSRB image dataset into 9-traffic/gtsrb."
    )
    args = parser.parse_args()
    selected = list(PROJECTS) if args.project == "all" else [args.project]

    total_added = total_skipped = 0
    try:
        for name in selected:
            added, skipped = restore_project(name)
            total_added += added
            total_skipped += skipped
        if args.include_traffic_data:
            added, skipped = restore_traffic_data()
            total_added += added
            total_skipped += skipped
    except (urllib.error.URLError, TimeoutError, zipfile.BadZipFile, OSError) as error:
        print(f"ERROR restoring assets: {error}", file=sys.stderr)
        return 1

    print(f"Finished. Added {total_added} files; preserved {total_skipped} existing files.")
    print("Review downloaded assets. Keep large datasets out of Git.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
