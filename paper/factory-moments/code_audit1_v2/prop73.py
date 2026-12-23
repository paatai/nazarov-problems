"""Checks for Proposition 7.3 (floating point; evidence only).

1. output probability of the algorithm = p^d sum_{k in S} k^{-beta} p (1-p)^{k-1}, and the exact alpha-th
   moment of T against the bound d^alpha + alpha (d+1)^{alpha-1} (d-1)!.
2. F(4t) = 4^alpha F(t) for F(t) = t^{d+1} int_U u^{-beta} e^{-tu} du, and G_n -> F for n = 4^l.
3. eta_n = min_{P in Pi_q} sup_{0<t<=1} |G_n(t) - P(t)| by linear programming, q = 1..5: positive limits.
Run: nice -n 10 python3 prop73.py
"""
import math
import numpy as np
from scipy.optimize import linprog
from scipy.special import gammainc, gamma

S_max = 4 ** 12


def S_blocks(nmax):
    i = 0
    while 4 ** i <= nmax:
        yield 4 ** i, min(2 * 4 ** i, nmax + 1)
        i += 1


def g(p, d, be, kmax=None):
    """g(p) for scalar 0<p<=1, summed over S up to 60/p"""
    if p == 1:
        return 1.0
    kmax = int(60 / p) + 5
    tot = 0.0
    for a, b in S_blocks(kmax):
        k = np.arange(a, b, dtype=float)
        tot += np.sum(k ** (-be) * np.exp((k - 1) * math.log1p(-p)))
    return p ** (d + 1) * tot


def moment(p, d, be, al):
    """exact E_p T^alpha, T = number of tosses of the algorithm before the mixing step"""
    m = np.arange(0, d, dtype=float)
    e = np.sum(((m + 1) ** al - m ** al) * p ** np.maximum(m, 0) if p > 0 else np.where(m == 0, 1.0, 0.0))
    # P(T>m) for m<d is p^m (all heads so far); for m = d+n it is p^d (1-p)^n (n+1)^(-beta)
    if p == 0:
        return 1.0
    n = np.arange(0, int(80 / p) + 10, dtype=float)
    tail = p ** d * np.exp(n * math.log1p(-p)) * (n + 1) ** (-be) if p < 1 else np.where(n == 0, 1.0, 0.0)
    return float(e + np.sum(((d + n + 1) ** al - (d + n) ** al) * tail))


for al in (1.0, 1.5, 2.0, 2.7, 3.0):
    d = int(math.floor(al)); be = al - d
    bound = d ** al + al * (d + 1) ** (al - 1) * math.factorial(d - 1)
    vals = [moment(p, d, be, al) for p in (0, 1e-4, 1e-3, 0.01, 0.05, 0.1, 0.3, 0.5, 0.8, 0.95, 1.0)]
    print('alpha=%.1f d=%d  max_p E_p T^alpha = %.4f  bound %.4f' % (al, d, max(vals), bound))
    assert max(vals) <= bound + 1e-9
    # Monte Carlo of the algorithm at p = 0.3
    rng = np.random.default_rng(1)
    p = 0.3; M = 200000; out = 0
    heads = (rng.random((M, d)) < p).all(axis=1)
    K = rng.geometric(p, size=M)
    U = rng.random(M)
    R = np.floor(U ** (-1 / be)) if be > 0 else np.full(M, np.inf)      # P(R>=k) = P(U <= k^-beta) = k^-beta
    lg = np.floor(np.log2(K)).astype(int)
    out = np.mean(heads & (K <= R) & (lg % 2 == 0))
    se = math.sqrt(out * (1 - out) / M) + 1e-12
    print('   P(output 1) at p=0.3: simulated %.5f +- %.5f, formula %.5f' % (out, se, g(p, d, be)))
    assert abs(out - g(p, d, be)) < 5 * se

    def F(t):
        tot = 0.0
        for i in range(-60, 14):
            a, b = 4.0 ** i, 2 * 4.0 ** i
            tot += (gammainc(1 - be, t * b) - gammainc(1 - be, t * a)) * gamma(1 - be) * t ** (be - 1)
        return t ** (d + 1) * tot
    for t in (0.1, 0.25, 0.7):
        assert abs(F(4 * t) / (4 ** al * F(t)) - 1) < 1e-9
    ts = np.concatenate([np.geomspace(0.02, 0.1, 15), np.linspace(0.12, 1, 45)])      # sup over a finite set: lower bounds for eta_n
    Gs = {l: np.array([4 ** (l * al) * g(t / 4 ** l, d, be) for t in ts]) for l in (3, 4, 6)}
    print('   max |G_n/F - 1| on the set, n=4^6: %.4f' % max(abs(Gs[6] / np.array([F(t) for t in ts]) - 1)), flush=True)
    for q in (1, 2, 3, 5):
        res = []
        for l in (3, 4, 6):
            G = Gs[l]
            A = np.vander(ts, q + 1, increasing=True)
            sol = linprog(np.r_[np.zeros(q + 1), 1], A_ub=np.block([[A, -np.ones((len(ts), 1))], [-A, -np.ones((len(ts), 1))]]),
                          b_ub=np.r_[G, -G], bounds=[(None, None)] * (q + 1) + [(0, None)], method='highs')
            res.append(sol.fun)
        FF = np.array([F(t) for t in ts])
        sol = linprog(np.r_[np.zeros(q + 1), 1], A_ub=np.block([[A, -np.ones((len(ts), 1))], [-A, -np.ones((len(ts), 1))]]),
                      b_ub=np.r_[FF, -FF], bounds=[(None, None)] * (q + 1) + [(0, None)], method='highs')
        print('   q=%d  eta_n for n=4^3,4^4,4^6: %.3e %.3e %.3e   limit function F: %.3e' % (q, *res, sol.fun))
        assert sol.fun > 0
