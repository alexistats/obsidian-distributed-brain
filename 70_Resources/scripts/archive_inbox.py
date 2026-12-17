#!/usr/bin/env python3
"""
archive_inbox.py — Safe inbox archiver for the Obsidian distributed brain.

Usage:
    python3 70_Resources/scripts/archive_inbox.py 00_Inbox/*.md [--date YYYY-MM-DD] [--source fs|git]
                                                   [--archive-dir 90_Archive]

For each inbox file:
    1. Reads its content (see --source below).
    2. Skips it, untouched, if it is empty or whitespace-only. Standing capture
       files (e.g. a permanent `Work.md` you append to all day) are often empty
       at run time; archiving them every night only fills 90_Archive/ with
       0-byte files.
    3. Writes the content to 90_Archive/YYYY-MM-DD-inbox-<slug>.md
       (adds -1, -2, ... if that name is taken).
    4. Verifies the byte count of the archive, then clears the original:
       deletes it, or truncates it to 0 bytes where deletion is not allowed.

It never writes stubs, placeholders or "processed" markers into the source file.
The daily agent runs it once, after all inbox content has been routed.

--source fs (default)
    Read the file from disk. Correct on a normal machine.

--source git
    For agents running in a sandbox that sees the vault through a mount with a
    stale size cache (seen with virtiofs: Claude desktop / Cowork on Windows).
    There, a file that changed size after the sandbox first saw it reads back
    truncated (if it grew) or padded with NUL bytes (if it shrank). This mode
    reads the committed blob from `git show HEAD:<path>`, which bypasses that
    cache, and uses the disk copy only when the file is not committed yet or
    the disk copy (NULs stripped) is strictly longer.
    Do NOT use this mode on a normal machine: if a note was edited after its
    last commit and got shorter, it would archive the older committed version.

History: an earlier version read through the filesystem inside such a sandbox.
After one truncation the sandbox cached the inbox file at 0 bytes, every later
run archived 0 bytes, and the size check compared against the same stale
value, so it passed. Ten days of captures were archived empty before it was
caught and restored from git history.
"""

from __future__ import annotations

import argparse
import subprocess
import sys
import re
from datetime import date
from pathlib import Path


def slugify(name: str) -> str:
    """Convert a filename stem to a short lowercase slug."""
    name = re.sub(r"[^a-zA-Z0-9\s-]", "", name)
    name = re.sub(r"\s+", "-", name.strip()).lower()
    return name[:40] or "note"


def vault_root_for(source: Path) -> Path:
    """The git work tree containing source; falls back to the inbox's parent."""
    result = subprocess.run(
        ["git", "-C", str(source.parent), "rev-parse", "--show-toplevel"],
        capture_output=True,
        text=True,
    )
    if result.returncode == 0 and result.stdout.strip():
        return Path(result.stdout.strip()).resolve()
    return source.parent.parent


def read_from_git(vault_root: Path, relpath: str) -> bytes | None:
    """Committed content of relpath at HEAD, or None if it is not in HEAD."""
    result = subprocess.run(
        ["git", "-C", str(vault_root), "show", f"HEAD:{relpath}"],
        capture_output=True,
    )
    if result.returncode != 0:
        return None
    return result.stdout


def read_from_fs(source: Path) -> bytes:
    """Disk read, with trailing NUL padding stripped (a stale-mount artifact)."""
    return source.read_bytes().rstrip(b"\x00")


def read_content(source: Path, vault_root: Path, mode: str) -> bytes:
    fs_content = read_from_fs(source)
    if mode == "fs":
        return fs_content

    relpath = source.relative_to(vault_root).as_posix()
    git_content = read_from_git(vault_root, relpath)
    if git_content is None:
        print(
            f"WARNING: {relpath} is not committed yet; using the disk copy "
            f"({len(fs_content)} bytes), which a stale mount may have truncated.",
            file=sys.stderr,
        )
        return fs_content
    if len(fs_content) > len(git_content):
        print(
            f"NOTE: disk copy of {relpath} is longer than HEAD "
            f"({len(fs_content)} > {len(git_content)} bytes); using the disk copy.",
            file=sys.stderr,
        )
        return fs_content
    return git_content


def archive_file(source: Path, run_date: str, mode: str,
                 archive_name: str = "90_Archive") -> Path | None:
    """Archive one inbox file. Returns the archive path, or None if skipped."""
    vault_root = vault_root_for(source)
    content = read_content(source, vault_root, mode)

    if not content.strip():
        return None

    archive_dir = vault_root / archive_name
    archive_dir.mkdir(parents=True, exist_ok=True)

    slug = slugify(source.stem)
    dest = archive_dir / f"{run_date}-inbox-{slug}.md"
    counter = 1
    while dest.exists():
        dest = archive_dir / f"{run_date}-inbox-{slug}-{counter}.md"
        counter += 1

    written = dest.write_bytes(content)
    if written != len(content) or dest.stat().st_size != len(content):
        dest.unlink(missing_ok=True)
        raise RuntimeError(
            f"archive write to {dest} incomplete ({written}/{len(content)} bytes); "
            f"original kept"
        )

    # Clear the source. Some sandbox mounts block unlink; truncate instead.
    try:
        source.unlink()
    except OSError:
        source.write_bytes(b"")

    return dest


def main() -> int:
    parser = argparse.ArgumentParser(description="Safely archive inbox files.")
    parser.add_argument("files", nargs="+", help="Inbox file(s) to archive")
    parser.add_argument(
        "--date",
        default=date.today().isoformat(),
        help="Date prefix for archive filenames (default: today)",
    )
    parser.add_argument(
        "--source",
        choices=["fs", "git"],
        default="fs",
        help="Where to read content from (default: fs). See the module docstring.",
    )
    parser.add_argument(
        "--archive-dir",
        default="90_Archive",
        help="Archive folder, relative to the vault root (default: 90_Archive)",
    )
    args = parser.parse_args()

    failures = 0
    for name in args.files:
        source = Path(name).resolve()
        if not source.is_file():
            # An unmatched shell glob (e.g. an empty inbox) lands here too.
            print(f"Not a file, skipped: {name}", file=sys.stderr)
            continue
        try:
            dest = archive_file(source, args.date, args.source, args.archive_dir)
        except Exception as exc:  # report and keep going with the other files
            print(f"ERROR: {source.name}: {exc}", file=sys.stderr)
            failures += 1
            continue
        if dest is None:
            print(f"Skipped (empty): {source.name}")
        else:
            print(f"Archived: {source.name} -> {args.archive_dir}/{dest.name} "
                  f"({dest.stat().st_size} bytes)")

    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
