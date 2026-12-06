#!/usr/bin/env python3
"""Merge verified links (data/links/out_*.json, filtered by data/links/check_report.json) into problems.yaml:
`solution_refs` for SOLVED entries, `status_refs` for PARTIALLY SOLVED / UNCLEAR entries."""
import glob
import json
import os
import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def main():
    ypath = os.path.join(ROOT, "problems.yaml")
    data = yaml.safe_load(open(ypath))
    by_id = {p["id"]: p for p in data["problems"]}
    report = json.load(open(os.path.join(ROOT, "data/links/check_report.json")))
    ok_urls = {r["url"] for v in report.values() for r in v["refs"] if r["ok"]}
    counts = {"solution_refs": 0, "status_refs": 0, "dropped": 0}
    for f in sorted(glob.glob(os.path.join(ROOT, "data/links/out_*.json"))):
        for entry in json.load(open(f)):
            p = by_id.get(entry["id"])
            if p is None:
                continue
            refs = []
            for r in entry.get("refs", []):
                if r.get("url") not in ok_urls:
                    counts["dropped"] += 1
                    continue
                item = {"label": r["label"], "url": r["url"]}
                if r.get("locator"):
                    item["locator"] = r["locator"]
                refs.append(item)
            key = "solution_refs" if p["literature_status"] == "SOLVED" else "status_refs"
            if refs:
                p[key] = refs
                counts[key] += len(refs)
    yaml.safe_dump(data, open(ypath, "w"), sort_keys=False, allow_unicode=True, width=1000)
    print(counts)


if __name__ == "__main__":
    main()
