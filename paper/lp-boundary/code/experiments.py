"""Numerical evidence for the paper (no proof uses it).  Each command prints its results and
writes them to out_<command>[_<p>].txt in this directory.

  python3 experiments.py p2         # p = 2: E T(eps) vs 2 n Tr(G) ceil(log2(1/eps)) and n t_B
  python3 experiments.py cycle      # pinned cycle: E tau(eps) vs the two-sided bounds
  python3 experiments.py scale 2.5  # per-scale times S^+(2^-k), k = 0..10 (also 3 and 4)
  python3 experiments.py const 3    # constant boundary data on K_m plus one boundary edge
  python3 experiments.py bdry 3     # dependence on the number of boundary vertices

All +- values are one standard error.  Seeds are fixed, so the outputs are reproducible.
"""
import json
import math
import sys
import time
import numpy as np
import bdyn as B

LINES = []


def out(s=""):
    print(s, flush=True)
    LINES.append(s)


def mean_se(t):
    t = np.asarray(t, float)
    return float(t.mean()), float(t.std(ddof=1) / math.sqrt(t.size))


def run_levels(ip, ix, interior, f0, h, p, targets, R, seed0, tmax=20_000_000_000):
    seeds = np.arange(seed0, seed0 + R, dtype=np.int64)
    T = B.hit_levels_many(ip, ix, interior, f0, h, float(p), np.asarray(targets, float),
                          np.int64(tmax), seeds)
    if np.any(T < 0):
        raise RuntimeError("censored run")
    return T


def exp_p2(R=400):
    out("p = 2, zero boundary data, f_0 = 1 on I (so tau_2(eps) = T(eps) = min{t: max_I f_t <= eps}).")
    out("Columns: n, Tr G, t_B, then for eps = 1/2, 2^-4, 2^-8: E T(eps) +- se and")
    out("ratio = E T(eps) / (2 n Tr G ceil(log2(1/eps)))  [Theorem A: ratio <= 1];")
    out("last column: E T(1/2) / (n t_B)  [converse bound: >= 1/4].")
    eps = [0.5, 2.0 ** -4, 2.0 ** -8]
    fams = []
    for m in [8, 16, 32]:
        fams.append((f"single-boundary lollipop m=L={m}", B.lollipop_single(m, m), m))
    for m in [8, 16, 32]:
        fams.append((f"two-terminal clique-path m=L={m}", B.clique_path_two_terminal(m, m, top=0.0), None))
    for n in [16, 32, 64]:
        fams.append((f"path, one end attached, n={n}", B.path_one_end(n), None))
    for m in [16, 32, 64]:
        fams.append((f"K_m plus one boundary edge, m={m}", B.clique_one_edge(m), None))
    for name, (N, e, bnd, vals), mlol in fams:
        t0 = time.time()
        ip, ix, interior, h = B.setup(N, e, bnd, [0.0] * len(bnd), 2.0)
        n = interior.size
        tr, tB = B.green(ip, ix, interior)
        if mlol is not None:
            m = L = mlol
            tB_exact = (m - 1) + (L + 1) * (m * (m - 1) + L + 1)
            assert abs(tB - tB_exact) < 1e-6 * tB_exact, (tB, tB_exact)
        f0 = np.zeros(N)
        f0[interior] = 1.0
        T = run_levels(ip, ix, interior, f0, h, 2.0, eps, R, 1000)
        row = dict(graph=name, n=int(n), trG=tr, tB=tB, R=R)
        cells = []
        for j, ep in enumerate(eps):
            mu, se = mean_se(T[:, j])
            k = math.ceil(math.log2(1.0 / ep))
            ratio = mu / (2 * n * tr * k)
            row[f"ET_{ep:g}"] = mu
            row[f"se_{ep:g}"] = se
            row[f"ratio_{ep:g}"] = ratio
            cells.append(f"{mu:11.1f} +- {se:8.1f} ({ratio:.3f})")
        row["ET_half_over_ntB"] = row["ET_0.5"] / (n * tB)
        row["secs"] = round(time.time() - t0, 1)
        out(f"{name:38s} n={n:3d} TrG={tr:10.1f} tB={tB:10.1f} | " + " | ".join(cells)
            + f" | {row['ET_half_over_ntB']:.3f}")
        out("  JSON " + json.dumps(row))


def exp_cycle(R=400):
    out("Pinned cycle C_{n+1}: one boundary vertex (value 0), f_0 = 1 on the n interior vertices.")
    out("Every interior degree is 2, so the dynamics (and tau(eps)) are the same for every p in (1,inf].")
    out("lower = (n^3/13) log(1/(2 eps)) - 1 if log(1/(2eps)) <= n^2/1510 (else '-');")
    out("upper = 2 n Tr G ceil(log2(1/eps)) = (2/3) n^2 (n+2) ceil(log2(1/eps)).")
    out("slope = [E tau(2^-14) - E tau(2^-10)] / (4 log 2), compared with n/mu, mu = 1 - cos(pi/(n+1)).")
    ks = list(range(1, 15))
    eps = [2.0 ** -k for k in ks]
    for n in [33, 64, 128, 256]:
        t0 = time.time()
        N, e, bnd, vals = B.pinned_cycle(n)
        ip, ix, interior, h = B.setup(N, e, bnd, vals, 2.0)
        tr, tB = B.green(ip, ix, interior)
        assert abs(tr - n * (n + 2) / 3) < 1e-6 * tr
        f0 = np.zeros(N)
        f0[interior] = 1.0
        T = run_levels(ip, ix, interior, f0, h, 2.0, eps, R, 5000 + n)
        mu_n = 1 - math.cos(math.pi / (n + 1))
        out(f"n = {n}   (R = {R} runs)")
        rows = []
        for j, k in enumerate(ks):
            m, se = mean_se(T[:, j])
            Lg = math.log(1 / (2 * eps[j]))
            lower = n ** 3 / 13 * Lg - 1 if (Lg <= n * n / 1510 and eps[j] <= 0.25) else None
            upper = 2 * n * tr * k
            rows.append(dict(eps=eps[j], E=m, se=se, lower=lower, upper=upper))
            lw = f"{lower:12.1f}" if lower is not None else "           -"
            out(f"   eps=2^-{k:<2d}  E tau = {m:13.1f} +- {se:9.1f}   lower {lw}   upper {upper:14.1f}"
                f"   E/upper = {m / upper:.3f}")
        slope = (rows[-1]["E"] - rows[-5]["E"]) / (4 * math.log(2))
        out(f"   slope = {slope:.1f},  n/mu = {n / mu_n:.1f},  ratio = {slope / (n / mu_n):.3f}"
            f"   ({time.time() - t0:.1f}s)")
        out("  JSON " + json.dumps(dict(n=n, R=R, rows=rows, slope=slope, n_over_mu=n / mu_n)))


def exp_scale(p, K=10, R=200):
    out(f"Per-scale times S^+(delta) = E min{{t: max_I (f_t - h) <= delta/2}} for the process from")
    out(f"f_0 = h + delta on I, p = {p:g}, delta = 2^-k, k = 0..{K}, {R} runs per scale.")
    out("Columns: n, S^+(1), S^+(1)/n^3, max_k S^+(2^-k)/S^+(1), S^+(2^-K)/S^+(1).")
    rng = np.random.default_rng(7)
    fams = []
    for m in [8, 16, 32]:
        fams.append((f"two-terminal clique-path m=L={m}, data (0,1)", B.clique_path_two_terminal(m, m, top=1.0)))
    for L in [8, 16, 32]:
        fams.append((f"broom L=M={L}, data (0,1)", B.broom_bd(L, L, top=1.0)))
    for d in [3, 4, 5]:
        fams.append((f"binary tree depth {d}, random leaf data", B.tree_bd(d, rng)))
    for m, L in [(6, 4), (12, 8), (24, 16)]:
        fams.append((f"dumbbell m={m} L={L}, data (0,1)", B.dumbbell_bd(m, L, top=1.0)))
    for m in [8, 16, 32]:
        fams.append((f"single-boundary lollipop m=L={m} (constant data)", B.lollipop_single(m, m)))
    for name, (N, e, bnd, vals) in fams:
        t0 = time.time()
        ip, ix, interior, h = B.setup(N, e, bnd, vals, p)
        n = interior.size
        S = []
        for k in range(K + 1):
            d = 2.0 ** (-k)
            f0 = h.copy()
            f0[interior] += d
            T = run_levels(ip, ix, interior, f0, h, p, [0.5 * d], R, 10_000 * (k + 1))
            S.append(mean_se(T[:, 0]))
        mx = max(s[0] for s in S) / S[0][0]
        out(f"{name:52s} n={n:3d}  S(1)={S[0][0]:10.1f} +- {S[0][1]:7.1f}  S(1)/n^3={S[0][0] / n ** 3:.4f}"
            f"  max ratio={mx:.3f}  last ratio={S[-1][0] / S[0][0]:.3f}  ({time.time() - t0:.1f}s)")
        out("  JSON " + json.dumps(dict(graph=name, p=p, n=int(n), S=[s[0] for s in S],
                                        se=[s[1] for s in S], max_ratio=mx)))


def exp_const(p, R=200):
    out(f"Constant boundary data (value 0), f_0 = 1 on I, p = {p:g}: E T(1/2) on K_m plus one boundary edge.")
    for m in [8, 16, 32, 64]:
        N, e, bnd, vals = B.clique_one_edge(m)
        ip, ix, interior, h = B.setup(N, e, bnd, vals, p)
        f0 = np.zeros(N)
        f0[interior] = 1.0
        T = run_levels(ip, ix, interior, f0, h, p, [0.5], R, 77)
        mu, se = mean_se(T[:, 0])
        out(f"K_{m:<3d}+ edge: E T(1/2) = {mu:10.1f} +- {se:7.1f}   /m^2 = {mu / m ** 2:.3f}   /m^3 = {mu / m ** 3:.4f}")
        out("  JSON " + json.dumps(dict(m=m, p=p, ET=mu, se=se)))


def exp_bdry(p, R=400):
    out(f"Single-boundary lollipop m=L=8 (n=16) plus k extra boundary vertices with uniform data,")
    out(f"each attached to a uniformly random interior vertex; p = {p:g}.  E tau^+(1/4) and E tau^-(1/4):")
    out("tau^+ (tau^-) is the time for the process from 1 (from 0) on I to get within 1/4 of h.")
    rng = np.random.default_rng(11)
    base = B.lollipop_single(8, 8)
    for k in [0, 1, 10, 100, 1000, 10000]:
        N, e, bnd, vals = B.add_boundary(*base, k, rng)
        ip, ix, interior, h = B.setup(N, e, bnd, vals, p)
        n = interior.size
        fp = h.copy()
        fp[interior] = 1.0
        Tp = run_levels(ip, ix, interior, fp, h, p, [0.25], R, 300 + k)
        # tau^- for data phi equals tau^+ for data 1 - phi
        hm = 1.0 - h
        fm = hm.copy()
        fm[interior] = 1.0
        Tm = run_levels(ip, ix, interior, fm, hm, p, [0.25], R, 900 + k)
        a, sa = mean_se(Tp[:, 0])
        b, sb = mean_se(Tm[:, 0])
        out(f"k={k:6d} |V|={N:6d}  E tau^+ = {a:9.1f} +- {sa:6.1f}   E tau^- = {b:9.1f} +- {sb:6.1f}"
            f"   (n H_n = {n * sum(1.0 / i for i in range(1, n + 1)):.1f})")
        out("  JSON " + json.dumps(dict(k=k, V=N, Etp=a, setp=sa, Etm=b, setm=sb)))


if __name__ == "__main__":
    which = sys.argv[1]
    arg = float(sys.argv[2]) if len(sys.argv) > 2 else None
    t0 = time.time()
    out("command: python3 experiments.py " + " ".join(sys.argv[1:]))
    if which == "p2":
        exp_p2()
    elif which == "cycle":
        exp_cycle()
    elif which == "scale":
        exp_scale(arg)
    elif which == "const":
        exp_const(arg)
    elif which == "bdry":
        exp_bdry(arg)
    else:
        raise SystemExit("unknown command")
    out(f"total time {time.time() - t0:.1f}s")
    tag = "_".join(sys.argv[1:])
    with open(f"out_{tag}.txt", "w") as fh:
        fh.write("\n".join(LINES) + "\n")
