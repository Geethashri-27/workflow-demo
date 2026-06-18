#!/usr/bin/env python3

import pathlib
import sys

LIMIT = 100
failed = False

for file in pathlib.Path(".").rglob("*.py"):
    if ".git" in str(file):
        continue

    with open(file, "r", encoding="utf-8") as f:
        line_count = len(f.readlines())

    if line_count > LIMIT:
        print(
            f"ERROR: {file} has "
            f"{line_count} lines (limit {LIMIT})"
        )
        failed = True

if failed:
    sys.exit(1)

print("PASS: All Python files are within the line limit.")
