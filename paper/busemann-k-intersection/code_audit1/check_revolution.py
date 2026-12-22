# Curated by Paata Ivanisvili
"""Independent check of Theorem 1 and of the negative answer for k > n/2 on bodies of revolution.

No Fourier analysis is used.  Let e be the axis and t = theta.e.  If H is a k-dimensional subspace and cos(phi) is the
length of the projection of e to H, then theta.e = cos(phi) * (theta.u) on S(H) and = sin(phi) * (theta.v) on S(H^perp).
For rho_K^{n-k} = sum f_i t^{2i} and rho_L^k = sum h_i t^{2i} the definition |L cap H| = |K cap H^perp| for ALL H reads
     kappa_k sum_i h_i M(k,i) s^i = kappa_{n-k} sum_i f_i M(n-k,i) (1-s)^i ,   s = cos(phi)^2 in [0,1],
where M(d,i) is the mean of t^{2i} over S^{d-1}, M(d,i) = (1/2)_i/(d/2)_i.  This is solved exactly for h.
The body L = I_kK exists iff h > 0 on [-1,1].
"""
import numpy as np
from math import lgamma, pi, exp, comb
from scipy.optimize import minimize

rng = np.random.default_rng(20261221)
kap = lambda d: exp(0.5 * d * np.log(pi) - lgamma(d / 2 + 1))


def M(d, i):
    r = 1.0
    for j in range(i):
        r *= (0.5 + j) / (d / 2 + j)
    return r


def kbody(f, n, k):
    """coefficients h of rho_L^k from the coefficients f of rho_K^{n-k}"""
    m = len(f)
    g = np.zeros(m)
    for j in range(m):
        for i in range(j + 1):
            g[i] += f[j] * M(n - k, j) * comb(j, i) * (-1) ** i
    return np.array([kap(n - k) / kap(k) * g[i] / M(k, i) for i in range(m)])


def quad(n, q=400):
    """nodes t and weights of the marginal of sigma on S^{n-1}: Gauss rule in the angle"""
    x, w = np.polynomial.legendre.leggauss(q)
    a = 0.5 * pi * (x + 1) / 1.0
    w = w * np.sin(a) ** (n - 2)
    return np.cos(a), w / w.sum()


def ratio(f, n, k, t, w):
    """|I_kK| / |I_kB_K| ; None if K or L is not a star body"""
    h = kbody(f, n, k)
    F = np.polynomial.polynomial.polyval(t * t, f)
    Hh = np.polynomial.polynomial.polyval(t * t, h)
    if F.min() <= 1e-9 or Hh.min() <= 1e-9:
        return None
    num = np.sum(w * Hh ** (n / k))
    R = np.sum(w * F ** (n / (n - k))) ** ((n - k) / n)
    return num / (kap(n - k) / kap(k) * R) ** (n / k)


def ellipsoid_test(n, k, a=0.4):
    """rho_E^{n-k} = (1+a t^2)^{-(n-k)/2} (series): the ratio must be 1"""
    f, c = [], 1.0
    for i in range(60):
        f.append(c)
        c *= -a * ((n - k) / 2 + i) / (i + 1)
    t, w = quad(n)
    return ratio(np.array(f), n, k, t, w)


def random_search(n, k, deg, trials):
    t, w = quad(n, 120)
    lo, hi, cnt = np.inf, -np.inf, 0
    for _ in range(trials):
        f = np.zeros(deg + 1)
        f[0] = 1
        f[1:] = rng.normal(size=deg) * 10 ** rng.uniform(-1.5, 1.2) / (1 + np.arange(deg))
        r = ratio(f, n, k, t, w)
        if r is not None:
            cnt += 1
            lo, hi = min(lo, r), max(hi, r)
    return cnt, lo, hi


def optimise(n, k, deg, sign, starts=12):
    """try to push the ratio above 1 (sign=+1) or below 1 (sign=-1), after removing the ellipsoid direction"""
    t, w = quad(n, 120)
    best = -np.inf
    for _ in range(starts):
        def obj(x):
            r = ratio(np.concatenate([[1.0], x]), n, k, t, w)
            return 1e3 if r is None else -sign * np.log(r)
        x0 = rng.normal(size=deg) * 0.3 / (1 + np.arange(deg))
        while ratio(np.concatenate([[1.0], x0]), n, k, t, w) is None:
            x0 *= 0.5
        s = minimize(obj, x0, method="Nelder-Mead", options=dict(maxiter=4000, xatol=1e-9, fatol=1e-13))
        best = max(best, -s.fun)
    return best


if __name__ == "__main__":
    print("ellipsoids (must be 1):", [float(round(ellipsoid_test(n, k), 12)) for n, k in [(3, 1), (3, 2), (4, 3), (5, 2), (6, 2), (8, 3), (9, 3)]])
    print("\nk < n/2, k | n: max of the ratio over random bodies must be <= 1")
    for n, k in [(3, 1), (4, 1), (5, 1), (6, 1), (6, 2), (8, 2), (10, 2), (9, 3), (12, 3), (12, 4), (15, 5), (16, 4), (20, 5)]:
        c, lo, hi = random_search(n, k, 5, 20000)
        print(f"  (n,k)=({n},{k}): {c:6d} bodies, min {lo:.6f}, max {hi:.9f}")
    print("\nk > n/2, n-k | n: min of the ratio must be >= 1 (Theorem 1(b); negative answer to Question 3)")
    for n, k in [(3, 2), (4, 3), (5, 4), (6, 5), (6, 4), (8, 6), (9, 6), (12, 9), (12, 8)]:
        c, lo, hi = random_search(n, k, 5, 20000)
        print(f"  (n,k)=({n},{k}): {c:6d} bodies, min {lo:.9f}, max {hi:.6f}")
    print("\nk = n/2: the ratio must be 1")
    for n, k in [(4, 2), (6, 3), (8, 4), (10, 5)]:
        c, lo, hi = random_search(n, k, 5, 5000)
        print(f"  (n,k)=({n},{k}): {c:6d} bodies, max |ratio-1| = {max(abs(lo - 1), abs(hi - 1)):.1e}")
    print("\nk < n/2, k does not divide n (open cases): max over random bodies")
    for n, k in [(5, 2), (7, 2), (7, 3), (8, 3), (9, 2), (9, 4), (10, 3), (10, 4), (11, 5)]:
        c, lo, hi = random_search(n, k, 5, 20000)
        print(f"  (n,k)=({n},{k}): {c:6d} bodies, min {lo:.6f}, max {hi:.9f}")
    print("\nk > n/2, n-k does not divide n: min over random bodies (Yaskin's local theorem predicts > 1 near the ball)")
    for n, k in [(5, 3), (7, 5), (7, 4), (8, 5), (10, 7)]:
        c, lo, hi = random_search(n, k, 5, 20000)
        print(f"  (n,k)=({n},{k}): {c:6d} bodies, min {lo:.9f}, max {hi:.6f}")
    print("\noptimisation: sup log(ratio) for k<n/2 (0 expected), sup -log(ratio) for k>n/2 (0 expected)")
    for n, k, s in [(3, 1, 1), (6, 2, 1), (9, 3, 1), (5, 2, 1), (7, 3, 1), (8, 3, 1), (3, 2, -1), (4, 3, -1), (6, 4, -1)]:
        print(f"  (n,k)=({n},{k}) sign {s:+d}: {optimise(n, k, 4, s):.3e}")
