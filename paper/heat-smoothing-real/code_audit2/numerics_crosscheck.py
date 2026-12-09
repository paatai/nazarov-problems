"""Paper auditor 2: cross-check of the numbers quoted in Section 8 (numerical evidence) against the stored outputs in
code/ (general scans n=3..12, symmetric scans, verify_cells, symmetric Bernstein, Stroock-Varopoulos test).
Usage: python3 numerics_crosscheck.py   (reads ../code/*.json*)"""
import json, os
C = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "code")
def load(fn):
    t = open(os.path.join(C, fn)).read()
    try: return json.loads(t)
    except Exception: return [json.loads(l) for l in t.splitlines() if l.strip()]
gen = load("rerun_scan_general_n3_6.json") + load("gen_scan_n10.json") + load("gen_scan_n11_12.json")
print("general scan n values:", sorted(set(r["n"] for r in gen)))
for p in (6.0, 1.25):
    rows = [r for r in gen if abs(r["p"] - p) < 1e-9]
    best = min(rows, key=lambda r: r["W_over_d"])
    print(f"general p={p}: min W/d = {best['W_over_d']:.6f} at n={best['n']}, d={best['d']}")
    top = [r["W_over_d"] for r in rows if r["d"] == r["n"] - 1]
    print(f"   d=n-1: min {min(top):.9f} max {max(top):.9f} (count {len(top)})")
print("general scan: min W/d over all p:", min(r["W_over_d"] for r in gen))
sym = {}
for n in (100, 200, 400, 800):
    for r in load(f"symu_n{n}.json"): sym[(n, r["d"], r["p"])] = r
print("symmetric p=6, d=16:", [round(sym[(n, 16, 6.0)]["W_over_d"], 4) for n in (100, 200, 400, 800)])
print("symmetric p=6, d=1 P/d:", [round(sym[(n, 1, 6.0)]["P_over_d"], 4) for n in (100, 200) if (n, 1, 6.0) in sym])
print("symmetric max H_at_1_over_d:", max(r.get("H_at_1_over_d", 0) or 0 for r in sym.values()))
for c in load("verify_cells.jsonl"):
    v = c.get("mp_W_over_d", c.get("mp_over_d"))
    print(f"verify_cells n={c['n']} d={c['d']} p={c['p']} {c.get('mode', 'W')}: mp ratio/d={v:.6f} "
          f"quantiles(5,25,50,75,95%)={c['mass_quantiles_j']} sign_changes={c['sign_changes']}")
bern = load("sym_bernstein.jsonl")
for r in bern:
    if abs(r["p"] - 6) < 1e-9 and abs(r["k"] - 0.32 * r["n"]) <= 1:
        print(f"Bernstein p=6 n={r['n']} k={r['k']}: B/k={r['B_over_k']:.3f} B/n={r['B']/r['n']:.3f}")
print("Bernstein p=6, |k-0.16n|<=1, max (B/k, n, k):", max((round(r["B_over_k"], 3), r["n"], r["k"]) for r in bern
      if abs(r["p"] - 6) < 1e-9 and abs(r["k"] - 0.16 * r["n"]) <= 1))
for r in load("nl_test_n200.jsonl"):
    print(f"SV n=200 p={r['p']} d={r['d']}: min_gamma={r['min_gamma']:.3g} P/d={r['P_over_d']:.3f}")
