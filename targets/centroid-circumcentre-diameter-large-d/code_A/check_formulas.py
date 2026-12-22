# Curated by Paata Ivanisvili
# Sanity checks for constructor_A.md (evidence only; no proof uses this file).
# (1) the pointwise formula (4.6): sum_J lam_j <grad phi_j, p_j - x>, phi_j = u h (l_j+A)^2, h = H(b), at random data,
#     against numerical derivatives;  (2) the elementary properties (4.5) of H;
# (3) the summed inequality and E u + E b >= 2A - (small) on the bodies of Theorem 1(a), by exact sampling;
# (4) N <= delta I for random contact configurations;  (5) table: lower bounds against c_d/2.
import numpy as np
from mpmath import mp, mpf, quad, sqrt

rng = np.random.default_rng(121)


def H(b, A):
    return np.maximum(2 * A - b, 0) / (b * b + A * A)


def dH(b, A):
    return np.where(b < 2 * A, (b * b - 4 * A * b - A * A) / (b * b + A * A)**2, 0.0)


worst = 0.0
for _ in range(300):
    d, k = 9, 6
    p = rng.normal(size=(k, d)); p /= np.linalg.norm(p, axis=1)[:, None]
    lam = rng.dirichlet(np.ones(k)); g = 0.3 * rng.normal(size=d) / np.sqrt(d); x = 0.5 * rng.normal(size=d) / np.sqrt(d)
    J = rng.random(k) < 0.7; J[0] = True
    A = 0.2 * rng.uniform(.5, 2)
    l = lambda x: p @ (x - g)
    a = lambda x: (lam[J] * l(x)[J]**2).sum()
    phi = lambda x, j: (1 - x @ x) / 2 * H(np.sqrt(a(x)), A) * (l(x)[j] + A)**2
    s = 1e-6
    num = sum(lam[j] * (phi(x + s * (p[j] - x), j) - phi(x - s * (p[j] - x), j)) / (2 * s) for j in range(k) if J[j])
    L, c, u, b = l(x), p @ g, (1 - x @ x) / 2, np.sqrt(a(x))
    NJ = (p[J].T * lam[J]) @ p[J]
    beta = (p - g) @ (NJ @ (x - g)) / b
    W = (lam[J] * (L[J] + A)**2).sum()
    form = H(b, A) * ((1 - 2 * u) * W - (lam * (c + L) * (L + A)**2)[J].sum()) + 2 * u * H(b, A) * (lam * (L + A) * (1 - c - L))[J].sum() \
        + u * dH(b, A) * (lam * (L + A)**2 * (beta - b))[J].sum()
    if abs(b - 2 * A) > 1e-3:
        worst = max(worst, abs(num - form) / (1 + abs(form)))
print("(1) largest relative deviation of (4.6) from numerical derivatives: %.1e" % worst)
t = np.linspace(0, 2.5, 200001)
print("(2) with A=1: max b H = %.4f, max A H = %.4f, max (2/A) b^2 H = %.6f, max |H'|(b^2+A^2) = %.4f" % (
    (t * H(t, 1)).max(), H(t, 1).max(), (2 * t * t * H(t, 1)).max(), (np.abs(dH(t, 1)) * (t * t + 1)).max()))

print("(3) bodies of Theorem 1(a), k = d/2: value (with standard error) of E sum lam_j(<grad phi_j,p_j-x> - d phi_j)/A, must be <= 0;")
print("    then d(E u), d(E b), d*tau.  The radial variable is integrated by quadrature, xi is sampled.")
gx, gw = np.polynomial.legendre.leggauss(40)
for d in (40, 160, 640):
    k = d // 2; N = d - k + 1; A = 2 / (d + 2); delta = 1 / (k - 1)
    # r = sqrt(1-|xi|^2) U^(1/N), U uniform; U = exp(-s), s = -log(1-v), split at s = 1, 4, 30 for accuracy
    S, SW = [], []
    for lo, hi in ((0, 1), (1, 4), (4, 30)):
        x_ = lo + (hi - lo) * (gx + 1) / 2
        S.append(x_); SW.append(gw * (hi - lo) / 2 * np.exp(-x_))
    S, SW = np.concatenate(S), np.concatenate(SW)
    rows = []
    for _ in range(60):
        e = rng.exponential(size=(2000, k)); be = e / e.sum(1, keepdims=True)
        t = k / (k - 1) * be - 1 / (k - 1)
        xi2 = (t * t).sum(1) * (k - 1) / k
        wt = (1 - xi2)**(N / 2)
        b = np.sqrt((t * t).mean(1)); h = H(b, A); W = ((t + A)**2).mean(1)
        P1 = (t * (t + A)**2).mean(1); P2 = ((t + A) * (1 - t)).mean(1)
        P3 = ((t + A)**2 * (t / (k - 1) / b[:, None] - b[:, None])).mean(1)
        r = np.sqrt(1 - xi2)[:, None] * np.exp(-S / N)[None, :]
        u = (1 - xi2[:, None] - r * r) / 2
        Eu, Er, Er2 = (u * SW).sum(1), (r * SW).sum(1), (r * r * SW).sum(1)
        val = h * ((1 - 2 * Eu) * W - P1) + 2 * Eu * h * P2 + Eu * dH(b, A) * P3 - d * Eu * h * W
        rows.append([wt.sum(), (wt * val).sum(), (wt * Eu).sum(), (wt * b).sum(), (wt * Er).sum(), (wt * (xi2 + Er2)).sum()])
    rows = np.array(rows); M = rows.sum(0) / rows[:, 0].sum()
    se = (rows[:, 1] / rows[:, 0]).std() / np.sqrt(len(rows))
    tau = M[2] + (M[5] - M[4]**2) / 2 + delta / 2
    print("   d=%4d: %+.5f (%.5f)   %.4f   %.4f   %.4f" % (d, M[1] / A, se / A, d * M[2], d * M[3], d * tau))

w = 0.0
for _ in range(200):
    n, k = 6, int(rng.integers(8, 20))
    p = rng.normal(size=(k, n)); p /= np.linalg.norm(p, axis=1)[:, None]
    from scipy.optimize import linprog
    r = linprog(rng.random(k), A_eq=np.vstack([p.T, np.ones(k)]), b_eq=np.append(np.zeros(n), 1.0), bounds=[(0, 1)] * k)
    if r.status:
        continue
    lam = r.x; q = p[lam > 1e-9]; lam = lam[lam > 1e-9]
    delta = -(q @ q.T).min()
    w = max(w, np.linalg.eigvalsh((q.T * lam) @ q).max() / delta)
print("(4) max of ||N||/delta over random configurations: %.4f (must be <= 1)" % w)

mp.dps = 20


def c_d(d):
    f = lambda y: quad(lambda s: (s - y) * s**(d - 2) * sqrt(1 - s * s), [(d + 1) * y / d, 1]) - ((d + 1) * y / d)**d / ((d - 1) * d * (d + 1))
    lo, hi = mpf(d - 2) / (d + 1), mpf(d) / (d + 1) - mpf(10)**-9
    for _ in range(45):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if f(mid) > 0 else (lo, mid)
    return float(lo)


print("(5)  d   c_d/2     (d-2)/(2(d-1))   max_k in Thm 1(a)    (d-1)/((d+3) sqrt 2)")
for d in (4, 5, 6, 7, 8, 9, 10, 11, 12, 20):
    v = max((np.sqrt((k - 1) / (2 * (k + 1))) * (d - k + 1) / (d - k + 2), k) for k in range(2, d))
    print("    %2d  %.5f   %.5f          %.5f (k=%d)   %.5f" % (d, c_d(d) / 2, (d - 2) / (2 * (d - 1)), v[0], v[1], (d - 1) / (d + 3) / np.sqrt(2)))
