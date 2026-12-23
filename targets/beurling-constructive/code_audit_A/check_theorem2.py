# Curated by Paata Ivanisvili
"""Hostile audit A of N148: direct check of the constructions of Theorem 2 (floating point, evidence only).
(a) builds g (convolution of boxes) and f for several sequences lambda and both cases (Lambda=infinity, Lambda finite), and checks: total length of the
    boxes, count "exactly M(k) of the a_j satisfy a_j k>=e", tail bound (4.1) for n>=n_0-1 and in particular n=N-1, E_n(f)<=e^{-lambda_n}, size of f on
    pi/2<=|x|<=pi, ||f||=1.
(b) checks the lower bound S(infinity)>=log(2Y) and the interval version (set [-1,-cos d])."""
import numpy as np
from math import log, pi, e, ceil, exp, cos

KMAX = 6000


def build(lamf, n0, Lam):
    ns = np.arange(n0, 4_000_000)
    l = np.array([lamf(n) for n in range(n0, 20000)] + [0.0] * (ns.size - (20000 - n0)))
    tailn = ns[20000 - n0:]
    l[20000 - n0:] = lamf(tailn.astype(float))
    m = np.minimum(l, Lam)
    S = float(np.sum(np.minimum(m, ns) / ns.astype(float) ** 2))
    M = np.ceil(2 * m + 3 * np.log(ns)).astype(int)
    a = []
    for j in range(1, int(M[-1]) + 1):
        a.append(e / ns[np.searchsorted(M, j)])
    a = np.array(a)
    # neglected boxes: j > M(4e6)
    k = np.arange(1, KMAX + 1)
    logabs = np.zeros(KMAX)
    sgn = np.ones(KMAX)
    for aj in a:
        y = aj * k
        v = np.sin(y) / y
        logabs += np.log(np.abs(v) + 1e-320)
        sgn *= np.sign(v)
    ghat = sgn * np.exp(logabs) / (2 * pi)
    cnt_ok = all(int(np.sum(a * kk >= e - 1e-12)) == int(M[kk - n0]) for kk in range(n0, 3000, 37))
    return ns, l, m, S, a, ghat, logabs, cnt_ok


def report(name, lamf, n0, Lam):
    ns, l, m, S, a, ghat, logabs, cnt_ok = build(lamf, n0, Lam)
    k = np.arange(1, KMAX + 1)
    tail = np.concatenate([np.cumsum((2 * np.abs(ghat))[::-1])[::-1], [0.0]])       # tail[n] = sum_{|k|>n}
    r41 = max(tail[n] / (exp(-2 * m[n + 1 - n0]) / (2 * pi * n * n)) for n in range(n0 - 1, 3000) if tail[n] > 1e-290)
    idx = np.nonzero(l > Lam)[0]
    N = int(ns[idx[0]]) if idx.size else None
    gh = ghat.copy()
    if N is not None:
        gh[N - 1:] = 0.0                                                            # partial sum of degree N-1
    x = np.linspace(0, pi, 2001)
    f = np.full(x.size, 1 / (2 * pi))
    for kk in np.nonzero(np.abs(gh) > 1e-18)[0] + 1:
        f += 2 * gh[kk - 1] * np.cos(kk * x)
    nf = np.abs(f).max()
    out = np.abs(f[x >= pi / 2]).max() / nf
    t2 = np.concatenate([np.cumsum((2 * np.abs(gh))[::-1])[::-1], [0.0]]) / nf
    top = (N if N is not None else 3000)
    rE = max((t2[n] / exp(-l[n - n0]) for n in range(n0, min(top, 3000))), default=0.0)
    print(f"(a) {name}: n0={n0} Lambda={Lam:g} S={S:.4f} sum a_j={a.sum():.4f} (<=pi/2) count ok={cnt_ok}  max ratio in (4.1)={r41:.3g}  N={N}"
          f"  max E_n bound/e^-lambda_n={rE:.3g}  sup_(|x|>=pi/2)|f|={out:.2e} (target {exp(-Lam):.2e}; rounding level 1e-16)  ||g||={nf:.3f} (>=1/pi)")


inf = float("inf")
report("lambda=5", lambda n: 5.0 + 0 * n, 75, inf)
report("lambda=n^.5", lambda n: np.maximum(5.0, n ** 0.5), 567, inf)
report("lambda=n^.5, finite Lambda", lambda n: np.maximum(5.0, n ** 0.5), 567, 30.0)
report("lambda jumps to infinity at n=400", lambda n: np.where(np.asarray(n) < 400, 5.0, inf), 120, 12.0)
report("N=n0 (lambda=inf from the start)", lambda n: inf + 0 * n, 200, 9.0)

for d in (1 / 13, 1e-2, 1e-5, 1e-20, 1e-100):
    Y = log(1 / d)
    for j in (1, 3, 50):
        n = np.arange(j, int(2 * j * Y) + 1)
        s = float(np.sum(1 / n))
        assert s >= log(2 * Y) >= log(Y)
    if d > 1e-7:
        d1 = 1 - cos(d)
        assert d1 >= d * d / 3
    assert log(2 * Y) >= (log(2) / log(3)) * log(log(3 / d**2)) if d > 1e-150 else True
print("(b) S(infinity)>=log(2Y) and the interval version: ok")
