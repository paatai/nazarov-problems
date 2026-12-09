"""Auditor 2 (v2): independent extraction of the numbers quoted in Section 11.3 and Remark 10.8.

Reads the rerun outputs in ./rerun (b1_nonadaptive.txt, bohr2_adaptive.txt, pseudorandom_sublevel.txt)
and recomputes each quoted number with its own parser (not summary_v2.py).
"""
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
R = os.path.join(HERE, "rerun")


def b1():
    rows = []
    for line in open(os.path.join(R, "b1_nonadaptive.txt")):
        if not re.match(r"^\d", line):
            continue
        left, mid, right = line.split("|")
        p, n, N, seed, m = left.split()
        vals = [float(x) for x in mid.split()]
        mus = [float(x) for x in right.split()]
        rows.append((float(p), int(n), int(N), int(seed), float(m), vals, mus))
    print(f"[b1] runs = {len(rows)}")
    names = ["arc", "cells", "karcs", "per", "bohr2"]
    win = {k: [] for k in names}
    for p, n, N, seed, m, v, mus in rows:
        j = min(range(5), key=lambda i: v[i])
        win[names[j]].append((p, n, seed, m, v[0] / v[j]))
    for k in names:
        lst = win[k]
        if not lst:
            continue
        fac = [x[-1] for x in lst]
        print(f"[b1] smallest={k}: {len(lst)} runs; arc/smallest in [{min(fac):.3f},{max(fac):.3f}]; "
              f"n-values {sorted(set(x[1] for x in lst))}")
    for p in (0.6, 0.75):
        ns = sorted({r[1] for r in rows if r[0] == p})
        for n in (ns[0], ns[-1]):
            for m in (0.25, 0.5):
                lam = [r[5][1] for r in rows if r[0] == p and r[1] == n and r[4] == m]
                print(f"[b1] cells p={p} n={n} m={m}: lambda in [{min(lam):.4f},{max(lam):.4f}]")
    mus = [u for r in rows for u in r[6]]
    print(f"[b1] measures of the non-arc sets: [{min(mus):.3f},{max(mus):.3f}]")
    Ns = sorted({(r[0], r[1], r[2]) for r in rows})
    print(f"[b1] (p,n,N): {Ns}")


def bohr2():
    runs = []
    lines = open(os.path.join(R, "bohr2_adaptive.txt")).read().splitlines()
    for line in lines:
        if not re.match(r"^\d", line):
            continue
        m = re.match(r"^(\d+)\s+(\d+)\s+(\d+)\s+([\d.]+)\s+\|\s+(\S+)\s+(\S+)\s+(\d+)\s+(\S+)\s+\((\d+),(\d+),([\d.]+),([\d.]+),([\d.]+)\)\s+(\S+)\s+\((\d+), (\d+)\)", line)
        g = m.groups()
        runs.append(dict(n=int(g[0]), N=int(g[1]), seed=int(g[2]), m=float(g[3]), lam_arc=float(g[4]),
                         per=float(g[5]), Dstar=int(g[6]), box=float(g[7]), D1=int(g[8]), D2=int(g[9]),
                         h1=float(g[10]), h2=float(g[11]), mu=float(g[12]), ratio=float(g[13]),
                         c1=int(g[14]), c2=int(g[15])))
    print(f"[bohr2] runs = {len(runs)}")
    nd = [r for r in runs if abs(r["ratio"] - 1) > 1e-9]
    print(f"[bohr2] non-degenerate runs {len(nd)}: ratio in [{min(r['ratio'] for r in nd):.3f},{max(r['ratio'] for r in nd):.3f}]")
    for r in runs:
        if abs(r["ratio"] - 1) <= 1e-9:
            print(f"[bohr2] ratio 1: n={r['n']} seed={r['seed']} m={r['m']} D=({r['D1']},{r['D2']}) h=({r['h1']},{r['h2']}) mu={r['mu']}")
    print(f"[bohr2] clusters L=1 in [{min(r['c1'] for r in runs)},{max(r['c1'] for r in runs)}], "
          f"L=2 in [{min(r['c2'] for r in runs)},{max(r['c2'] for r in runs)}]")
    for r in runs:
        print(f"[bohr2] n={r['n']} seed={r['seed']} m={r['m']}: D*={r['Dstar']} pair=({r['D1']},{r['D2']}) "
              f"contains D*={r['Dstar'] in (r['D1'], r['D2'])} ratio={r['ratio']} mu={r['mu']}")


def pseudo():
    rows = []
    for line in open(os.path.join(R, "pseudorandom_sublevel.txt")):
        if not re.match(r"^\d", line):
            continue
        left, right = line.split("|")
        p, n, N, seed, m = left.split()
        big, Rr, phi, lam, lam_arc, mR = (float(x) for x in right.split())
        rows.append((int(n), float(m), big, Rr, phi, lam))
    print(f"[pseudo] rows = {len(rows)}; sqrt(n) max|chi^| <= {max(r[2] for r in rows):.3f}")
    for m in (0.25, 0.5):
        s = [r for r in rows if r[1] == m]
        print(f"[pseudo] m={m}: max|R-phi| = {max(abs(r[3]-r[4]) for r in s):.4f}; lambda in "
              f"[{min(r[5] for r in s):.4f},{max(r[5] for r in s):.4f}]; phi={s[0][4]}")


if __name__ == "__main__":
    b1()
    bohr2()
    pseudo()
