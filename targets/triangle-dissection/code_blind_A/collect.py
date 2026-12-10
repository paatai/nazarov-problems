#!/usr/bin/env python3
"""Collect case CNF md5 lists and case run records into results_cases.txt (small text file)."""
import json, glob, os

C = "/tmp/blindA/cases"
out = []
LOGS = ["trivial.jsonl", "hard.jsonl", "w1.jsonl", "w2.jsonl", "w3.jsonl", "../r6.jsonl", "../r6b.jsonl"]
records = []
for f in LOGS:
    p = os.path.join(C, f)
    if os.path.exists(p):
        records += [(f, json.loads(l)) for l in open(p)]
certified = {r["md5"] for _, r in records
             if r["result"] == "UNSAT" and "VERIFIED" in (r.get("lrat_check") or r.get("drat_trim") or "")}
for f in sorted(glob.glob(C + "/*_md5.txt")):
    rows = [l.split() for l in open(f) if l.strip()]
    missing = [a for a, _, m in rows if m not in certified]
    out.append("## md5 list %s: %d cases, certified UNSAT (LRAT/DRAT VERIFIED) %d, missing cases %s"
               % (os.path.basename(f), len(rows), len(rows) - len(missing), missing or "none"))
    out += [" ".join(r) for r in rows]
for f in LOGS:
    rs = [r for g, r in records if g == f]
    if not rs:
        continue
    out.append("## run records " + f + " (cnf, md5, result, solve s, proof bytes, checker, check s)")
    for r in rs:
        out.append("%s %s %s %s %s %s %s" % (r["cnf"], r["md5"], r["result"], r["solve_time_s"], r.get("proof_bytes"),
                                           r.get("lrat_check", r.get("drat_trim")), r.get("check_time_s")))
open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "results_cases.txt"), "w").write("\n".join(out) + "\n")
print(len(out), "lines")
