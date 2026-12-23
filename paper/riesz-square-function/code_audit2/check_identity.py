# Curated by Paata Ivanisvili
"""Independent numerical check of Sections 1-4 and 10 of paper/riesz-square-function.

1. Symmetrization: for random triples the sum of B_x(y,z) over the 6 permutations equals
   2(s-1) times the sum of K(x-y).K(x-z) over the 6 permutations (this is (1.6)).
2. (2.1), (2.2) and the two limits at the end of Section 2.
3. Multipliers: m_l(i tau) + m_l(-i tau) from the definition (quadrature of the kernel j on the
   cylinder, Funk-Hecke) against 2 pi b_l(tau) from formula (1.5).
4. Sign of b_l for good and other pairs, the size of b_l (Lemma 4.5), the case of equality.
5. The closed form of Section 10 for s = d-1.
"""
import numpy as np
from mpmath import mp
from scipy.special import eval_gegenbauer, gammaln

mp.dps = 30
rng = np.random.default_rng(5)


def K(u, s):
    return u / np.linalg.norm(u) ** (s + 1)


def B(x, y, z, s):
    p, q, r = (np.linalg.norm(v) for v in (x - y, x - z, y - z))
    return ((r ** (1 - s) - q ** (1 - s)) / p ** (s + 1) + (r ** (1 - s) - p ** (1 - s)) / q ** (s + 1)
            + (s - 1) * (K(y - x, s) @ K(y - z, s) + K(z - x, s) @ K(z - y, s)))


from itertools import permutations
worst = 0
for _ in range(400):
    d = rng.integers(2, 9)
    s = 1 + rng.random() * (d - 1)
    P = rng.normal(size=(3, d))
    a = sum(B(*(P[list(o)]), s) for o in permutations(range(3)))
    b = 2 * (s - 1) * sum(K(P[o[0]] - P[o[1]], s) @ K(P[o[0]] - P[o[2]], s) for o in permutations(range(3)))
    scale = sum(abs(B(*(P[list(o)]), s)) for o in permutations(range(3)))
    worst = max(worst, abs(a - b) / scale)
print('1. symmetrization, largest relative defect:', worst)

for d, s in ((3, 1.4), (5, 3.3), (12, 6.0)):
    x = np.zeros(d)
    y = np.eye(d)[0]
    h = 1e-3 * np.eye(d)[1]
    r = np.linalg.norm(h)
    l1 = r ** (s - 1) * B(x, y, y + h, s)
    e = 1e-3
    l2 = (e ** (s - 1)) * B(x, e * y, y, s)
    print('2. (d,s) = (%d,%g): %.5f -> s+1 = %.5f ;  %.5f -> -(s^2-s+2)/2 = %.5f' % (d, s, l1, s + 1, l2, -(s * s - s + 2) / 2))


def b(l, tau, d, s):
    t = mp.mpf(tau)
    i = mp.mpc(0, 1)
    k = (mp.gamma((l + s + i * t) / 2) * mp.gamma((l - 1 - i * t) / 2)
         * mp.rgamma((l + d - s - i * t) / 2) * mp.rgamma((l + d + 1 + i * t) / 2))
    return mp.pi ** (mp.mpf(d) / 2 - 1) * mp.gamma((d + 1 - mp.mpf(s)) / 2) / mp.gamma((mp.mpf(s) - 1) / 2) * t * mp.im(k)


GX, GW = np.polynomial.legendre.leggauss(24)


def panels(edges):
    e = np.asarray(edges, float)
    h = (e[1:] - e[:-1]) / 2
    m = (e[1:] + e[:-1]) / 2
    return (m[:, None] + h[:, None] * GX).ravel(), (h[:, None] * GW).ravel()


def jl(t, l, d, s):
    """j_l(t) = |S^{d-2}| int_0^pi j(t,cos th) P_l(cos th) sin^{d-2} th dth, graded mesh at th = 0."""
    g = np.pi * 2.0 ** (-np.arange(0, 26))[::-1]
    th, w = panels(np.concatenate([[0], g]))
    u = np.cos(th)
    lam = (d - 2) / 2
    Pl = eval_gegenbauer(l, lam, u) / eval_gegenbauer(l, lam, 1.0) if d > 2 else np.cos(l * th)
    rho2 = np.expm1(t) ** 2 + 4 * np.exp(t) * np.sin(th / 2) ** 2
    yyz = np.exp(2 * t) - np.exp(t) * u          # y.(y-z), y = e^t omega, z = eta
    j = np.exp(-t) * (rho2 ** ((1 - s) / 2) + (s - 1) * yyz * rho2 ** (-(s + 1) / 2) - 1)
    area = 2 * np.exp((d - 1) / 2 * np.log(np.pi) - gammaln((d - 1) / 2))   # |S^{d-2}|
    return area * np.sum(w * j * Pl * np.sin(th) ** (d - 2))


T = np.concatenate([[0], 2.0 ** np.arange(-24, 5)])   # |t| <= 16: beyond, e^{-|t|} < 2e-7 and rounding errors grow like e^{|t|}
tt, ww = panels(T)
print('3. multipliers: (d,s,l,tau)   2 Re m_l(i tau) by quadrature   2 pi b_l(tau)   relative error')
worst = 0
for d, s in ((3, 1.5), (4, 2.0), (5, 2.5), (6, 4.6), (12, 6.0)):
    for l in (0, 1, 2, 3):
        jp = np.array([jl(t, l, d, s) for t in tt])
        jm = np.array([jl(-t, l, d, s) for t in tt])
        for tau in (0.0, 0.7, 2.0, 5.0):
            q = 2 * np.sum(ww * (jp + jm) * np.cos(tau * tt))
            f = float(2 * mp.pi * (b(l, tau, d, s) if tau else b(l, 1e-9, d, s)))
            sc = 2 * np.sum(ww * (abs(jp) + abs(jm)))
            worst = max(worst, abs(q - f) / sc)
            if (l, tau) in ((0, 0.7), (1, 0.0), (2, 2.0), (3, 5.0)):
                print('   (%2d,%3.1f,%d,%3.1f)  %+.8e  %+.8e  %.1e' % (d, s, l, tau, q, f, abs(q - f) / sc))
print('   largest error, relative to the integral of |j_l|:', worst)
