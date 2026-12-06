"""Validation of lpdyn.py.
(1) p-mean vs 50-digit mpmath bisection on psi'(y) (random inputs, clusters, duplicates, p in [1.1,100]).
(2) graphs of max degree 2: trajectories identical for all p (same seed).
(3) exact E tau on tiny graphs by evolving the full state distribution (independent p-mean via
    scipy brentq on psi'), vs Monte Carlo.
(4) grouped star simulator vs generic CSR simulator.
"""
import sys, time, json
import numpy as np
import mpmath as mp
from scipy.optimize import brentq
import lpdyn as L

out = {}


def ref_pmean(a, w, p):
    mp.mp.dps = 50
    a = [mp.mpf(float(x)) for x in a]
    w = [mp.mpf(float(x)) for x in w]
    lo, hi = min(a), max(a)
    if hi == lo:
        return float(lo)
    P = mp.mpf(p)

    def g(y):
        s = mp.mpf(0)
        for ai, wi in zip(a, w):
            d = y - ai
            if d > 0:
                s += wi * d ** (P - 1)
            elif d < 0:
                s -= wi * (-d) ** (P - 1)
        return s
    x0, x1 = lo, hi
    for _ in range(170):
        xm = (x0 + x1) / 2
        if g(xm) > 0:
            x1 = xm
        else:
            x0 = xm
    return float((x0 + x1) / 2)


def test_pmean():
    rng = np.random.default_rng(1)
    worst = 0.0
    worst_abs_tiny = 0.0
    ntest = 0
    for p in [1.1, 1.3, 1.5, 1.9, 2.0, 2.1, 2.5, 3.0, 4.0, 7.0, 10.0, 21.7, 35.5, 100.0]:
        for trial in range(25):
            k = int(rng.integers(3, 40))
            kind = trial % 5
            if kind == 0:
                v = rng.random(k)
            elif kind == 1:        # one outlier, rest equal (star centre situation)
                v = np.zeros(k); v[0] = 1.0
            elif kind == 2:        # two clusters with duplicates
                v = np.where(rng.random(k) < 0.3, 0.7, 0.1) + 1e-9 * rng.integers(0, 3, k)
            elif kind == 3:        # tiny range (scale invariance / underflow)
                v = 0.3 + 1e-9 * rng.random(k)
            else:                  # heavy-tailed
                v = rng.random(k) ** 8
            w = rng.integers(1, 5, k).astype(float) if trial % 2 else np.ones(k)
            y = L.wpmean(v.copy(), w.copy(), k, p, -1.0)
            y2 = L.wpmean(v.copy(), w.copy(), k, p, float(v[0]))   # guess-independence
            yr = ref_pmean(v, w, p)
            rngv = v.max() - v.min()
            ntest += 1
            if kind == 3:   # range 1e-9 at level 0.3: limited by double rounding of v - lo
                worst_abs_tiny = max(worst_abs_tiny, abs(y - yr), abs(y2 - yr))
            else:
                worst = max(worst, abs(y - yr) / rngv, abs(y2 - yr) / rngv)
    out["pmean_tests"] = ntest
    out["pmean_worst_rel_err_(err/range)"] = worst
    out["pmean_worst_abs_err_tiny_range"] = worst_abs_tiny
    print("pmean: tests", ntest, "worst error/range", worst, "| tiny-range worst abs err", worst_abs_tiny)
    # closed form: one value 1, k-1 zeros -> 1/(1+(k-1)^{1/(p-1)})
    errs = []
    for p in [1.5, 3.0, 10.0, 35.5]:
        for k in [3, 10, 1000, 100001]:
            v = np.zeros(k); v[0] = 1.0
            y = L.wpmean(v, np.ones(k), k, p, -1.0)
            errs.append(abs(y - 1.0 / (1.0 + (k - 1) ** (1.0 / (p - 1.0)))))
    out["pmean_closed_form_err"] = max(errs)
    print("closed form one-outlier max abs err", max(errs))


def test_deg2():
    ok = True
    for (n, e) in [L.path(30), L.cycle(31)]:
        ip, ix = L.graph(n, e)
        f0 = np.zeros(n); f0[: n // 2] = 1.0; f0[3] = 0.37
        res = [L.run_trajectory(ip, ix, f0, p, 20000, 7)[0] for p in [1.5, 2.0, 3.0, 10.0]]
        for r in res[1:]:
            ok &= bool(np.array_equal(r, res[0]))
        taus = [L.mc(ip, ix, f0, p, 0.25, 64, 100) for p in [1.5, 2.0, 3.0, 10.0]]
        for t in taus[1:]:
            ok &= bool(np.array_equal(t, taus[0]))
    out["deg2_p_independent"] = ok
    print("max-degree-2 trajectories and taus identical across p:", ok)


def pm_ref_fast(vals, p):
    vals = np.asarray(vals, float)
    lo, hi = vals.min(), vals.max()
    if hi == lo:
        return lo
    if len(vals) == 2:
        return 0.5 * (vals[0] + vals[1])
    if p == 2.0:
        return vals.mean()

    def g(y):
        d = y - vals
        return np.sum(np.sign(d) * np.abs(d) ** (p - 1))
    return brentq(g, lo, hi, xtol=1e-15, rtol=4e-16, maxiter=500)


def rows_pmean(A, p):
    """vectorised p-mean of each row of A by 200-step bisection on psi' (independent of lpdyn)."""
    lo = A.min(1)
    hi = A.max(1)
    if A.shape[1] == 1:
        return A[:, 0].copy()
    if p == 2.0:
        return A.mean(1)
    a = lo.copy()
    b = hi.copy()
    for _ in range(200):
        m = 0.5 * (a + b)
        d = m[:, None] - A
        g = np.sum(np.sign(d) * np.abs(d) ** (p - 1.0), 1)
        pos = g > 0
        b = np.where(pos, m, b)
        a = np.where(pos, a, m)
    return np.where(hi > lo, 0.5 * (a + b), lo)


def exact_truncated(n, edges, f0, p, eps, T):
    """exact P(tau > t), t = 0..T, by evolving the law of f_t over all update sequences
    (identical states merged); returns (survival list, E[min(tau, T+1)])."""
    nbrs = [[] for _ in range(n)]
    for a, b in edges:
        nbrs[a].append(b); nbrs[b].append(a)
    S = f0[None, :].astype(float)
    P = np.array([1.0])
    surv = []
    for t in range(T + 1):
        osc = S.max(1) - S.min(1)
        alive = osc > eps * (1.0 + L.EPS_REL_TIE)
        S, P = S[alive], P[alive]
        surv.append(float(P.sum()))
        if t == T or S.shape[0] == 0:
            break
        newS = []
        for v in range(n):
            G = S.copy()
            G[:, v] = rows_pmean(S[:, nbrs[v]], p)
            newS.append(G)
        S = np.concatenate(newS)
        P = np.tile(P / n, n)
        key = np.round(S, 12)
        _, inv = np.unique(key, axis=0, return_inverse=True)
        inv = inv.ravel()
        Pm = np.bincount(inv, weights=P)
        first = np.zeros(Pm.size, np.int64)
        first[inv[::-1]] = np.arange(inv.size)[::-1]
        S, P = S[first], Pm
    surv += [0.0] * (T + 1 - len(surv))
    return surv, float(np.sum(surv))


def test_tau_logic():
    """tau from run_once (O(1) max/min tracking) == first t with brute-force osc <= eps."""
    rng = np.random.default_rng(5)
    ok = True
    count = 0
    for trial in range(60):
        n0, e = L.erdos_renyi_giant(40, 3.0, rng)
        ip, ix = L.graph(n0, e)
        f0 = rng.random(n0) ** 3
        p = [1.5, 2.0, 3.0, 10.0][trial % 4]
        eps = [0.25, 0.1, 0.02][trial % 3]
        tau = L.run_once(ip, ix, f0, p, eps, np.int64(10 ** 7), 1000 + trial)
        _, osc = L.run_trajectory(ip, ix, f0, p, int(tau) + 5, 1000 + trial)
        first = int(np.argmax(osc <= eps * (1.0 + L.EPS_REL_TIE)))
        ok &= (first == tau)
        count += 1
    out["tau_logic_exact_match"] = dict(ok=bool(ok), trials=count)
    print("tau logic matches brute-force oscillation on", count, "random runs:", ok)


def test_exact():
    cases = []
    # star K_{1,3}, outlier leaf at 1
    n, e = L.star(3)
    f0 = np.zeros(n); f0[1] = 1.0
    cases.append(("K13_outlier", n, e, f0))
    # path P4 two clusters
    n, e = L.path(4)
    f0 = np.array([1.0, 1.0, 0.0, 0.0])
    cases.append(("P4_halves", n, e, f0))
    # K4 minus an edge (diamond), one vertex at 1
    n = 4
    e = [(0, 1), (0, 2), (1, 2), (1, 3), (2, 3)]
    f0 = np.array([1.0, 0.0, 0.0, 0.0])
    cases.append(("diamond_deg2vertex", n, e, f0))
    # double star with 1+1 leaves = P4; use star K_{1,4} with two outliers
    n, e = L.star(4)
    f0 = np.zeros(n); f0[1] = 1.0; f0[2] = 0.6
    cases.append(("K14_two", n, e, f0))
    res = []
    for name, n, e, f0 in cases:
        ip, ix = L.graph(n, e)
        T = 9 if n == 4 else 8
        for p in [2.0, 3.0, 1.5, 10.0]:
            for eps in [0.25, 0.1]:
                t0 = time.time()
                surv, ex = exact_truncated(n, e, f0, p, eps, T)
                t = np.minimum(L.mc(ip, ix, f0, p, eps, 1_000_000, 10_000_000 * (1 + len(res))), T + 1)
                m, s = L.summary(t)
                z = (m - ex) / s
                res.append(dict(case=name, p=p, eps=eps, T=T, exact_E_min_tau_T1=ex, P_tau_gt_T=surv[-1],
                                mc_mean=m, mc_se=s, z=z))
                print(f"{name:20s} p={p:4.1f} eps={eps:4.2f} T={T} exact E[min(tau,T+1)]={ex:.5f} "
                      f"P(tau>T)={surv[-1]:.4f} MC={m:.5f}+-{s:.5f} z={z:+.2f}  [{time.time()-t0:.1f}s]")
    out["exact_vs_mc"] = res


def test_star_grouped():
    res = []
    for nl in [50, 400]:
        n, e = L.star(nl)
        ip, ix = L.graph(n, e)
        f0 = np.zeros(n); f0[1] = 1.0
        for p in [2.0, 3.0, 10.0]:
            for eps in [0.25, 0.05]:
                base = 10 ** 9 + 10 ** 6 * len(res)
                tg = L.mc(ip, ix, f0, p, eps, 100000, base)
                ts = L.star_many(nl, 0.0, np.array([0.0, 1.0]), np.array([nl - 1, 1], np.int64), p, eps,
                                 np.int64(2_000_000_000), np.arange(base + 500000, base + 600000, dtype=np.int64))
                mg, sg = L.summary(tg)
                ms, ss = L.summary(ts)
                z = (mg - ms) / np.hypot(sg, ss)
                res.append(dict(nleaves=nl, p=p, eps=eps, generic=mg, generic_se=sg, grouped=ms,
                                grouped_se=ss, z=z))
                print(f"star nl={nl} p={p} eps={eps}: generic {mg:.1f}+-{sg:.1f}  grouped {ms:.1f}+-{ss:.1f}  z={z:+.2f}")
    out["star_grouped_vs_generic"] = res


if __name__ == "__main__":
    which = sys.argv[1:] or ["pmean", "deg2", "tau", "star", "exact"]
    if "tau" in which:
        test_tau_logic()
    if "pmean" in which:
        test_pmean()
    if "deg2" in which:
        test_deg2()
    if "star" in which:
        test_star_grouped()
    if "exact" in which:
        test_exact()
    with open("results/validate_" + "_".join(which) + ".json", "w") as fh:
        json.dump(out, fh, indent=1)
