#!/usr/bin/env python3
"""Turn a CSV of curriculum-design outcomes into app/src/main/assets/www/outcomes.js

CSV columns (header row required):
  grade, area, substrand, lesson, outcome, type
  grade     7 / 8 / 9
  area      exactly as in the app (e.g. Mathematics, English, Social Studies)
  substrand exactly as in the app's library list
  lesson    1, 2, 3 ... (order within the sub-strand; use as many lessons as you have)
  outcome   e.g. "add whole numbers up to 1,000,000 in different situations"
  type      knowledge | skill | attitude

Usage: python3 tools/build_outcomes.py my_outcomes.csv
"""
import csv, json, sys, collections
out = collections.OrderedDict()
for r in csv.DictReader(open(sys.argv[1], encoding="utf-8-sig")):
    key = f"{r['grade'].strip()}|{r['area'].strip()}|{r['substrand'].strip()}"
    lessons = out.setdefault(key, collections.defaultdict(list))
    lessons[int(r['lesson'])].append(f"{r['outcome'].strip().rstrip('.')} ({r['type'].strip().lower()})")
res = {k: [v[i] for i in sorted(v)] for k, v in out.items()}
path = "app/src/main/assets/www/outcomes.js"
open(path, "w", encoding="utf-8").write(
    "window.__OUTCOMES = " + json.dumps(res, ensure_ascii=False, indent=1) + ";\n")
print(f"Wrote {len(res)} sub-strands to {path}")
