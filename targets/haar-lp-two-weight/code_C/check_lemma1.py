"""Numerical check (evidence only) of Lemma 1 of constructor_C.md, interval by interval.

For a depth-n dyadic step pair (v, w) on [0,1) and every dyadic R (level < n):
  Q*(R) = {Q strictly inside R : exists integer i with m(Q) <= 2^i < Lambda_Q},  m(Q) = max_{Q < J <= R} Lambda_J,
  LHS_a(R)  = sum_{Q in Q*(R)} eta_Q^a v(Q),
  I(R)      = int_R (M_R v)^{p'} w,            M_R v(x) = max_{x in Q <= R} <v>_Q,
  class sums S_k(R) = sum_{Q in Q*_k(R)} eta_Q^{1/(p-1)} v(Q),  Q*_k = {C_R 2^{-k-1} < eta_Q <= C_R 2^{-k}},
  C_R = max_{Q <= R} eta_Q.
Lemma 1 (steps 4-5): S_k(R) <= 2/(1-2^{-p'}) I(R) for every k;
Lemma 1 (final):     LHS_a(R) <= 2/((1-2^{-p'})(1-2^{-(a-1/(p-1))})) C_R^{a-1/(p-1)} I(R) for a > 1/(p-1).
Prints the maximal ratios LHS/RHS over R (must be <= 1).
Usage: python3 check_lemma1.py
"""
import glob
import re
import sys
import numpy as np

sys.path.insert(0, "/workspace/targets/haar-lp-two-weight/code_B")
from conds import averages  # noqa: E402
from search import build  # noqa: E402


def lemma1_ratios(v, w, p, avals):
    pp = p / (p - 1)
    X, Y = averages(v), averages(w)
    n = len(X) - 1
    worst_class = 0.0
    worst = {a: 0.0 for a in avals}
    for l0 in range(n):
        for i0 in range(2 ** l0):
            levels = []  # per level k: arrays over the 2^k subintervals of R at depth l0+k
            lam_par = np.array([X[l0][i0] * Y[l0][i0]])
            m_par = np.array([-np.inf])
            Mx_par = np.array([X[l0][i0]])
            for k in range(1, n - l0 + 1):
                sl = slice(i0 << k, (i0 + 1) << k)
                Xk, Yk = X[l0 + k][sl], Y[l0 + k][sl]
                par = np.arange(2 ** k) // 2
                m = np.maximum(m_par[par], lam_par[par])
                lam = Xk * Yk
                inQ = np.ceil(np.log2(m)) < np.log2(lam)
                eta = Xk * Yk ** (p - 1)
                vQ = Xk * 2.0 ** (-(l0 + k))
                Mx = np.maximum(Mx_par[par], Xk)
                levels.append((inQ, eta, vQ))
                lam_par, m_par, Mx_par = lam, m, Mx
            # Mx_par now holds M_R v on the leaves (finest level n)
            wleaf = w[i0 << (n - l0):(i0 + 1) << (n - l0)]
            IR = float(np.sum(Mx_par ** pp * wleaf)) * 2.0 ** (-n)
            CR = max(float(np.max(X[l0 + k][i0 << k:(i0 + 1) << k] * Y[l0 + k][i0 << k:(i0 + 1) << k] ** (p - 1)))
                     for k in range(0, n - l0 + 1))
            etas = np.concatenate([lv[1][lv[0]] for lv in levels]) if levels else np.zeros(0)
            vqs = np.concatenate([lv[2][lv[0]] for lv in levels]) if levels else np.zeros(0)
            if etas.size == 0 or IR <= 0:
                continue
            cls = np.floor(np.log2(CR / etas)).astype(int)
            cls = np.maximum(cls, 0)
            Sk = np.bincount(cls, weights=etas ** (1 / (p - 1)) * vqs)
            worst_class = max(worst_class, float(np.max(Sk)) / (2 / (1 - 2 ** (-pp)) * IR))
            for a in avals:
                lhs = float(np.sum(etas ** a * vqs))
                d = a - 1 / (p - 1)
                rhs = 2 / ((1 - 2 ** (-pp)) * (1 - 2 ** (-d))) * CR ** d * IR
                worst[a] = max(worst[a], lhs / rhs)
    return worst_class, worst


def random_pair(n, rng, c=0.98, corr=0.0, scale=1.0):
    th = scale * rng.standard_normal((2, 2 ** n - 1))
    if corr:
        th[1] = corr * th[0] + np.sqrt(1 - corr ** 2) * th[1]
    v, w = build(th, n)
    return v, w


if __name__ == "__main__":
    rng = np.random.default_rng(7)
    for p in (2.5, 3.0, 4.0, 6.0):
        avals = (1 / (p - 1) + 0.05, 0.5 * (1 / (p - 1) + 2 / (p - 2)), 2 / (p - 2))
        wc, wa = 0.0, {a: 0.0 for a in avals}
        for trial in range(40):
            n = 8 + trial % 3
            corr = (-0.9, 0.0, 0.9, -0.5)[trial % 4]
            scale = (0.5, 1.0, 2.0, 3.0)[(trial // 4) % 4]
            v, w = random_pair(n, rng, corr=corr, scale=scale)
            c, d = lemma1_ratios(v, w, p, avals)
            wc = max(wc, c)
            for a in avals:
                wa[a] = max(wa[a], d[a])
        print(f"random cascades p={p}: max class ratio {wc:.4f}; max final ratios "
              + " ".join(f"a={a:.3f}:{wa[a]:.4f}" for a in avals), flush=True)
    files = sorted(glob.glob("/tmp/cb_n004/*.npy"))
    by_p = {}
    for f in files:
        mm = re.search(r"_p([\d.]+)_n(\d+)_", f)
        if not mm:
            continue
        p, n = float(mm.group(1)), int(mm.group(2))
        try:
            v, w = build(np.load(f), n)
        except Exception:
            continue
        avals = (1 / (p - 1) + 0.05, 0.5 * (1 / (p - 1) + 2 / (p - 2)), 2 / (p - 2))
        c, d = lemma1_ratios(v, w, p, avals)
        r = by_p.setdefault(p, [0.0, [0.0, 0.0, 0.0], 0])
        r[0] = max(r[0], c)
        r[1] = [max(r[1][j], d[a]) for j, a in enumerate(avals)]
        r[2] += 1
    for p, r in sorted(by_p.items()):
        print(f"saved extremizers p={p} ({r[2]} files): max class ratio {r[0]:.4f}; max final ratios "
              + " ".join(f"{x:.4f}" for x in r[1]), flush=True)
