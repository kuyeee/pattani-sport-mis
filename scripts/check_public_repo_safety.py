#!/usr/bin/env python3
"""Fail when a public-repository worktree contains obvious secrets, PII, or dumps.

This is a conservative baseline check, not proof that content is safe. It reports
only categories and file locations so that a finding does not echo a sensitive
value into logs.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
EXCLUDED_DIRS = {".git", "__pycache__", ".pytest_cache", ".venv", "venv"}
SELF = Path(__file__).resolve()

FORBIDDEN_NAMES = {".env", "id_rsa", "id_ed25519"}
FORBIDDEN_SUFFIXES = {
    ".bak",
    ".backup",
    ".bkp",
    ".db",
    ".dmp",
    ".dump",
    ".key",
    ".p12",
    ".pem",
    ".pfx",
    ".sql",
    ".sqlite",
    ".sqlite3",
}

CONTENT_PATTERNS = {
    "private key material": re.compile(r"-----BEGIN (?:[A-Z0-9 ]+ )?PRIVATE KEY-----"),
    "GitHub token": re.compile(r"\bgh[pousr]_[A-Za-z0-9]{30,}\b"),
    "cloud access key": re.compile(r"\bAKIA[0-9A-Z]{16}\b"),
    "Google API key": re.compile(r"\bAIza[0-9A-Za-z_-]{30,}\b"),
    "Slack token": re.compile(r"\bxox[baprs]-[0-9A-Za-z-]{20,}\b"),
    "assigned credential": re.compile(
        r"(?i)\b(?:api[_-]?key|client[_-]?secret|password|access[_-]?token)\b"
        r"\s*[:=]\s*['\"][^'\"\r\n]{8,}['\"]"
    ),
    "email address": re.compile(r"(?i)\b[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}\b"),
    "Thai phone-like number": re.compile(r"(?<!\d)(?:\+66|0)[1-9]\d{7,8}(?!\d)"),
    "Thai national-ID-like number": re.compile(r"(?<!\d)\d{13}(?!\d)"),
}


def iter_files(root: Path):
    for path in root.rglob("*"):
        if not path.is_file():
            continue
        if any(part in EXCLUDED_DIRS for part in path.relative_to(root).parts):
            continue
        yield path


def inspect(root: Path) -> tuple[int, list[tuple[str, str]]]:
    findings: list[tuple[str, str]] = []
    count = 0

    for path in iter_files(root):
        count += 1
        relative = path.relative_to(root).as_posix()
        lower_name = path.name.lower()

        if lower_name in FORBIDDEN_NAMES or lower_name.startswith(".env."):
            findings.append(("forbidden sensitive filename", relative))
        if path.suffix.lower() in FORBIDDEN_SUFFIXES:
            findings.append(("database/backup/key file extension", relative))

        try:
            content = path.read_text(encoding="utf-8")
        except (UnicodeDecodeError, OSError):
            continue

        for category, pattern in CONTENT_PATTERNS.items():
            # Avoid treating the scanner's own defensive regex source as data.
            if path.resolve() == SELF:
                continue
            if pattern.search(content):
                findings.append((category, relative))

    return count, sorted(set(findings))


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path, default=ROOT)
    args = parser.parse_args()
    root = args.root.resolve()

    count, findings = inspect(root)
    if findings:
        print("FAIL: possible public-repository safety findings (values suppressed):")
        for category, relative in findings:
            print(f"- {category}: {relative}")
        return 1

    print(
        f"PASS: scanned {count} files; no obvious secret, email, phone, "
        "Thai national-ID, database dump, backup, or private-key pattern found."
    )
    print("NOTE: automated scanning cannot determine whether every name is real; manual review is still required.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
