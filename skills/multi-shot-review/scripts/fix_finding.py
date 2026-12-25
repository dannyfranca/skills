#!/usr/bin/env python3
"""Mark one active review finding as fixed with an immutable note."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from review_state import ReviewState, ReviewStateError


def main() -> int:
    parser = argparse.ArgumentParser(description="Mark one active finding as fixed with a note.")
    parser.add_argument("--review-dir", required=True, type=Path)
    parser.add_argument("--id", required=True, dest="finding_id")
    note = parser.add_mutually_exclusive_group(required=True)
    note.add_argument("--note")
    note.add_argument("--note-file", type=Path)
    args = parser.parse_args()
    try:
        note_text = (
            args.note
            if args.note is not None
            else args.note_file.read_text(encoding="utf-8")
        )
        with ReviewState.locked(args.review_dir) as state:
            _changed, message = state.fix_finding(args.finding_id, note_text)
            state.save()
    except (OSError, UnicodeError, ReviewStateError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    print(message)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
