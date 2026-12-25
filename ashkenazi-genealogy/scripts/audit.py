#!/usr/bin/env python3
"""Audit a research folder against the seven rules.

Checks, over a folder laid out as described in SKILL.md:

  1. every dated fact in a person file carries an evidence mark;
  2. every file path cited in a person file exists on disk;
  3. every record index line has an archival reference and a stated result,
     so that negatives say what was read;
  4. every open request in the tracker has a follow-up date, and flags the
     ones now due;
  5. every image under documents/ is cited somewhere, so nothing is orphaned.

It reads only; it changes nothing. Exit status is 1 if anything was flagged.

Usage:
    python3 scripts/audit.py /path/to/family-research [--quiet]
"""

from __future__ import annotations

import argparse
import datetime as dt
import os
import re
import sys

EVIDENCE_MARKS = ("✔", "(index)", "(tree)", "(family)", "(pub)")
IMAGE_SUFFIXES = (".jpg", ".jpeg", ".png", ".tif", ".tiff", ".pdf")
DATE_ROW = re.compile(r"^\|\s*(\d{4}(?:-\d{2}){0,2})\s*\|")
PATH_IN_TEXT = re.compile(r"[`(\[]([^`()\[\]\s]+\.(?:jpg|jpeg|png|tif|tiff|pdf|md))")
ISO_DATE = re.compile(r"\b(\d{4}-\d{2}-\d{2})\b")


class Findings:
    def __init__(self) -> None:
        self.items: list[tuple[str, str, str]] = []

    def add(self, rule: str, where: str, what: str) -> None:
        self.items.append((rule, where, what))

    def report(self, root: str, quiet: bool) -> int:
        by_rule: dict[str, list[tuple[str, str]]] = {}
        for rule, where, what in self.items:
            by_rule.setdefault(rule, []).append((where, what))
        if not self.items:
            print("No findings. The folder satisfies every check.")
            return 0
        for rule in sorted(by_rule):
            rows = by_rule[rule]
            print(f"\n## {rule}  ({len(rows)})")
            shown = rows if not quiet else rows[:5]
            for where, what in shown:
                print(f"  {os.path.relpath(where, root)}: {what}")
            if quiet and len(rows) > len(shown):
                print(f"  ... and {len(rows) - len(shown)} more")
        print(f"\n{len(self.items)} finding(s).")
        return 1


def read(path: str) -> str:
    with open(path, encoding="utf-8", errors="replace") as handle:
        return handle.read()


def markdown_files(directory: str) -> list[str]:
    found: list[str] = []
    for base, dirs, names in os.walk(directory):
        dirs[:] = [d for d in dirs if not d.startswith(".")]
        found.extend(os.path.join(base, n) for n in names if n.endswith(".md"))
    return sorted(found)


def check_person_files(root: str, findings: Findings) -> set[str]:
    """Rules 1 and 2. Returns the set of file paths cited anywhere."""
    cited: set[str] = set()
    people = os.path.join(root, "people")
    for path in markdown_files(people) if os.path.isdir(people) else []:
        text = read(path)
        for lineno, line in enumerate(text.splitlines(), 1):
            match = DATE_ROW.match(line)
            if match and not any(mark in line for mark in EVIDENCE_MARKS):
                findings.add(
                    "Rule 6 - a dated fact without an evidence mark",
                    path,
                    f"line {lineno}: {match.group(1)}",
                )
            if re.match(r"^#+\s*(Update|Mise à jour|Ajout)\b", line.strip(), re.I):
                findings.add(
                    "Rule 5 - a dated update block appended to a person file",
                    path,
                    f"line {lineno}: {line.strip()[:60]}",
                )
        for ref in PATH_IN_TEXT.findall(text):
            candidate = ref if os.path.isabs(ref) else os.path.join(root, ref)
            cited.add(os.path.normpath(candidate))
            if not os.path.exists(candidate):
                findings.add(
                    "Rule 1 - a cited document is not on disk",
                    path,
                    ref,
                )
    return cited


def check_record_index(root: str, findings: Findings) -> set[str]:
    cited: set[str] = set()
    path = os.path.join(root, "documents", "record-index.md")
    if not os.path.isfile(path):
        findings.add(
            "Rule 2 - no index of records read",
            root,
            "documents/record-index.md is missing",
        )
        return cited
    for lineno, line in enumerate(read(path).splitlines(), 1):
        if not line.startswith("|") or set(line) <= set("|- :"):
            continue
        cells = [c.strip() for c in line.strip("|").split("|")]
        if len(cells) < 4 or cells[0].lower().startswith(("date", "read")):
            continue
        if not re.search(r"\d", " ".join(cells[1:4])):
            findings.add(
                "Rule 2 - a record index line without an archival reference",
                path,
                f"line {lineno}",
            )
        if not any(mark in line for mark in ("✔", "✘", "~")):
            findings.add(
                "Rule 2 - a record index line that does not state its result",
                path,
                f"line {lineno}: a negative must say what was read",
            )
        for ref in PATH_IN_TEXT.findall(line):
            cited.add(os.path.normpath(os.path.join(root, ref)))
    return cited


def check_requests(root: str, findings: Findings, today: dt.date) -> None:
    path = os.path.join(root, "requests", "request-tracker.md")
    if not os.path.isfile(path):
        findings.add(
            "Rule 7 - no request tracker",
            root,
            "requests/request-tracker.md is missing",
        )
        return
    for lineno, line in enumerate(read(path).splitlines(), 1):
        if not line.startswith("|") or set(line) <= set("|- :"):
            continue
        cells = [c.strip() for c in line.strip("|").split("|")]
        if len(cells) < 5 or cells[0].lower().startswith("sent"):
            continue
        answered = cells[-1].lower()
        if answered in ("", "-", "awaited", "pending", "no answer"):
            dates = ISO_DATE.findall(line)
            if len(dates) < 2:
                findings.add(
                    "Rule 7 - an open request with no follow-up date",
                    path,
                    f"line {lineno}: {cells[1][:40]}",
                )
            else:
                due = dt.date.fromisoformat(sorted(dates)[-1])
                if due <= today:
                    findings.add(
                        "Rule 7 - a follow-up now due",
                        path,
                        f"line {lineno}: {cells[1][:40]}, due {due.isoformat()}",
                    )


def check_orphans(root: str, cited: set[str], findings: Findings) -> None:
    documents = os.path.join(root, "documents")
    if not os.path.isdir(documents):
        return
    for base, dirs, names in os.walk(documents):
        dirs[:] = [d for d in dirs if not d.startswith(".")]
        for name in names:
            if not name.lower().endswith(IMAGE_SUFFIXES):
                continue
            full = os.path.normpath(os.path.join(base, name))
            if full not in cited:
                findings.add(
                    "Rule 2 - an image on disk cited by no file",
                    full,
                    "not referenced from a person file or the record index",
                )


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", help="path to the research folder")
    parser.add_argument(
        "--quiet",
        action="store_true",
        help="show at most five examples per finding type",
    )
    parser.add_argument(
        "--today",
        default=dt.date.today().isoformat(),
        help="date used for follow-up checks (YYYY-MM-DD)",
    )
    args = parser.parse_args()

    root = os.path.abspath(args.root)
    if not os.path.isdir(root):
        print(f"not a directory: {root}", file=sys.stderr)
        return 2

    findings = Findings()
    cited = check_person_files(root, findings)
    cited |= check_record_index(root, findings)
    check_requests(root, findings, dt.date.fromisoformat(args.today))
    check_orphans(root, cited, findings)
    print(f"Audited {root}")
    return findings.report(root, args.quiet)


if __name__ == "__main__":
    raise SystemExit(main())
