# Curated by Paata Ivanisvili
"""Independent check on bodies WITHOUT axial symmetry.

rho_K^{n-k} = 1 + eps*P(theta), P a random even form (degree 2 or 4) or a signed mixture of ellipsoid terms.
The candidate L is computed from Koldobsky's multipliers of T_k on harmonic components (paper: (2.3), Lemma 2.4), and the
DEFINITION |L cap H| = |K cap H^perp| is then tested directly on random subspaces H by an exact cubature on the spheres
S(H), S(H^perp) (products of Gauss rules).  Finally the volume ratio |I_kK|/|I_kB_K| is computed by Monte Carlo with
exact control variates; its deviation from 1 is compared with the statistical error.
"""
import numpy as np
from math import lgamma, pi, exp
from itertools import combinations_with_replacement
rng = np.random.default_rng(118)
kap = lambda d: exp(0.5 * d * np.log(pi) - lgamma(d / 2 + 1))
lam = lambda n, z: exp((n / 2 - z) * np.log(pi) + lgamma(z / 2) - lgamma((n - z) / 2))


def mult(n, k, j):
    """multiplier of T_k on harmonics of degree 2j"""
    return (-1) ** j * exp((n / 2 - k) * np.log(pi) + lgamma(j + k / 2) - lgamma(j + (n - k) / 2))


def rand_body(n, k, eps):
    """f = 1 + eps*(q(x) + sum_i c_i (a_i.x)^4): the harmonic decomposition of (a.x)^4, |a|=1, on the sphere is explicit"""
    A = rng.normal(size=(n, n)); A = (A + A.T) / 2; A -= np.trace(A) / n * np.eye(n); A /= np.linalg.norm(A)
    m = 5
    a = rng.normal(size=(m, n)); a /= np.linalg.norm(a, axis=1, keepdims=True)
    c = rng.normal(size=m)

    # t^4 = P4(t) + b P2(t) + d with P2 = t^2-1/n, P4 = t^4 - 6t^2/(n+4) + 3/((n+2)(n+4))
    b = 6 / (n + 4); d = b / n - 3 / ((n + 2) * (n + 4))
    P2 = lambda t: t ** 2 - 1 / n
    P4 = lambda t: t ** 4 - 6 * t ** 2 / (n + 4) + 3 / ((n + 2) * (n + 4))

    def f(x):
        t = x @ a.T
        return 1 + eps * (np.einsum('ij,jk,ik->i', x, A, x) * 2 + (t ** 4) @ c)

    def Tf(x):
        t = x @ a.T
        return mult(n, k, 0) * (1 + eps * d * c.sum()) + eps * (mult(n, k, 1) * np.einsum('ij,jk,ik->i', x, A, x) * 2
                 + (mult(n, k, 2) * P4(t) + mult(n, k, 1) * b * P2(t)) @ c)
    return f, Tf, 1 + eps * d * c.sum()


def sphere_mean(g, basis, N=200000):
    """mean of g over the unit sphere of span(basis rows): exact for even forms of degree <= 4 up to rounding, by a
    random orthogonal image of a spherical 5-design (cross-polytope + weights) -- replaced by plain MC if dim is 1,2"""
    d = basis.shape[0]
    if d == 1:
        return g(basis)[0]
    if d == 2:
        ph = 2 * pi * np.arange(16) / 16
        return g(np.c_[np.cos(ph), np.sin(ph)] @ basis).mean()
    # degree-5 rule on S^{d-1}: points +-e_i with weight A1, (+-e_i+-e_j)/sqrt2 with weight A2 (exact for degree 5)
    A1 = (4 - d) / (2 * d * (d + 2)); A2 = 1 / (d * (d + 2))
    pts, w = [], []
    for i in range(d):
        for s in (1, -1):
            v = np.zeros(d); v[i] = s; pts.append(v); w.append(A1)
    for i in range(d):
        for j in range(i):
            for s in (1, -1):
                for u in (1, -1):
                    v = np.zeros(d); v[i] = s; v[j] = u; pts.append(v / np.sqrt(2)); w.append(A2)
    w = np.array(w); assert abs(w.sum() - 1) < 1e-12
    return w @ g(np.array(pts) @ basis)


def check(n, k, eps, N=4000000):
    while True:
        f, Tf, mf = rand_body(n, k, eps)
        x = rng.normal(size=(N, n)); x /= np.linalg.norm(x, axis=1, keepdims=True)
        F = f(x); h = k / (n - k) * Tf(x)
        if F.min() > 0.02 and h.min() > 0.02:
            break
        eps *= 0.8
    err = 0
    for _ in range(20):
        Q = np.linalg.qr(rng.normal(size=(n, n)))[0].T
        H, Hp = Q[:k], Q[k:]
        left = kap(k) * sphere_mean(lambda y: k / (n - k) * Tf(y), H)
        right = kap(n - k) * sphere_mean(f, Hp)
        err = max(err, abs(left / right - 1))
    # control variates with exactly known means: F - E F and h - E h  (removes the first-order noise)
    CV = np.c_[F - mf, h - k / (n - k) * mult(n, k, 0) * mf]
    def cv(z):
        b = np.linalg.lstsq(CV, z - z.mean(), rcond=None)[0]
        return z - CV @ b
    num = cv(h ** (n / k)); den = cv(F ** (n / (n - k)))
    r = num.mean() / ((kap(n - k) / kap(k)) ** (n / k) * den.mean() ** ((n - k) / k))
    # delta method for the error of log r
    z = num / num.mean() - (n - k) / k * den / den.mean()
    return err, r, r * z.std() / np.sqrt(N), eps


if __name__ == "__main__":
    print("(n,k)   max rel. error of |L cap H|=|K cap H^perp|   |I_kK|/|I_kB_K|  +- MC error   (eps)")
    for n, k in [(3, 1), (4, 1), (6, 2), (8, 2), (9, 3), (12, 4), (3, 2), (4, 3), (6, 4), (9, 6), (5, 2), (7, 3), (8, 3), (4, 2), (6, 3)]:
        for eps in (0.6,):
            e, r, s, ee = check(n, k, eps, 1000000)
            tag = "<=1 expected" if 2 * k < n else (">=1 expected" if 2 * k > n else "=1 expected")
            print(f"({n},{k})  {e:.2e}   {r:.6f} +- {s:.1e}   eps={ee:.3f}  {tag}")
