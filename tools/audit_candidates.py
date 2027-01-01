#!/usr/bin/env python3
"""Check naming shortlist CSV structure only; never judge or clear candidate names."""

from __future__ import annotations

import argparse
import csv
import re
import sys
import unicodedata
from pathlib import Path

REQUIRED = ("name", "pronunciation", "territory", "meaning")


def normalized(value: str) -> str:
    canonical = unicodedata.normalize("NFC", value.strip())
    return re.sub(r"\s+", " ", canonical).casefold()


def normalized_header(value: str) -> str:
    return unicodedata.normalize("NFC", value.strip()).casefold()


def audit(path: Path, max_chars: int | None) -> tuple[list[str], int]:
    messages: list[str] = []
    try:
        with path.open("r", encoding="utf-8-sig", newline="") as stream:
            reader = csv.DictReader(stream, strict=True)
            raw_headers = reader.fieldnames or []
            headers: list[str] = []
            seen_headers: set[str] = set()
            for position, raw_header in enumerate(raw_headers, start=1):
                header = normalized_header(raw_header or "")
                if not header:
                    messages.append(f"ERROR: blank column header at position {position}")
                    return messages, 2
                if header in seen_headers:
                    messages.append(
                        f"ERROR: duplicate columns after trimming and case normalization: {header!r}"
                    )
                    return messages, 2
                seen_headers.add(header)
                headers.append(header)

            missing = [column for column in REQUIRED if column not in seen_headers]
            if missing:
                messages.append("ERROR: missing required columns: " + ", ".join(missing))
                return messages, 2

            # Use the normalized header keys for row access while leaving cell values unchanged.
            reader.fieldnames = headers
            seen: dict[str, int] = {}
            for line_number, row in enumerate(reader, start=2):
                if row.get(None):
                    messages.append(f"ERROR line {line_number}: unexpected extra columns")

                name = row.get("name") or ""
                if not name.strip():
                    messages.append(f"ERROR line {line_number}: candidate name is blank")
                    continue

                key = normalized(name)
                if key in seen:
                    messages.append(
                        f"ERROR line {line_number}: duplicate candidate (first seen on line {seen[key]})"
                    )
                else:
                    seen[key] = line_number

                if name != name.strip():
                    messages.append(f"WARN line {line_number}: candidate has leading or trailing whitespace")
                if max_chars is not None and len(name.strip()) > max_chars:
                    messages.append(
                        f"WARN line {line_number}: candidate is {len(name.strip())} characters; limit is {max_chars}"
                    )
                for column in REQUIRED[1:]:
                    if not (row.get(column) or "").strip():
                        messages.append(f"WARN line {line_number}: {column} is blank for {name.strip()!r}")
    except OSError as error:
        messages.append(f"ERROR: could not read {path}: {error}")
        return messages, 2
    except UnicodeError:
        messages.append(f"ERROR: could not decode {path} as UTF-8")
        return messages, 2
    except csv.Error as error:
        messages.append(f"ERROR: invalid CSV: {error}")
        return messages, 2

    return messages, 1 if any(message.startswith("ERROR") for message in messages) else 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_file", type=Path, help="Shortlist with name, pronunciation, territory, meaning columns")
    parser.add_argument("--max-chars", type=int, help="Warn when candidate names exceed this character count")
    args = parser.parse_args()
    if args.max_chars is not None and args.max_chars < 1:
        parser.error("--max-chars must be a positive integer")

    messages, status = audit(args.csv_file, args.max_chars)
    if messages:
        print("\n".join(messages))
    else:
        print("Structure check passed. This does not assess name quality, availability, or clearance.")
    return status


if __name__ == "__main__":
    sys.exit(main())
