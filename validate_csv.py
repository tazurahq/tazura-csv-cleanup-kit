#!/usr/bin/env python3
"""Validate a CSV file: duplicate rows, blank cells, ragged rows, stray whitespace."""
import csv
import sys
from collections import Counter


def main(path):
    with open(path, newline="", encoding="utf-8-sig") as f:
        rows = list(csv.reader(f))
    if not rows:
        print("File is empty.")
        return 1
    header, data = rows[0], rows[1:]
    problems = 0
    print(f"Columns: {len(header)}  Data rows: {len(data)}")
    if len(set(header)) != len(header):
        print("Duplicate column names in header.")
        problems += 1
    for i, row in enumerate(data, start=2):
        if len(row) != len(header):
            print(f"Row {i}: has {len(row)} fields, expected {len(header)}.")
            problems += 1
        for j, cell in enumerate(row):
            if cell != cell.strip():
                print(f"Row {i}, column {j + 1}: stray whitespace.")
                problems += 1
            if cell == "":
                print(f"Row {i}, column {j + 1}: blank value.")
                problems += 1
    for row, count in Counter(tuple(r) for r in data).items():
        if count > 1:
            print(f"Duplicate row x{count}: {row}")
            problems += 1
    print("OK" if problems == 0 else f"{problems} problem(s) found.")
    return 0 if problems == 0 else 1


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python3 validate_csv.py your-file.csv")
        raise SystemExit(2)
    raise SystemExit(main(sys.argv[1]))
