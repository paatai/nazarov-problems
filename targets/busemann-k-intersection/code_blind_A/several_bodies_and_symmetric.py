"""(i)  C2 for several zonal bodies with a common axis, different k_i;  (ii) C4;  (iii) C6 for diagonal O(N)-invariant bodies
(functions on the disc: s=|y|^2-|z|^2, t=2 y.z), including the case k not dividing n = 2N;  (iv) C3.
Curated by Paata Ivanisvili.  Evidence only."""
import numpy as np
from scipy.special import eval_jacobi, roots_jacobi
from zonal import Zonal

rng = np.random.default_rng(7)


def random_positive(Z, k, edge=True):
    """h>0 and T_k h>0 with T_k h near the edge of positivity"""
    t = Z.mult(k)
    m = rng.integers(2, 7)
    c = np.zeros(len(Z.js))
    c[1:m] = rng.normal(size=m - 1) / np.sqrt(np.abs(t[1:m]))
    p = c @ Z.G; q = (t * c) @ Z.G
    s = rng.uniform(0.5, 0.999) / max(-p.min(), -q.min())
    return 1 + s * p, 1 + s * q


print("(i) C2: max over 2000 random triples of  int prod T_{k_i}h_i / prod ||h_i||_{n/(n-k_i)}  minus 1 (must be <0)")
for n, ks in ((4, (1, 1, 2)), (5, (1, 2, 2)), (6, (1, 2, 3)), (7, (2, 2, 3)), (7, (1, 1, 5)), (9, (2, 3, 4)), (8, (1, 2, 2, 3))):
    Z = Zonal(n, ks[0], J=20, M=120)
    best = -9
    for _ in range(2000):
        prod = 1.0; den = 1.0
        for k in ks:
            h, g = random_positive(Z, k)
            prod = prod * g; den *= Z.lp(h, n / (n - k))
        best = max(best, (Z.w @ prod) / den - 1)
    # ellipsoid check: K_i dilates of one ellipsoid of revolution, a = 1.7
    a = 1.7; prod = 1.0; den = 1.0
    for k in ks:
        Zb = Zonal(n, k, J=60, M=200) if k == ks[0] else Zb
        h = (1 + (a * a - 1) * Zb.x ** 2) ** (-(n - k) / 2)
        prod = prod * Zb.apply(h, k); den *= Zb.lp(h, n / (n - k))
    print(n, ks, "%.2e" % best, " common ellipsoid: %.1e" % ((Zb.w @ prod) / den - 1))

print("(ii) C4: max over random h of int (T_k h)^j rho_E^{n-jk} / (||h||^j ||rho_E||_n^{n-jk}) - 1, E ellipsoid of revolution")
for n, k, j in ((5, 2, 2), (7, 2, 2), (7, 2, 3), (7, 3, 2), (11, 4, 2)):
    Z = Zonal(n, k, J=20, M=120)
    best = -9
    for _ in range(1500):
        h, g = random_positive(Z, k)
        b = np.exp(rng.normal() * 0.7)
        rE = (1 + (b * b - 1) * Z.x ** 2) ** -0.5
        best = max(best, (Z.w @ (g ** j * rE ** (n - j * k))) / (Z.lp(h, n / (n - k)) ** j * Z.lp(rE, n) ** (n - j * k)) - 1)
    Z2 = Zonal(n, k, J=60, M=200)
    b = 1.6
    rE = (1 + (b * b - 1) * Z2.x ** 2) ** -0.5
    h = (1 + (b ** -2 - 1) * Z2.x ** 2) ** (-(n - k) / 2)     # polar ellipsoid
    g = Z2.apply(h)
    pol = (Z2.w @ (g ** j * rE ** (n - j * k))) / (Z2.lp(h, n / (n - k)) ** j * Z2.lp(rE, n) ** (n - j * k)) - 1
    print((n, k, j), "%.2e" % best, " K = polar of E: %.1e" % pol)


class Disc:
    """even diagonal-O(N)-invariant functions on S^{2N-1} as functions on the unit disc with weight (1-r^2)^{(N-3)/2}"""
    def __init__(self, N, k, I=14, Mr=40, Mp=64):
        self.N, self.k, self.n = N, k, 2 * N
        al = (N - 3) / 2
        u, w = roots_jacobi(Mr, al, 0)     # u = 2 r^2 - 1
        r = np.sqrt((1 + u) / 2)
        ph = 2 * np.pi * np.arange(Mp) / Mp
        R, P = np.meshgrid(r, ph, indexing="ij")
        self.W = (np.outer(w, np.ones(Mp)) / (w.sum() * Mp)).ravel()
        self.s, self.t = (R * np.cos(P)).ravel(), (R * np.sin(P)).ravel()
        B, deg = [], []
        for i in range(I + 1):
            for m in range(-i, i + 1, 2):
                am = abs(m)
                f = R ** am * eval_jacobi((i - am) // 2, al, am, 2 * R ** 2 - 1) * (np.cos(am * P) if m >= 0 else np.sin(am * P))
                B.append(f.ravel()); deg.append(i)
        self.B = np.array(B); self.deg = np.array(deg)
        self.n2 = (self.B ** 2) @ self.W
        t = [1.0]
        for i in range(I):
            t.append(-t[-1] * (2 * i + k) / (2 * i + self.n - k))
        self.mult = np.array(t)[self.deg]

    def T(self, h):
        return (self.mult * ((self.B * self.W) @ h / self.n2)) @ self.B

    def lp(self, f, p):
        return (self.W @ np.abs(f) ** p) ** (1 / p)


print("(iii) C6: diagonal O(N)-invariant bodies: max ratio-1 over 3000 random bodies with I_k K existing; ellipsoid check")
for N, k in ((3, 2), (4, 3), (5, 2), (5, 3), (5, 4), (6, 5), (7, 5)):
    D = Disc(N, k)
    n = 2 * N
    best = -9; cnt = 0
    for _ in range(3000):
        mdeg = rng.integers(1, 5)
        c = np.where((D.deg > 0) & (D.deg <= mdeg), rng.normal(size=len(D.deg)), 0) / np.sqrt(np.abs(D.mult))
        p = c @ D.B; q = (D.mult * c) @ D.B
        s = rng.uniform(0.3, 0.999) / max(-p.min(), -q.min())
        h = 1 + s * p; g = 1 + s * q
        best = max(best, D.lp(g, n / k) / D.lp(h, n / (n - k)) - 1); cnt += 1
    e = 1 + 0.3 * D.s + 0.25 * D.t
    h = e ** (-(n - k) / 2)
    print((n, k), "k|n" if n % k == 0 else "k does not divide n", cnt, "%.2e" % best, " ellipsoid: %.1e" % (D.lp(D.T(h), n / k) / D.lp(h, n / (n - k)) - 1))
