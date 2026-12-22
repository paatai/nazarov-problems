# Curated by Paata Ivanisvili
"""Static check of Lemma 5.4 for the tree function F of Section 5 (double precision, logarithmic scale).

g_j = G 2^{j/10}, m_j = mu 2^{3j/10}, L_j = f_{j-2}+m_j, f_j = f_{j-2}+L_j.
For random parameters lambda_v in [-0.01,0.01] the program evaluates, for every edge e of scale j >= 1,
 (a) sup |h| / (exp(-g_j x) + exp(-g_j (p_j-x)/2)) over a grid in the corridor of e;
 (b) sup |eta| / (1+|e^{4 omega}| cosh(r Im omega)) over a box, where F = q exp(zeta^2/2) (M_lambda(omega)+eta).
"""
import sys
import numpy as np
from scipy.special import wofz

rng = np.random.default_rng(1)


def logPhi(u):
    """log Phi(u) for Re u <= 0 (complex)."""
    return -np.log(2.0) - u * u / 2 + np.log(wofz(-1j * u / np.sqrt(2)))


class Tree:
    def __init__(self, n, G, mu, lam0=0.01):
        self.n = n
        self.g = np.array([G * 2 ** (j / 10) for j in range(n + 2)])
        f, L = [], []
        for j in range(n + 1):
            fm = f[j - 2] if j >= 2 else 0.0
            L.append(fm + mu * 2 ** (0.3 * j))
            f.append(fm + L[-1])
        self.L = np.array(L)
        self.f = np.array(f)
        self.l = self.L - self.g[:n + 1]
        self.p = self.L - 2 * self.g[:n + 1]
        self.D = np.cumsum(self.g[:n + 1] * self.l + 3 * self.g[:n + 1] ** 2)
        self.edges = []          # dict: scale, w, tau, logc, parent, sign, lam
        self._add(n, 0j, 1 + 0j, complex(-self.D[n]), None, 0, lam0)

    def _add(self, j, w, tau, logc, parent, sign, lam0):
        idx = len(self.edges)
        lam = rng.uniform(-lam0, lam0) if j >= 1 else 0.0
        self.edges.append(dict(j=j, w=w, tau=tau, logc=logc, parent=parent, sign=sign, lam=lam))
        if j >= 1:
            g, h, l, L = self.g[j], self.g[j - 1], self.l[j], self.L[j]
            for s in (1, -1):
                t2 = tau * (1j * s)
                w2 = w + tau * L
                ph = -1j * (w * np.conj(tau * L)).imag   # composition of magnetic translations
                c = g * l + 3 * g * g - 2j * s * g * h + s * lam
                self._add(j - 1, w2, t2, logc + c + ph, idx, s, lam0)

    def coord(self, e, z):
        return np.conj(e['tau']) * (z - e['w'])

    def base(self, e, z):
        j = e['j']
        ze = self.coord(e, z)
        b = e['logc'] + ze * ze / 2 + self.g[j] * ze + z * np.conj(e['w']) - abs(e['w']) ** 2 / 2
        return b + np.log(ze / self.p[j]) if j == self.n else b

    def log_terms(self, e, z):
        """list of (sign, log) for A_e(z)."""
        j = e['j']
        ze = self.coord(e, z)
        base = self.base(e, z)
        a, b = 3 * self.g[j + 1], self.l[j]
        x = ze.real
        if x >= b:
            return [(1, base + logPhi(b - ze)), (-1, base + logPhi(-a - ze))]
        if x <= -a:
            return [(1, base + logPhi(ze + a)), (-1, base + logPhi(ze - b))]
        return [(1, base), (-1, base + logPhi(ze - b)), (-1, base + logPhi(-a - ze))]

    def ratio(self, e, z):
        """F(z)/A_e^0(z)."""
        ref = self.base(e, z)
        tot = 0j
        for e2 in self.edges:
            for sg, lt in self.log_terms(e2, z):
                d = lt - ref
                if d.real > -60:
                    tot += sg * np.exp(d)
        return tot

    def z_of(self, e, ze):
        return e['w'] + e['tau'] * ze


def check(n, G, mu, X1=4.0, Y1=4.0, X2=6.0, npts=50):
    T = Tree(n, G, mu)
    r = 2 ** (-0.1)
    worst_a, worst_b = 0.0, 0.0
    seen = {}
    for e in T.edges:
        j = e['j']
        if j == 0:
            continue
        seen[j] = seen.get(j, 0) + 1
        if seen[j] > 6:          # at most six edges of every scale
            continue
        g, gp, l, p = T.g[j], T.g[j + 1], T.l[j], T.p[j]
        s = e['sign'] if e['sign'] else 1
        x0 = Y1 / gp if e['sign'] else X1 / g
        xs = np.unique(np.concatenate([np.linspace(x0, min(x0 + 4, l / 2), npts), np.linspace(x0, l / 2, npts)]))
        for x in xs:
            ys = np.linspace(-1, 2 * gp, 15) if e['sign'] else np.linspace(-4 / g, 4 / g, 9)
            for y in ys:
                h = T.ratio(e, T.z_of(e, complex(x, s * y))) - 1
                worst_a = max(worst_a, abs(h) / (np.exp(-g * x) + np.exp(-g * (p - x) / 2) + 1e-12))
        xs = np.unique(np.concatenate([np.linspace(l / 2, p - X1 / g, npts), np.linspace(p - 4, p - X1 / g, npts)]))
        for x in xs:
            for y in np.linspace(-1 / g, 1 / g, 5):
                h = T.ratio(e, T.z_of(e, complex(x, y))) - 1
                worst_a = max(worst_a, abs(h) / (np.exp(-g * x) + np.exp(-g * (p - x) / 2) + 1e-12))
        lam = e['lam']
        for a in np.linspace(-X1, X2, 21):
            for b in np.linspace(-Y1, Y1, 17):
                om = complex(a, b)
                ze = p + om / g
                M = np.exp(om) * (1 + 2 * np.exp(3 * om) * np.cos(r * om + 1j * lam))
                R = T.ratio(e, T.z_of(e, ze))
                if j == n:
                    R = R * (ze / p)
                worst_b = max(worst_b, abs(R * np.exp(om) - M) / (1 + abs(np.exp(4 * om)) * np.cosh(r * b)))
    return T, worst_a, worst_b


if __name__ == '__main__':
    print(" n   G    mu   sup|h|/(..)   sup|eta|/(..)   G^2 * the latter   lengths L_j")
    rows = [(2, 3, 24), (2, 6, 100), (2, 9, 150), (2, 13, 220), (2, 18, 320), (3, 9, 150), (4, 9, 150), (6, 9, 150)]
    for n, G, mu in rows:
        T, a, b = check(n, G, mu)
        print(f"{n:2d} {G:3d}  {mu:4d}  {a:10.3f}   {b:12.5f}   {b*G*G:12.3f}      ", np.round(T.L, 1), flush=True)
