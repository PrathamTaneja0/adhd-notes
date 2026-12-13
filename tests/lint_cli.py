"""Lint one file of Notion page markup: one violation per line, exit 1 if there are any.

Usage: python tests/lint_cli.py <file> [--kind unit|single|home|other] [--allow-code-diagrams]
"""
import argparse
import sys
from pathlib import Path

from page_lint import KINDS, lint_page


def main():
    parser = argparse.ArgumentParser(description="Lint Notion page markup against the approved look.")
    parser.add_argument("file", type=Path)
    parser.add_argument("--kind", choices=KINDS, default="unit")
    parser.add_argument("--allow-code-diagrams", action="store_true")
    args = parser.parse_args()

    # Violations quote emoji, and a redirected stdout on Windows is not UTF-8 by default.
    sys.stdout.reconfigure(encoding="utf-8")
    # utf-8-sig also reads a file saved with a byte-order mark; text mode turns CRLF into LF.
    violations = lint_page(args.file.read_text(encoding="utf-8-sig"), args.kind, args.allow_code_diagrams)
    for violation in violations:
        print(violation)
    return 1 if violations else 0


if __name__ == "__main__":
    sys.exit(main())
