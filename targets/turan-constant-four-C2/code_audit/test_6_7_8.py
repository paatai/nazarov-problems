# Curated by Paata Ivanisvili
# Hostile audit: Lemma 6.1 (theta_i, partial sums, D^T), Lemma 7.1 (Wronskian), Proposition 8.1 (one removal step with a continuous density w on E).
import numpy as np
from mpmath import mp, mpf, mpc, matrix, det, exp, polyval, diff
rng = np.random.default_rng(5); mp.dps = 40
# ---- Lemma 6.1
worst = 9; wsum = 0; wD = 9; wrange = 0; neg = 0
for _ in range(300):
    K = int(rng.integers(1, 7)); c = np.sort(rng.random(2 * K)) * rng.choice([1, 3]); a, b = c[::2], c[1::2]; e = np.sum(b - a) / 2
    if (np.diff(c) < 1e-3).any(): continue
    pa, pb = np.poly(a), np.poly(b); x = np.concatenate([np.linspace(-6, 6, 1601), [-200, -50, 50, 200]]); x.sort(); T = []
    for y in x: r = np.roots((1 - y) * pa + (1 + y) * pb); T.append(np.sort(r.real)); neg = max(neg, abs(r.imag).max() / (1 + abs(r).max()))
    T = np.array(T); Ph = np.prod((T[..., None] - b) / (T[..., None] - a), axis=-1); dl = np.sum(1 / (T[..., None] - b) - 1 / (T[..., None] - a), axis=-1)
    dG = 2 * Ph * dl / (1 - Ph) ** 2; th = 1 / (e * dG); wsum = max(wsum, abs(th.sum(1) - 1).max()); assert th.min() > 0
    Sr = np.cumsum(th[:, ::-1], axis=1); worst = min(worst, np.diff(Sr, axis=0).min())
    # D with values in [0,1] and D(t)+a t nondecreasing: saw-tooth with jumps up, slope -a
    A = 10 ** rng.uniform(-1, 1.5); ph = rng.random(); D = lambda t: 1 - np.mod(A * t + ph, 1.); DT = np.sum(th * D(T), axis=1)
    wD = min(wD, np.diff(DT + A * e * x).min()); wrange = max(wrange, DT.max() - 1, -DT.min())
print("Lemma 6.1: imaginary parts %.1e, |sum theta-1| <= %.1e, min increment of the partial sums %.1e, min increment of D^T+aex %.1e, D^T outside [0,1] by %.1e" % (neg, wsum, worst, wD, max(0, wrange)))
# ---- Lemma 7.1: r=3 clusters, W e^{-i sum w z} is a polynomial of degree <= n-r: test by (n-r+1)-th finite differences; and replacement of p_1 by the sum
mx = 0; mr = 0
for _ in range(20):
    k = rng.integers(1, 5, 3); P = [[mpc(*rng.normal(size=2)) for _ in range(q)] for q in k]; w = [mpf(float(v)) for v in rng.normal(size=3) * 5]
    def ders(P1, w1, z):  # p, p', p'' of P e^{iwz}
        p0 = polyval(P1, z); d = len(P1) - 1; P2 = [c * (d - i) for i, c in enumerate(P1[:-1])] or [mpf(0)]; d2 = len(P2) - 1; P3 = [c * (d2 - i) for i, c in enumerate(P2[:-1])] or [mpf(0)]
        E = exp(1j * w1 * z); return [p0 * E, (polyval(P2, z) + 1j * w1 * p0) * E, (polyval(P3, z) + 2j * w1 * polyval(P2, z) - w1 ** 2 * p0) * E]
    def W(z, rep=False):
        C = [ders(P[i], w[i], z) for i in range(3)]
        if rep: C[0] = [C[0][j] + C[1][j] + C[2][j] for j in range(3)]
        return det(matrix(C)) * exp(-1j * sum(w) * z)
    d = int(sum(k)) - 3; v = [W(mpf(j) / 3) for j in range(d + 2)]; big = max(abs(q) for q in v); mr = max(mr, abs(W(mpf(1) / 7) - W(mpf(1) / 7, True)) / big)
    for _ in range(d + 1): v = [v[i + 1] - v[i] for i in range(len(v) - 1)]
    mx = max(mx, abs(v[0]) / big)
print("Lemma 7.1: relative (n-r+1)-th difference %.1e, change under replacement %.1e" % (float(mx), float(mr)))
# ---- Proposition 8.1: E = [.2,.3] u [.45,.5] u [.7,1], densities w; gain of one step for large S/m
E = [(.2, .3), (.45, .5), (.7, 1.)]; t = np.concatenate([a + (b - a) * (np.arange(int(4e5 * (b - a))) + .5) / int(4e5 * (b - a)) for a, b in E]); out = {}
for wn, wf in (("constant", lambda t: 1 + 0 * t), ("(1-t)^2", lambda t: (1 - t) ** 2), ("exp(8t)", lambda t: np.exp(8 * t))):
    ww = wf(t); ww = ww / ww.sum()
    for r in (30, 300, 3000):
        mxd = -9
        for _ in range(60):
            m = int(rng.integers(1, 7)); x = np.concatenate([[0, 1], rng.random(m - 1) if rng.random() < .5 else rng.integers(0, 2, m - 1) + .01 * rng.normal(size=m - 1)]); x = (x - x.min()) / (x.max() - x.min()); L = (x - .5) * r * m
            c = (rng.normal(size=m + 1) + 1j * rng.normal(size=m + 1)) * (1 if rng.random() < .6 else 10 ** rng.uniform(-2, 2, m + 1)); S = r * m
            q0 = c.sum(); dq0 = (1j * L * c).sum(); lam = max((S / 2, -S / 2), key=lambda s: abs(dq0 / q0 - 1j * s)); EE = np.exp(1j * np.outer(t[::7], L)); q = EE @ c; q1 = EE @ (1j * (L - lam) * c); W7 = ww[::7] / ww[::7].sum()
            mxd = max(mxd, (np.log(abs(q0)) - W7 @ np.log(abs(q))) - (np.log(abs(dq0 - 1j * lam * q0)) - W7 @ np.log(abs(q1))))
        out[wn, r] = mxd
print("Proposition 8.1: largest D(q)-D(q_1) - log 2:", {k: round(float(v - np.log(2)), 4) for k, v in out.items()})
