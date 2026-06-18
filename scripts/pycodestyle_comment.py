#!/usr/bin/env python3

import subprocess
import sys

result = subprocess.run(
    ["pycodestyle", "."],
    capture_output=True,
    text=True
)

if result.stdout:
    print("Pycodestyle violations found:\n")
    print(result.stdout)
    sys.exit(1)

print("PASS: No pycodestyle violations found.")
