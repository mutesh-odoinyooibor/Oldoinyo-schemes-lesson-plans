#!/usr/bin/env python3
"""Put KICD curriculum-design outcomes into app/src/main/assets/www/index.html

CSV columns (header row required): grade, area, substrand, outcome, type
  grade     7 / 8 / 9
  area      exactly as in the app (e.g. Mathematics, English)
  substrand exactly as in the app's library list
  outcome   one "Specific Learning Outcome" from the design, e.g. "separate homogeneous mixtures using appropriate methods"
  type      knowledge | skill | attitude   (ignored; the app works it out)
Usage: python3 tools/build_outcomes.py my_outcomes.csv
Existing entries for other sub-strands are kept.
"""
import csv, json, sys, re
path = "app/src/main/assets/www/index.html"
h = open(path, encoding="utf-8").read()
m = re.search(r"/\*SSO-START\*/\nwindow\.__SSO=(.*?);\n/\*SSO-END\*/", h, re.S)
sso = json.loads(m.group(1))
new = {}
for r in csv.DictReader(open(sys.argv[1], encoding="utf-8-sig")):
    key = f"{r['grade'].strip()}|{r['area'].strip()}|{r['substrand'].strip()}"
    new.setdefault(key, []).append(r["outcome"].strip().rstrip("."))
sso.update(new)
h = h[:m.start()] + "/*SSO-START*/\nwindow.__SSO=" + json.dumps(sso, indent=0, ensure_ascii=False) + ";\n/*SSO-END*/" + h[m.end():]
open(path, "w", encoding="utf-8").write(h)
print(f"Updated {len(new)} sub-strands; {len(sso)} in total.")
