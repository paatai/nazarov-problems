# Curated by Paata Ivanisvili
"""Numerical check (evidence only) of Theorem 1 of constructor_A.md: for m(M) = max_{mu(T)=M} e^{2M} cost_mu(K)^2,
m'(M) = 2 e^{2M} max|v|^2 at the maximizer.  Central differences of the maxima found by search() against the formula;
and the integrated form log m(M) = 2 int_0^M U(t) dt, U = max|v|^2/cost^2, by the trapezoidal rule on a grid of masses."""
import numpy as np, warnings
from maxi import search, stats, local, solve
warnings.filterwarnings('ignore')
rng = np.random.default_rng(17)
def best(K, M, prev, r=12, reps=3):
    """best value over several independent searches; starts also from lifts of the current best to periodic measures of the smaller heads"""
    b = None
    for s in range(reps):
        x, _ = search(K, M, rng, prev, nrand=r)
        if b is None or x[0] > b[0]: b = x
    return b
def improve(K, xs, bs):
    """continue every maximizer to the neighbouring masses and keep the best (both directions, twice)"""
    for _ in range(2):
        for i in list(range(len(xs))) + list(range(len(xs) - 1, -1, -1)):
            for j in (i - 1, i + 1):
                if 0 <= j < len(xs):
                    c, t, m = local(bs[xs[j]][1], bs[xs[j]][2] * xs[i] / bs[xs[j]][2].sum(), K, xs[i])
                    if c > bs[xs[i]][0]: bs[xs[i]] = (c, t, m, solve(t, m, K))
    return bs
for K in ([2, 3], [2, 3, 5], [1, 4, 6]):
    M, h = 1.0, 0.02; xs = [M - h, M, M + h]; bs = {x: best(K, x, []) for x in xs}; bs = improve(K, xs, bs)
    m = lambda x: np.exp(2 * x) * bs[x][0]; U = stats(K, M, bs[M])[0]; V2 = U * bs[M][0]
    print('K=%s M=%g: (m(M+h)-m(M-h))/2h = %.5f, 2 e^{2M} max|v|^2 = %.5f' % (K, M, (m(M + h) - m(M - h)) / (2 * h), 2 * np.exp(2 * M) * V2), flush=True)
    # integrated form on [0, 1]
    ts = [float(t) for t in np.linspace(0, 1, 21)[1:]]; bt = {t: best(K, t, [], 6, 2) for t in ts}; bt = improve(K, ts, bt)
    ts = [0.0] + ts; us = [1.0] + [stats(K, t, bt[t])[0] for t in ts[1:]]; logm = [2 * t + np.log(bt[t][0]) for t in ts[1:]]
    I = np.trapezoid(us, ts) if hasattr(np, 'trapezoid') else np.trapz(us, ts)
    print('   log m(1) = %.5f, 2 int_0^1 U dt (trapezoid, 20 steps) = %.5f' % (logm[-1], 2 * I), flush=True)
print('done')
