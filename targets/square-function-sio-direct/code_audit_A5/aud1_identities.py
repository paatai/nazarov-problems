# Curated by Paata Ivanisvili
# Hostile audit A5, evidence only. Own implementation; formula numbers of constructor_A5.md.
# (1) (2.1), (2.2), (2.5) and the representation b_t = - int_1^infty lambda^(s-m) R_{lambda t} nu d lambda.
# (2) (2.3) and (2.4) with the constants computed from w, on random multiscale measures.
# (3) the trace inequality in the proof of Lemma 2, both sides computed.
import numpy as np
from numpy.polynomial.legendre import leggauss
print('Curated by Paata Ivanisvili')
rng = np.random.default_rng(5)
gx, gw = leggauss(400)
def f0(x): return np.where(x > 0, np.exp(-1 / np.maximum(x, 1e-9)), 0.0)
def phi(r): return f0(2 - r) / (f0(2 - r) + f0(r - 1))
class W:
    def __init__(self, m):
        self.m = m
        # integral of phi sigma^(m-1) from 1 to rho by Gauss quadrature on a fine table (antiderivative at Chebyshev-like nodes)
        self.tab = np.linspace(1, 2, 4001); h = self.tab[1] - self.tab[0]
        x5, w5 = leggauss(8)
        nodes = self.tab[:-1, None] + h * (x5 + 1) / 2
        self.cum = np.concatenate([[0], np.cumsum((phi(nodes) * nodes ** (m - 1) * w5 * h / 2).sum(1))]) + 1 / m
    def w(self, r):
        r = np.asarray(r, float); q = np.maximum(r, 1e-12)
        return np.where(q <= 1, 1 / self.m, np.interp(np.minimum(q, 2), self.tab, self.cum) * np.maximum(q, 1) ** (-self.m))
    def mrw(self, r): return self.m * self.w(r) - phi(np.asarray(r, float))
def avg(V, Y, M, x, t, s):
    u = Y - x; r = np.linalg.norm(u, axis=1); k = r > 0; o = np.zeros_like(u); o[k] = u[k] / r[k][:, None]
    W_ = t ** -s * (M * V.w(r / t)).sum(); X = t ** -s * np.einsum('i,ia,ib->ab', M * V.mrw(r / t) * k, o, o)
    b = t ** -s * ((M * V.w(r / t))[:, None] * u / t).sum(0)
    return W_, X, b
def R(Y, M, x, t, s):
    u = x - Y; r = np.linalg.norm(u, axis=1); return t ** (-s - 1) * ((M * phi(r / t))[:, None] * u).sum(0)
def multiscale(d, N):  # random cascade: clusters of clusters, unequal masses
    P = np.zeros((1, d)); m = np.ones(1)
    for lev in range(5):
        k = int(round(N ** .2)); Q = P[:, None, :] + rng.normal(size=(len(P), k, d)) * 3.0 ** (-lev) * rng.random(d)
        mm = m[:, None] * rng.random((len(P), k)) ** 2; P, m = Q.reshape(-1, d), mm.reshape(-1)
    return P, m / m.sum()
print('(1)  d    s    m    rel. error of (2.2) W    (2.2) b     representation of b_t    int|b|^2 dt/t / S^2 (<= 1)')
for d, s, m in [(1, .5, 6), (2, 1.5, 9), (3, 1.3, 9), (3, 2.7, 12), (4, 2.5, 14)]:
    V = W(m); Y, M = multiscale(d, 243); x = Y[7] + 1e-3; t = .7; e = 1e-4
    w0, X, b = avg(V, Y, M, x, t, s)
    dW = (avg(V, Y, M, x, t * np.exp(e), s)[0] - avg(V, Y, M, x, t * np.exp(-e), s)[0]) / (2 * e)
    Db = np.array([(avg(V, Y, M, x + e * v, t, s)[2] - avg(V, Y, M, x - e * v, t, s)[2]) / (2 * e) for v in np.eye(d)]).T
    # lambda = 1/v, v in (0,1): b = - int_0^1 v^(m-s-2) R_{t/v} dv
    v = (gx + 1) / 2; rep = -sum(gw[i] / 2 * v[i] ** (m - s - 2) * R(Y, M, x, t / v[i], s) for i in range(len(v)))
    lt = np.linspace(np.log(1e-5), np.log(1e4), 3000); h = lt[1] - lt[0]; tt = np.exp(lt)
    B2 = h * sum((avg(V, Y, M, Y[7], a, s)[2] ** 2).sum() for a in tt); S2 = h * sum((R(Y, M, Y[7], a, s) ** 2).sum() for a in tt)
    print('    %2d  %.1f  %3d      %.1e            %.1e          %.1e                 %.4f' % (d, s, m, abs(dW - (np.trace(X) - s * w0)) / w0,
          abs(Db + (w0 * np.eye(d) - X) / t).max() / (w0 / t), np.abs(rep - b).max() / np.abs(b).max(), B2 / S2))
print('(2)  largest quotient left side / right side in (2.4), first inequality, with C_m = sup_{|v|<=1} |D^2 g(u+v)|/(2 w(|u|)); and the bounds of (2.3)')
print('(3)  largest quotient  tr[(I-H_t)H_t\'(I-H_t)] / (4 (t/t\')^2 (m|b|^2+A)/W^2 + 2 C_m^2 int_{|h|<=t} |h|^2/t^2 dp + (1+m)^2 p(|h|>t))')
for d, s, m in [(2, 1.5, 9), (3, 1.3, 9), (3, 2.7, 12)]:
    V = W(m)
    # C_m by brute force along rays: |D^2 g| <= max over the entries of second differences
    e = 1e-3; r = np.linspace(0, 12, 2401); w = V.w(r)
    g1 = np.gradient(w, r); g2 = np.gradient(g1, r)
    D2 = np.sqrt(2) * (np.abs(g2) * r + 3 * np.abs(g1)) + 0          # |D^2(u w)| <= C(|w''| rho + |w'|), crude
    D2s = np.array([D2[max(0, i - 200):i + 201].max() for i in range(len(r))]); Cm = (D2s / (2 * w)).max()
    q24 = 0; q3 = 0; lo = 9; hi = 0
    for rep in range(12):
        Y, M = multiscale(d, 243)
        for x in Y[rng.integers(len(Y), size=4)]:
            for t in np.exp(rng.uniform(np.log(.05), np.log(8), 3)):
                w0, X, b = avg(V, Y, M, x, t, s); H = X / w0; h = Y - x; n = np.linalg.norm(h, axis=1); k = (n > 0) & (n <= t)
                if k.sum() == 0: continue
                bh = np.array([avg(V, Y, M, y, t, s)[2] for y in Y[k]]); oh = h[k] / n[k][:, None]
                lhs = np.linalg.norm(oh @ (np.eye(d) - H), axis=1)
                rhs = t / n[k] * (np.linalg.norm(b) + np.linalg.norm(bh, axis=1)) / w0 + Cm * n[k] / t
                q24 = max(q24, (lhs / rhs).max())
                for tp in t / np.array([2., 5., 20.]):
                    wp, Xp, _ = avg(V, Y, M, x, tp, s); Hp = Xp / wp
                    p = np.zeros(len(Y)); kk = n > 0; p[kk] = M[kk] * V.mrw(n[kk] / tp) * tp ** -s / wp
                    A = (np.linalg.norm(bh, axis=1) ** 2 * p[k]).sum()
                    L = np.trace((np.eye(d) - H) @ Hp @ (np.eye(d) - H))
                    Rr = 4 * (t / tp) ** 2 * (m * (b @ b) + A) / w0 ** 2 + 2 * Cm ** 2 * (np.minimum(1, n / t) ** 2 * p)[n <= t].sum() + (1 + m) ** 2 * p[n > t].sum()
                    q3 = max(q3, L / Rr); T = t; lo = min(lo, (w0 / wp) / (tp / T) ** s); hi = max(hi, (w0 / wp) / (T / tp) ** (m - s))
    print('    d=%d s=%.1f m=%2d  C_m=%8.1f   (2.4): %.3f    (3): %.4f    (2.3): min %.3f (>=1), max %.3f (<=1)' % (d, s, m, Cm, q24, q3, lo, hi))
