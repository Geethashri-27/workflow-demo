#!/usr/bin/env python3

import ast
import pathlib
import sys

failed = False

for file in pathlib.Path(".").rglob("*.py"):
    if "scripts" in str(file):
        continue

    try:
        source = file.read_text(encoding="utf-8")
        tree = ast.parse(source)
    except Exception as e:
        print(f"Could not parse {file}: {e}")
        failed = True
        continue

    for node in ast.walk(tree):
        if isinstance(node, ast.FunctionDef):
            if ast.get_docstring(node) is None:
                print(
                    f"{file}:{node.lineno} "
                    f"Function '{node.name}' missing docstring"
                )
                failed = True

if failed:
    sys.exit(1)

print("PASS: Every function contains a docstring.")
