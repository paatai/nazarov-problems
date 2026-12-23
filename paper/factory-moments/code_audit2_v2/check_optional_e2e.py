"""Paper audit 2, version 2: end-to-end test of the sandwiches in the proof of the local sufficient condition
(optional.diff, theorem (a)), for q = 1 (QI_n = B_n), alpha = 1/2, kappa = 1/2.

e_n(f;y) is computed by linear programming on a grid; Phi_n, g_n, h_n are built by the formulas of the proof, with the
smallest constant C_Q for which the two conclusions of Lemma 2.10 hold numerically. Checked: g_n <= f <= h_n and the
coefficientwise consistency for n -> 2n; printed: sum_n n^alpha (h_n-g_n)(p) against sum_m m^alpha e_m^kappa(f;p)."""
import numpy as np
from scipy.optimize import linprog
from scipy.special import gammaln

alpha, q, kap = .5, 1, .5
sig = (2 * alpha - kap) / 4; ck = max(1, 4 * kap / (1 - 2 ** -sig)); th = (1 - 2 ** -sig) / 2
ang = lambda x: np.arcsin(np.sqrt(x)); D = lambda n, x: np.maximum(np.sqrt(x * (1 - x) / n), 1 / n)
lch = lambda n, k: gammaln(n + 1) - gammaln(k + 1) - gammaln(n - k + 1)


def psi(t):
    o = np.zeros_like(t); m = np.abs(t) < 1; o[m] = np.exp(1 - 1 / (1 - t[m] ** 2)); return o


def bumps(x): return .5 + .2 * sum(4. ** (-alpha * j) * psi(2. ** j * (x - .5 - 2 ** (-j / 2) / 4)) for j in range(3, 9))
def logcusp(x): t = np.abs(x - .5); return .5 + .3 * t ** (2 * alpha) / (1 + np.log(1 / np.maximum(t, 1e-300))) ** 2


def elevate(c):
    n = len(c) - 1; o = np.empty(2 * n + 1)
    for k in range(2 * n + 1):
        j = np.arange(max(0, k - n), min(k, n) + 1); o[k] = np.dot(np.exp(lch(k, j) + lch(2 * n - k, n - j) - lch(2 * n, n)), c[j])
    return o


def ev(c, y):
    n = len(c) - 1; j = np.arange(n + 1)
    with np.errstate(divide='ignore', invalid='ignore'):
        A = np.exp(lch(n, j)[None] + j[None] * np.log(y)[:, None] + (n - j)[None] * np.log1p(-y)[:, None])
    A[y == 0] = (j == 0); A[y == 1] = (j == n)
    return A @ c


N, top = 64, 12
for name, f in (('bumps', bumps), ('cusp with logarithm', logcusp)):
    G = np.unique(np.r_[np.arange(2 * N + 1) / (2 * N), .5 + np.linspace(-.02, .12, 141)])
    Z = np.unique(np.r_[np.linspace(0, 1, 401), .5 + np.linspace(-.1, .15, 1501), .5 + np.r_[-1, 1][:, None].dot(np.geomspace(1e-6, .1, 60)[None]).ravel()])
    fz, e, dist = f(Z), {}, np.abs(ang(G)[:, None] - ang(G)[None])
    for l in range(top + 1):
        n = 2 ** l; row = []
        for y in G:
            w = (1 + np.abs(Z - y) / D(n, y)) ** -(2. * q + 2); keep = w > 1e-9 * w.max(); z, W = (Z[keep] - y) / D(n, y), w[keep]
            A = np.c_[W, W * z]; s = linprog([0, 0, 1], A_ub=np.vstack([np.c_[A, -np.ones(len(z))], np.c_[-A, -np.ones(len(z))]]),
                                            b_ub=1e3 * np.r_[W * fz[keep], -W * fz[keep]], bounds=[(None, None)] * 2 + [(0, None)], method='highs')
            row.append(s.x[2] / 1e3)
        e[n] = np.array(row)

    def Phi(n): return sum((m / n) ** sig * np.max(e[m][None] * (1 + np.sqrt(n) * dist / ck) ** -kap, axis=1) for m in e if m >= n)
    at = lambda v, n: v[np.searchsorted(G, np.arange(n + 1) / n - 1e-12)]
    ns = [2 ** l for l in range(0, 7)]; CQ = 0
    for n in ns:
        CQ = max(CQ, np.max(np.abs(ev(f(np.arange(n + 1) / n), G) - f(G)) / (e[n] + 1e-9)))
        x = np.arange(2 * n + 1) / (2 * n); CQ = max(CQ, np.max(np.abs(f(x) - elevate(f(np.arange(n + 1) / n))) / (at(e[n], 2 * n) + 1e-9)))
    Dp = CQ / th; P = {n: Phi(n) for n in ns + [2 * N]}; s1 = s2 = np.inf; mom = 0
    for n in ns:
        x = np.arange(n + 1) / n; h = f(x) + Dp * at(P[n], n); g = f(x) - Dp * at(P[n], n)
        s1 = min(s1, (ev(h, G) - f(G)).min(), (f(G) - ev(g, G)).min()); mom = mom + n ** alpha * ev(h - g, G)
        if 2 * n in ns:
            x = np.arange(2 * n + 1) / (2 * n); h2 = f(x) + Dp * at(P[2 * n], 2 * n); g2 = f(x) - Dp * at(P[2 * n], 2 * n)
            s2 = min(s2, (elevate(h) - h2).min(), (g2 - elevate(g)).min())
    S = sum(m ** alpha * np.max(e[m][None] * (1 + np.sqrt(m) * dist) ** -kap, axis=1) for m in e)
    assert s1 >= -1e-7 and s2 >= -1e-7
    print(f'{name}: C_Q(num)={CQ:.2f}, D={Dp:.1f}, min (S1) {s1:.2e}, min (S2) {s2:.2e}; sup_p sum_m m^a e_m^kappa = {S.max():.3f};'
          f' sup_p [sum_(n<=64) n^a (h_n-g_n)(p) / sum_m m^a e_m^kappa(p)] = {np.max(mom / S):.0f} <= 2 D M c^kappa/(1-2^-sigma) with c^kappa/(1-2^-sigma) = {ck ** kap / (1 - 2 ** -sig):.0f}', flush=True)
