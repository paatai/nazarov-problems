# Curated by Paata Ivanisvili
"""
Checks for targets/centroid-circumcentre (not used in the proofs, except for the elementary sign checks marked [S]).
 [S] c_3 > 0.59 and c_2 > 0.36 in interval arithmetic;
 [N] table of c_d; the centroid height of the model figure M_h equals c_d; the maximum over h of the bodies L_h for d = 3;
 [N] random polytopes: Theorems 1, 2, 4, and Theorem 3 for polytopes that contain an antipodal pair of contact points.
Usage: python3 check_centres.py
"""
import functools
import numpy as np
from mpmath import mp, mpf, iv, quad, sqrt, findroot
from math import factorial
from scipy.spatial import ConvexHull
from scipy.optimize import linprog, minimize_scalar

mp.dps = 30
print = functools.partial(print, flush=True)


def Xi(d, g):
    h = (d + 1) * g / d
    return quad(lambda t: (t - g) * t ** (d - 2) * sqrt(1 - t * t), [h, 1]) - h ** d / ((d - 1) * d * (d + 1))


def c(d):
    lo, hi = mpf(d - 1) / (d + 1), mpf(d) / (d + 1)
    for _ in range(90):
        mid = (lo + hi) / 2
        if Xi(d, mid) > 0:
            lo = mid
        else:
            hi = mid
    return lo


def model_height(d, r):
    """weighted centroid height of M_r = conv([-1,1] u {x^2+y^2<=1, y>=r}) with weight y^(d-2)"""
    gg = (1 - sqrt(1 - r * r)) / r
    W = lambda y: 2 * (1 - gg * y) if y < r else 2 * sqrt(1 - y * y)
    n = quad(lambda y: y ** (d - 1) * W(y), [0, r, 1])
    m = quad(lambda y: y ** (d - 2) * W(y), [0, r, 1])
    return n / m


def interval_signs():
    iv.dps = 25
    # d=3: int_h^1 (t-g) t sqrt(1-t^2) dt = pi/16 - F(h) - g (1-h^2)^(3/2)/3, F(h) = (asin h - h(1-2h^2) sqrt(1-h^2))/8
    g = iv.mpf('0.59')
    h = 4 * g / 3
    s = iv.sqrt(1 - h * h)
    asin_h = iv.pi / 2 - iv.atan2(s, h)
    val = iv.pi / 16 - (asin_h - h * (1 - 2 * h * h) * s) / 8 - g * s ** 3 / 3 - h ** 3 / 24
    print("[S] d=3, gamma=0.59: Xi in", val, "-> c_3 > 0.59:", val.a > 0)
    g = iv.mpf('0.37')
    h = 3 * g / 2
    s = iv.sqrt(1 - h * h)
    val = s ** 3 / 3 - g * (iv.atan2(s, h) - h * s) / 2 - h ** 2 / 6
    print("[S] d=2, gamma=0.37: Xi in", val, "-> c_2 > 0.37:", val.a > 0)


def centroid(P):
    hull = ConvexHull(P)
    c0 = P[hull.vertices].mean(0)
    V, G, d = 0.0, np.zeros(P.shape[1]), P.shape[1]
    for s in hull.simplices:
        T = P[s]
        v = abs(np.linalg.det(T - c0)) / factorial(d)
        V += v
        G += v * (T.sum(0) + c0) / (d + 1)
    return G / V, hull


def incentre(hull):
    A, b = hull.equations[:, :-1], -hull.equations[:, -1]
    d = A.shape[1]
    r = linprog(np.r_[np.zeros(d), -1], A_ub=np.c_[A, np.ones(len(A))], b_ub=b,
                bounds=[(None, None)] * d + [(0, None)], method='highs')
    return r.x[:d], r.x[d]


def ball_through(T):
    """smallest ball with the points of T on its boundary (centre in the affine hull)"""
    if len(T) == 0:
        return None
    T = np.array(T)
    if len(T) == 1:
        return T[0], 0.0
    B = (T[1:] - T[0])
    y = np.linalg.lstsq(2 * B @ B.T, (B ** 2).sum(1), rcond=None)[0] @ B
    return T[0] + y, np.linalg.norm(y)


def circumcentre(Q, rng=np.random.default_rng(0)):
    """Welzl's algorithm"""
    Q = [q for q in Q[rng.permutation(len(Q))]]
    d = len(Q[0])

    def rec(n, bd):
        b = ball_through(bd)
        if len(bd) == d + 1:
            return b
        for k in range(n):
            if b is None or np.linalg.norm(Q[k] - b[0]) > b[1] * (1 + 1e-10) + 1e-13:
                b = rec(k, bd + [Q[k]])
        return b
    return rec(len(Q), [])


def random_tests(seed=1):
    rng = np.random.default_rng(seed)
    for d in (2, 3, 4):
        m1 = m2 = m3 = m4 = 0.0
        cd = float(c(d))
        for _ in range(300 if d < 4 else 120):
            n = rng.integers(d + 2, 4 * d + 4)
            P = rng.normal(size=(n, d)) * np.exp(rng.normal(size=d) * rng.choice([0, 1, 2]))
            g, hull = centroid(P)
            Q = P[hull.vertices]
            i, r = incentre(hull)
            o, R = circumcentre(Q)
            diam = max(np.linalg.norm(Q - q, axis=1).max() for q in Q)
            v = (g - i) / np.linalg.norm(g - i)
            m1 = max(m1, ((Q @ v).max() - (Q @ v).min()) and np.linalg.norm(g - i) / ((Q @ v).max() - (Q @ v).min()) * d / (d - 1))
            m2 = max(m2, np.linalg.norm(i - o) / (np.sqrt((d - 1) / (2 * d)) * diam))
            m4 = max(m4, np.linalg.norm(g - o) / R / np.sqrt((d - 1) / (d + 1)))
            # Theorem 3 (a) with P = {p,-p}: random points of the ball together with +-e_1
            X = rng.normal(size=(n, d)) * np.r_[1, rng.choice([.1, .5, 1]) * np.ones(d - 1)]
            X[:, -1] = np.abs(X[:, -1]) + rng.random() * 2
            X = X / np.maximum(1, np.linalg.norm(X, axis=1))[:, None]
            e = np.zeros(d)
            e[0] = 1
            gg, _ = centroid(np.vstack([X, e, -e]))
            m3 = max(m3, np.linalg.norm(gg[1:]) / cd)
        print("[N] d=%d: largest ratios to the claimed bounds: Thm 1(a) %.3f, Thm 2 %.3f, Thm 3(a) %.3f, Thm 4 %.3f (all must be < 1)"
              % (d, m1, m2, m3, m4))


if __name__ == "__main__":
    interval_signs()
    for d in (2, 3, 4, 5, 6, 8, 10, 20, 50):
        cd = c(d)
        h = (d + 1) * cd / d
        print("[N] d=%d c_d=%s  h=%s  height of M_h=%s  sqrt((d-1)/(d+1))=%.5f" %
              (d, mp.nstr(cd, 10), mp.nstr(h, 8), mp.nstr(model_height(d, h), 10), np.sqrt((d - 1) / (d + 1))))
    f = lambda x: -(3 * np.pi * x * (1 + x * x) + 2 * (1 - x * x) ** 2) / (4 * (1 + x * x) * (np.pi * x * (1 + x * x) + 1 - x * x))
    r = minimize_scalar(f, bounds=(0, 1), method='bounded', options={'xatol': 1e-12})
    print("[N] d=3: max over h of the centroid height of L_h = %.6f at h = %.6f" % (-r.fun, (1 - r.x ** 2) / (1 + r.x ** 2)))
    random_tests()
