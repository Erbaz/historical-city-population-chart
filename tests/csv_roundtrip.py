"""Round-trip test: parse the timeline CSV and re-emit it byte-identically.

Proves the writer used by build_audited_csv.py is lossless before any values change.
Run: python tests/csv_roundtrip.py
"""
import csv
import io
import os
import sys

BASE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(BASE, "..", "research", "historical_city_population_timeline.csv")

with open(SRC, encoding="utf-8-sig", newline="") as fh:
    raw = fh.read()
rows = list(csv.reader(io.StringIO(raw)))

buf = io.StringIO()
w = csv.writer(buf, lineterminator="\r\n", quoting=csv.QUOTE_MINIMAL)
w.writerows(rows)
emitted = buf.getvalue()

if emitted == raw:
    print(f"ROUND-TRIP OK: {len(rows)-1} rows x {len(rows[0])} cols reproduced byte-identically")
    sys.exit(0)

print(f"ROUND-TRIP DIFFERS: original {len(raw)} chars vs emitted {len(emitted)} chars")
orig_lines = raw.split("\n")
new_lines = emitted.split("\n")
for i, (a, b) in enumerate(zip(orig_lines, new_lines)):
    if a != b:
        print(f"first differing line {i}:")
        print("  orig:", a[:200])
        print("  new :", b[:200])
        break
sys.exit(1)
