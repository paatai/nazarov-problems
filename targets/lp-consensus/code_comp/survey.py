"""Screening survey of E tau_p2(eps) / E tau_p1(eps) over graph families and initial profiles.

Usage: python3 survey.py SET[,SET..] R [family-substring]
Writes results/survey_<SET>.json and prints the largest forward and reverse ratios.
p1 and p2 runs share seeds (identical vertex sequences); ratio SE = paired ratio-estimator SE.
Paths/cycles are omitted: with maximum degree 2 the dynamics does not depend on p.
"""
import json
import os
import sys
import time

import numpy as np

import lpdyn as L
from broadcast import SETS, paired_ratio


def bfs_order(ip, ix, s):
    n = ip.size - 1
    seen = np.zeros(n, bool)
    seen[s] = True
    order = [s]
    i = 0
    while i < len(order):
        v = order[i]
        i += 1
        for w in ix[ip[v]:ip[v + 1]]:
            if not seen[w]:
                seen[w] = True
                order.append(int(w))
    return np.array(order)


def ones_at(n, idx):
    f = np.zeros(n)
    f[np.asarray(idx, dtype=np.int64)] = 1.0
    return f


def instances(rng):
    out = []

    def add(fam, par, n, edges, profiles):
        ip, ix = L.graph(n, edges)
        for pname, f0 in profiles(ip, ix, n).items():
            out.append((fam, par, pname, ip, ix, np.asarray(f0, float)))

    for m in (16, 64, 256, 1024):
        n, e = L.star(m)
        add("star", f"m={m}", n, e, lambda ip, ix, n, m=m: {
            "centre=1": ones_at(n, [0]),
            "1 leaf=1": ones_at(n, [1]),
            "m/8 leaves=1": ones_at(n, range(1, 1 + max(1, m // 8))),
            "m/4 leaves=1": ones_at(n, range(1, 1 + max(1, m // 4))),
            "half leaves=1": ones_at(n, range(1, 1 + m // 2))})
    for a in (16, 64, 256):
        n, e = L.double_star(a, a)
        add("double star", f"a=b={a}", n, e, lambda ip, ix, n, a=a: {
            "hub=1": ones_at(n, [0]),
            "hub+its leaves=1": ones_at(n, [0] + list(range(2, 2 + a))),
            "1 leaf=1": ones_at(n, [2])})
    for (Lp, M) in ((10, 50), (30, 100), (100, 100)):
        n, e = L.broom(Lp, M)
        add("broom", f"L={Lp},M={M}", n, e, lambda ip, ix, n, Lp=Lp, M=M: {
            "tip=1": ones_at(n, [0]),
            "hub=1": ones_at(n, [Lp - 1]),
            "bristles=1": ones_at(n, range(Lp, n)),
            "7% bristles=1": ones_at(n, range(Lp, Lp + round(0.07 * M))),
            "22% bristles=1": ones_at(n, range(Lp, Lp + round(0.22 * M))),
            "30% bristles=1": ones_at(n, range(Lp, Lp + round(0.30 * M)))})
    for (a, b) in ((2, 50), (5, 50), (10, 100), (30, 30)):
        n, e = L.complete_bipartite(a, b)
        add("K_{a,b}", f"a={a},b={b}", n, e, lambda ip, ix, n, a=a: {
            "1 small-side=1": ones_at(n, [0]),
            "1 big-side=1": ones_at(n, [a]),
            "small side=1": ones_at(n, range(a))})
    for d in (6, 8, 10):
        n, e, lev = L.branching_tree([2] * d)
        add("binary tree", f"depth={d}", n, e, lambda ip, ix, n, lev=lev: {
            "root=1": ones_at(n, [0]),
            "1 leaf=1": ones_at(n, [lev[-1][0]]),
            "left subtree=1": ones_at(n, left_subtree(lev))})
    for br in ([8, 8], [30, 6], [100, 6], [30, 30], [10, 6, 10], [30, 6, 10], [8, 8, 8]):
        n, e, lev = L.branching_tree(br)
        add("star of stars", "br=" + "x".join(map(str, br)), n, e, lambda ip, ix, n, lev=lev: {
            "root=1": ones_at(n, [0]),
            "1 hub=1": ones_at(n, [lev[1][0]]),
            "1 deepest leaf=1": ones_at(n, [lev[-1][0]]),
            "1 hub's leaves=1": ones_at(n, lev[2][: len(lev[2]) // len(lev[1])])})
    for (m, Lp) in ((10, 20), (30, 50)):
        n, e = L.lollipop(m, Lp)
        add("lollipop", f"m={m},L={Lp}", n, e, lambda ip, ix, n, m=m: {
            "path end=1": ones_at(n, [n - 1]),
            "clique=1": ones_at(n, range(m))})
    for (legs, Lp) in ((10, 10), (50, 5)):
        n, e = L.spider(legs, Lp)
        add("spider", f"legs={legs},L={Lp}", n, e, lambda ip, ix, n, Lp=Lp: {
            "centre=1": ones_at(n, [0]),
            "1 leg=1": ones_at(n, range(1, 1 + Lp)),
            "1 foot=1": ones_at(n, [Lp])})
    for (m, Lp) in ((10, 0), (20, 5)):
        n, e = L.dumbbell(m, Lp)
        add("dumbbell", f"m={m},L={Lp}", n, e, lambda ip, ix, n, m=m: {
            "one clique=1": ones_at(n, range(m))})
    rnd = [("ER giant", "n=500,c=1.5", L.erdos_renyi_giant(500, 1.5, rng)),
           ("ER giant", "n=500,c=4", L.erdos_renyi_giant(500, 4.0, rng)),
           ("BA", "n=500,m=1", L.barabasi_albert(500, 1, rng)),
           ("BA", "n=500,m=2", L.barabasi_albert(500, 2, rng)),
           ("random regular", "n=500,d=3", L.random_regular(500, 3, rng))]
    for fam, par, (n, e) in rnd:
        def prof(ip, ix, n, rng=rng):
            deg = np.diff(ip)
            s = int(rng.integers(n))
            order = bfs_order(ip, ix, s)
            return {"max-degree vertex=1": ones_at(n, [int(np.argmax(deg))]),
                    "random vertex=1": ones_at(n, [s]),
                    "BFS ball 10%=1": ones_at(n, order[: n // 10]),
                    "BFS half=1": ones_at(n, order[: n // 2])}
        add(fam, par, n, e, prof)
    return out


def left_subtree(lev):
    idx = []
    for d, l in enumerate(lev[1:]):
        idx.extend(l[: len(l) // 2])
    return idx


def main():
    sets = sys.argv[1].split(",")
    R = int(sys.argv[2])
    filt = sys.argv[3] if len(sys.argv) > 3 else ""
    rng = np.random.default_rng(20261206)
    inst = [x for x in instances(rng) if filt in x[0]]
    # step budget per cell: a 4-run pilot capped at TPILOT steps per run; cells whose pilot hits the cap
    # are reported as censored (lower bound); otherwise R is reduced so that R*(E tau_p1 + E tau_p2) <= BUDGET
    TPILOT = np.int64(float(os.environ.get("SURVEY_TPILOT", 2e8)))
    BUDGET = float(os.environ.get("SURVEY_BUDGET", 3e9))
    tmax = np.int64(1_000_000_000)
    for name in sets:
        p1, p2, eps = SETS[name][:3]
        rows = []
        cens = []
        t00 = time.time()
        for j, (fam, par, pname, ip, ix, f0) in enumerate(inst):
            n = f0.size
            base = 8_000_000_000 + 100_000 * j
            t0 = time.time()
            pil = np.arange(base, base + 4, dtype=np.int64)
            q1 = L.run_many(ip, ix, f0, p1, eps, TPILOT, pil)
            q2 = L.run_many(ip, ix, f0, p2, eps, TPILOT, pil)
            if np.any(q1 < 0) or np.any(q2 < 0):
                c = dict(family=fam, par=par, profile=pname, n=n, censored_p1=int(np.sum(q1 < 0)),
                         censored_p2=int(np.sum(q2 < 0)), cap=int(TPILOT),
                         pilot_p1=q1.tolist(), pilot_p2=q2.tolist())
                cens.append(c)
                print(f"{fam:14s} {par:14s} {pname:20s} n={n:5d}  CENSORED pilot (cap {TPILOT:.0e}): p1 {q1.tolist()}  p2 {q2.tolist()}", flush=True)
                continue
            RR = int(min(R, max(10, BUDGET / max(1.0, q1.mean() + q2.mean()))))
            seeds = np.arange(base, base + RR, dtype=np.int64)
            t1 = L.run_many(ip, ix, f0, p1, eps, tmax, seeds)
            t2 = L.run_many(ip, ix, f0, p2, eps, tmax, seeds)
            if np.any(t1 < 0) or np.any(t2 < 0):
                print(f"  censored: {fam} {par} {pname}", flush=True)
                continue
            m1, s1 = L.summary(t1)
            m2, s2 = L.summary(t2)
            r, rs = paired_ratio(t2, t1) if m1 > 0 else (float("nan"), float("nan"))
            rows.append(dict(family=fam, par=par, profile=pname, n=n, R=RR, Etau_p1=m1, se1=s1, Etau_p2=m2, se2=s2,
                             ratio=r, ratio_se=rs, secs=time.time() - t0))
            print(f"{fam:14s} {par:14s} {pname:20s} n={n:5d}  E1={m1:11.1f}+-{s1:8.1f}  E2={m2:11.1f}+-{s2:8.1f}  "
                  f"ratio={r:7.3f}+-{rs:.3f}  [{time.time()-t0:.0f}s]", flush=True)
        rows_ok = [x for x in rows if np.isfinite(x["ratio"])]
        top = sorted(rows_ok, key=lambda x: -x["ratio"])[:12]
        bot = sorted(rows_ok, key=lambda x: x["ratio"])[:12]
        print(f"== {name} top forward ratios E tau_p2/E tau_p1:", flush=True)
        for x in top:
            print(f"   {x['ratio']:7.3f}+-{x['ratio_se']:.3f}  {x['family']} {x['par']} {x['profile']} n={x['n']}")
        print(f"== {name} top reverse ratios E tau_p1/E tau_p2:", flush=True)
        for x in bot:
            print(f"   {1/x['ratio']:7.3f}  {x['family']} {x['par']} {x['profile']} n={x['n']}")
        print(f"== {name} done in {time.time()-t00:.0f}s", flush=True)
        with open(f"results/survey_{name}{'_' + filt.replace(' ', '_') if filt else ''}.json", "w") as fh:
            json.dump(dict(set=name, p1=p1, p2=p2, eps=eps, R=R, rows=rows, censored=cens), fh, indent=1)
    print("DONE", flush=True)


if __name__ == "__main__":
    main()
