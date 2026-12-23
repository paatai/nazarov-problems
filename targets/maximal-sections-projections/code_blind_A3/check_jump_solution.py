"""Claim 3, Section 2.2: the solution with jumps, for even d (k = (d-2)/2 integer), by an ordinary differential equation.
F(s) = s^(k-1/2) m(sqrt s), F^(k) = c g / sqrt s, c = c_d Gamma(k)/2; (g-m)^2 = What + m^2 + N(g,g), where
m^2+N(g,g) is computed from the jet of F: c g^2/sqrt s = D^k[s^(k-1/2)(what+m^2)].
The variance V = Var g(St) is then recomputed by an independent quadrature.  Evidence only."""
import numpy as np
from math import gamma, comb, lgamma, exp
from numpy.polynomial import polynomial as Po


def run(d, sigma, T, S0, w_switch, n=12000):
    k = (d - 2) // 2
    cd = 1 / (gamma(.5) * gamma(k) / (2 * gamma(k + .5)))
    c = cd * gamma(k) / 2
    ej = [exp(lgamma(j + .5) + lgamma(k + .5) - lgamma(.5) - lgamma(j + k + .5)) for j in range(400)]
    W = lambda s: sum(s ** j / ej[j] for j in range(400))
    s = np.linspace(sigma ** 2, T ** 2, n + 1); h = s[1] - s[0]
    # target: What = W 1_{x>sigma} (its transform differs from (1-S^2)^(-1) by the part of [0,sigma), here not corrected)
    Wh = W(s)
    ff = lambda a, j: float(np.prod([a - i for i in range(j)])) if j else 1.0
    edges = np.linspace(sigma, T, w_switch + 1)
    F = np.zeros(k)                                     # F, F', ..., F^(k-1) at the current s
    g = np.zeros(n + 1); m = np.zeros(n + 1); br = np.zeros(n + 1)
    a = .5 - k                                          # m^2 s^(k-1/2) = s^(1/2-k) F^2

    def rhs(si, Fv, sg, Whi):
        mm = Fv[0] * si ** (.5 - k)
        # D^k[s^a F^2] without the terms that contain F^(k): multilinear Leibniz
        tot = 0.0
        F2 = [sum(comb(q, i) * Fv[i] * Fv[q - i] for i in range(q + 1) if i < k and q - i < k) for q in range(k + 1)]
        for q in range(k + 1):
            tot += comb(k, q) * ff(a, k - q) * si ** (a - k + q) * F2[q]
        # c g^2/sqrt s = c What/sqrt s + tot + 2 s^a F * c g/sqrt s
        Q = tot * np.sqrt(si) / c
        disc = Whi + Q + mm * mm
        gg = mm + sg * np.sqrt(max(disc, 0))
        d_ = np.empty(k); d_[:-1] = Fv[1:]; d_[-1] = c * gg / np.sqrt(si)
        return d_, gg, mm, disc
    for i in range(n + 1):
        x = np.sqrt(s[i] + 0.0 * h)
        j = min(int((np.sqrt(s[i] + h / 2 if i < n else s[i]) - sigma) / (edges[1] - edges[0])), w_switch - 1)
        sg = 1 if j % 2 == 0 else -1
        k1, g[i], m[i], br[i] = rhs(s[i], F, sg, Wh[i])
        if i < n:
            wm = .5 * (Wh[i] + Wh[i + 1])
            k2 = rhs(s[i] + h / 2, F + h / 2 * k1, sg, wm)[0]
            k3 = rhs(s[i] + h / 2, F + h / 2 * k2, sg, wm)[0]
            k4 = rhs(s[i] + h, F + h * k3, sg, Wh[i + 1])[0]
            F = F + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
    # independent quadrature of Var g(St)
    X = np.sqrt(s); out = []
    for S in np.linspace(S0, T * .999, 9):
        i = np.searchsorted(X, S) - 1; S = X[i]; x = X[:i + 1]; wgt = cd / S * (1 - (x / S) ** 2) ** (k - 1)
        tr = lambda f: np.sum((f[1:] + f[:-1]) / 2 * np.diff(x))
        m1, m2, w1 = tr(wgt * g[:i + 1]), tr(wgt * g[:i + 1] ** 2), tr(wgt * Wh[:i + 1])
        out.append((S, m2 - m1 * m1, w1))
    err = max(abs(v - w) for _, v, w in out)
    return br.min(), np.abs(m).max(), err, [(round(S, 3), round(v, 4), round(w, 4)) for S, v, w in out[::4]]


for d in (8, 10, 12, 16):
    for w in (1, 4, 12, 40):
        b, mm, err, o = run(d, .1, .95, .2, w)
        print(f"d={d:2d} {w:3d} sign intervals: min of the bracket (g-Ag)^2 = {b:8.4f}, sup|Ag| = {mm:7.3f}, |Var - target| <= {err:.1e}")

print("refinement of the grid (is the difference an error of the trapezoidal rule at the jumps?)")
for d, w in ((8, 12), (16, 4)):
    print(f"d={d:2d} {w:3d} sign intervals: |Var - target| for n = 12000, 24000, 48000:", *(f"{run(d, .1, .95, .2, w, n)[2]:.1e}" for n in (12000, 24000, 48000)))
