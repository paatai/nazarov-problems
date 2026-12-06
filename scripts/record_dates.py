#!/usr/bin/env python3
"""Fill `recorded` / `recorded_commit` in problems.yaml for entries with a verified result (progress full/partial).

`recorded` is the time (PT) of the first commit that records the result as verified: either problems.yaml with
`our_status` starting "verified" for that id, or the target's AUDIT.md containing a VERIFIED verdict; the earlier of
the two is used. Only committed history is read, so run it after the commit that records a new verified result.
Existing values are kept."""
import os
import re
import subprocess
from datetime import datetime, timedelta, timezone

import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PT = timezone(timedelta(hours=-8))
AUDIT_MARK = re.compile(r"VERIFIED|\bverified \(passed")


def git(*args):
    return subprocess.run(["git", "-C", ROOT, *args], capture_output=True, text=True).stdout


def history(path):
    out = []
    for line in git("log", "--reverse", "--format=%H %ct", "--", path).splitlines():
        h, ct = line.split()
        out.append((h, int(ct)))
    return out


def main():
    ypath = os.path.join(ROOT, "problems.yaml")
    data = yaml.safe_load(open(ypath))
    todo = [p for p in data["problems"] if str(p.get("our_status", "")).startswith("verified")
            and p.get("progress") in ("full", "partial") and not p.get("recorded")]
    if not todo:
        print("nothing to fill")
        return
    first = {}
    for h, ct in history("problems.yaml"):
        snap = yaml.safe_load(git("show", f"{h}:problems.yaml")) or {}
        for q in snap.get("problems", snap if isinstance(snap, list) else []):
            if str(q.get("our_status", "")).startswith("verified") and q["id"] not in first:
                first[q["id"]] = (ct, h)
    audit = {}
    for p in todo:
        t = p.get("target")
        if t and t not in audit:
            audit[t] = None
            f = f"targets/{t}/AUDIT.md"
            for h, ct in history(f):
                if AUDIT_MARK.search(git("show", f"{h}:{f}")):
                    audit[t] = (ct, h)
                    break
    for p in todo:
        cands = [c for c in (first.get(p["id"]), audit.get(p.get("target"))) if c]
        if not cands:
            print(f"{p['id']}: no committed verified record yet")
            continue
        ct, h = min(cands)
        p["recorded"] = datetime.fromtimestamp(ct, PT).strftime("%Y-%m-%d %H:%M PT")
        p["recorded_commit"] = h[:7]
        print(p["id"], p["recorded"], p["recorded_commit"])
    yaml.safe_dump(data, open(ypath, "w"), sort_keys=False, allow_unicode=True, width=1000)


if __name__ == "__main__":
    main()
