"""Evidence-only experiments for constructor_A.md (small outputs, printed and saved as JSON).

  python experiments.py p2      # Theorem 1 check: E T(1/2) for p = 2 vs 2 n Tr(G) and n t_B
  python experiments.py scale   # per-scale times S^+(2^-k) for p = 3 (missing lemma ML)
  python experiments.py const   # constant boundary data, p = 3: E T(1/2) on K_m + one boundary edge
"""
import json
import sys
import time
import numpy as np
import bdyn as B

OUT = {}


def mean_se(t):
    t = np.asarray(t, float)
    return float(t.mean()), float(t.std(ddof=1) / np.sqrt(t.size))


def hit(ip, ix, interior, h, p, delta, R, seed0, tmax=4_000_000_000):
    f0 = h.copy()
    f0[interior] += delta
    seeds = np.arange(seed0, seed0 + R, dtype=np.int64)
    t = B.hit_many(ip, ix, interior, f0, h, float(p), 0.5 * delta, np.int64(tmax), seeds)
    if np.any(t < 0):
        raise RuntimeError("censored")
    return t


def exp_p2():
    rows = []
    fams = []
    for m, L in [(8, 8), (16, 16), (32, 32)]:
        fams.append((f"lollipop m={m} L={L}", B.lollipop_bd(m, L, top=0.0)))
    for L, M in [(8, 8), (16, 16), (32, 32)]:
        fams.append((f"broom L={L} M={M}", B.broom_bd(L, M, top=0.0)))
    for m in [16, 32, 64]:
        fams.append((f"clique+1 m={m}", B.clique_one_edge(m)))
    for name, (N, e, bnd, vals) in fams:
        ip, ix, interior, h = B.setup(N, e, bnd, [0.0] * len(bnd), 2.0)
        n = interior.size
        tr, tB = B.green_trace(ip, ix, interior)
        t = hit(ip, ix, interior, h, 2.0, 1.0, 400, 1000)
        mu, se = mean_se(t)
        row = dict(graph=name, n=int(n), ET_half=mu, se=se, bound_2nTr=2 * n * tr, n_tB=n * tB,
                   ratio=mu / (2 * n * tr))
        rows.append(row)
        print(json.dumps(row), flush=True)
    OUT["p2"] = rows


def exp_scale(p=3.0, K=10, R=200):
    rows = []
    rng = np.random.default_rng(7)
    fams = []
    for m, L in [(8, 8), (16, 16), (32, 32)]:
        fams.append((f"lollipop m={m} L={L} data(0,1)", B.lollipop_bd(m, L, top=1.0)))
    for L, M in [(8, 8), (16, 16), (32, 32)]:
        fams.append((f"broom L={L} M={M} data(0,1)", B.broom_bd(L, M, top=1.0)))
    for d in [3, 4, 5]:
        fams.append((f"binary tree depth={d} random leaf data", B.tree_bd(d, rng)))
    for m, L in [(6, 4), (12, 8), (24, 16)]:
        fams.append((f"dumbbell m={m} L={L} data(0,1)", B.dumbbell_bd(m, L, top=1.0)))
    for m, L in [(8, 8), (16, 16), (32, 32)]:
        fams.append((f"lollipop m={m} L={L} constant data 0", B.lollipop_bd(m, L, top=0.0)))
    for name, (N, e, bnd, vals) in fams:
        t0 = time.time()
        ip, ix, interior, h = B.setup(N, e, bnd, vals, p)
        n = interior.size
        S = []
        for k in range(K + 1):
            t = hit(ip, ix, interior, h, p, 2.0 ** (-k), R, 10_000 * (k + 1))
            S.append(mean_se(t))
        row = dict(graph=name, p=p, n=int(n), S=[s[0] for s in S], se=[s[1] for s in S],
                   S_over_n3=[s[0] / n ** 3 for s in S], max_ratio_to_S0=max(s[0] for s in S) / S[0][0],
                   secs=round(time.time() - t0, 1))
        rows.append(row)
        print(json.dumps(row), flush=True)
    OUT[f"scale_p{p:g}"] = rows


def exp_const(p=3.0, R=200):
    rows = []
    for m in [8, 16, 32, 64]:
        N, e, bnd, vals = B.clique_one_edge(m)
        ip, ix, interior, h = B.setup(N, e, bnd, vals, p)
        t = hit(ip, ix, interior, h, p, 1.0, R, 77)
        mu, se = mean_se(t)
        row = dict(graph=f"K_{m} + one boundary edge", p=p, n=m, ET_half=mu, se=se, over_n3=mu / m ** 3,
                   over_n2=mu / m ** 2)
        rows.append(row)
        print(json.dumps(row), flush=True)
    OUT[f"const_p{p:g}"] = rows


if __name__ == "__main__":
    which = sys.argv[1]
    if which == "p2":
        exp_p2()
    elif which == "scale":
        exp_scale(p=float(sys.argv[2]) if len(sys.argv) > 2 else 3.0)
    elif which == "const":
        exp_const(p=float(sys.argv[2]) if len(sys.argv) > 2 else 3.0)
    tag = "_".join(sys.argv[1:])
    with open(f"results_{tag}.json", "w") as fh:
        json.dump(OUT, fh, indent=1)
