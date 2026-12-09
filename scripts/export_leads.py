"""Export leads/prospects.csv to site/hq/leads.json for the Agency HQ import button.

Each lead gets a stable id from its segment and name, so re-exporting never
duplicates leads that were already imported.
Usage: python3 scripts/export_leads.py
"""
import csv, json, re
from pathlib import Path

root = Path(__file__).resolve().parent.parent
rows = list(csv.DictReader(open(root / "leads/prospects.csv", newline="")))
prefix = {"brand": "brd", "local": "loc", "creator": "cre"}
seen, out = set(), []
for r in rows:
    d = {k: (v or "").strip() for k, v in r.items() if k}
    if not d.get("brand"):
        continue
    base = prefix.get(d.get("segment"), "lead") + "-" + re.sub(r"[^a-z0-9]+", "-", d["brand"].lower()).strip("-")[:40]
    i, n = base, 2
    while i in seen:
        i, n = f"{base}-{n}", n + 1
    seen.add(i)
    d["id"] = i
    d["status"] = d.get("status") or "new"
    out.append(d)
(root / "site/hq/leads.json").write_text("[\n" + ",\n".join(json.dumps(o, ensure_ascii=False) for o in out) + "\n]\n")
print(f"exported {len(out)} leads")
