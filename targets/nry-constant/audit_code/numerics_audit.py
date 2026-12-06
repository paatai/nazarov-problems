"""Hostile audit: numerical attacks that do NOT go through the constructor's reduction (evidence only).

(1) Random admissible Q (any ell in [1e-2, 1e4], any strip slope, vertical or pointed left end): c_p - c_a computed
    directly from the polygon (shoelace + edge lengths); compared with kappa and with the lifting identity of Lemma R1
    (recomputed here with our own formulas).
(2) Local optimisation of c_p - c_a over admissible polygons with N pieces, free ell (log scale) and free slope,
    value computed directly from vertices.
(3) Direct maximisation of J0(w,h) over step functions in the class C (h nondecreasing, w+h nonincreasing, w>=0,
    int w <= 1) on a grid with N cells - tests Lemmas R2, R3 and F together.
"""
import math
import random
import numpy as np
from scipy.optimize import minimize

KAPPA = 0.09028658295807028088901409
rng = np.random.default_rng(12345)
random.seed(5)


def poly_value(V):
    """c_p - c_a for a polygon with ccw vertex array V (n x 2), boundary = all edges"""
    x, y = V[:, 0], V[:, 1]
    x1, y1 = np.roll(x, -1), np.roll(y, -1)
    cr = x * y1 - x1 * y
    A = cr.sum() / 2
    ca = ((x + x1) * cr).sum() / (6 * A)
    L = np.hypot(x1 - x, y1 - y)
    cp = (L * (x + x1) / 2).sum() / L.sum()
    return cp - ca


def build(xs, su, sl, ell):
    """xs: breakpoints -1=x0<...<xn=0; su (nonincreasing), sl (nondecreasing): slopes of U, L on pieces;
    U(0)=ell, L(0)=0.  Returns ccw vertices (lower chain left->right, then upper chain right->left)."""
    n = len(xs) - 1
    up = np.zeros(n + 1)
    lo = np.zeros(n + 1)
    up[-1], lo[-1] = ell, 0.0
    for i in reversed(range(n)):
        up[i] = up[i + 1] - su[i] * (xs[i + 1] - xs[i])
        lo[i] = lo[i + 1] - sl[i] * (xs[i + 1] - xs[i])
    V = [(xs[i], lo[i]) for i in range(n + 1)] + [(xs[i], up[i]) for i in reversed(range(n + 1))]
    W = [V[0]]
    for p in V[1:]:
        if abs(p[0] - W[-1][0]) > 0 or abs(p[1] - W[-1][1]) > 0:
            W.append(p)
    if abs(W[0][0] - W[-1][0]) == 0 and abs(W[0][1] - W[-1][1]) == 0:
        W.pop()
    return np.array(W), up, lo


def lifted_value(xs, su, sl, ell):
    """J0(w,h) with w = u - lam, h = (g_-(u) + g_+(lam))/2, eps = 1/ell (own implementation of Lemma R1)"""
    eps = 1.0 / ell
    u, lam = np.array(su) / ell, np.array(sl) / ell
    w = u - lam
    h = ((np.sqrt(eps ** 2 + u ** 2) - u) + (np.sqrt(eps ** 2 + lam ** 2) + lam)) / 2
    xs = np.array(xs)
    dx = np.diff(xs)
    # W(x) = 1 - int_x^0 w ; piecewise linear
    Wr = np.concatenate((1 - np.cumsum((w * dx)[::-1])[::-1], [1.0]))  # W at breakpoints
    A = np.sum((Wr[:-1] + Wr[1:]) / 2 * dx)
    Ma = np.sum(dx * (xs[:-1] * (2 * Wr[:-1] + Wr[1:]) + xs[1:] * (Wr[:-1] + 2 * Wr[1:])) / 6)
    H = np.sum(h * dx)
    X = np.sum(h * (xs[1:] ** 2 - xs[:-1] ** 2) / 2)
    return (-A + 2 * X) / (2 + 2 * H) - Ma / A


def random_Q():
    n = random.randint(1, 7)
    xs = np.sort(np.concatenate(([-1.0, 0.0], rng.uniform(-1, 0, n - 1))))
    ell = 10 ** rng.uniform(-2, 4)
    k = rng.normal(0, 2) * ell * random.choice([0, 0.1, 1, 5])
    su = np.sort(k + np.abs(rng.normal(0, 1, n)) * ell * random.choice([0.0, 0.2, 1, 4]))[::-1]
    sl = np.sort(k - np.abs(rng.normal(0, 1, n)) * ell * random.choice([0.0, 0.2, 1, 4]))
    W0 = ell - np.sum((su - sl) * np.diff(xs))  # chord length at x = -1
    if W0 < 0:
        return None
    if random.random() < 0.5:  # pointed left end: make W(-1) = 0 by scaling the excess slopes
        f = ell / np.sum((su - sl) * np.diff(xs)) if np.sum((su - sl) * np.diff(xs)) > 0 else None
        if f is None:
            return None
        su = k + (su - k) * f
        sl = k + (sl - k) * f
    return xs, su, sl, ell


def part1(N=20000):
    best, maxdiff = -1, 0
    cnt = 0
    while cnt < N:
        r = random_Q()
        if r is None:
            continue
        xs, su, sl, ell = r
        V, up, lo = build(xs, su, sl, ell)
        if len(V) < 3:
            continue
        cnt += 1
        v = poly_value(V)
        v2 = lifted_value(xs, su, sl, ell)
        maxdiff = max(maxdiff, abs(v - v2) / max(1, abs(v)))
        best = max(best, v)
    print("(1) %d random admissible Q: max c_p - c_a = %.10f (kappa = %.10f); max |direct - lifted| = %.2e"
          % (N, best, KAPPA, maxdiff))
    assert best < KAPPA


def part2():
    overall = (-1, None)
    for N in (1, 2, 3, 5):
        bestN = -1
        for trial in range(40 if N <= 2 else 20):
            def f(p):
                z = p[:N - 1]
                xs = np.concatenate(([-1.0], np.sort(-1 + 1 / (1 + np.exp(-z))), [0.0]))
                logell = min(max(p[N - 1], -2), 6)
                ell = 10 ** logell
                k = p[N] * ell
                a = p[N + 1:2 * N + 1] ** 2 * ell
                b = p[2 * N + 1:3 * N + 1] ** 2 * ell
                su = k + np.cumsum(b[::-1])[::-1]
                sl = k - np.cumsum(a[::-1])[::-1]
                dx = np.diff(xs)
                tot = np.sum((su - sl) * dx)
                if tot > ell:  # rescale excess slopes so that W(-1) >= 0
                    su = k + (su - k) * ell / tot
                    sl = k + (sl - k) * ell / tot
                V, up, lo = build(xs, su, sl, ell)
                if len(V) < 3:
                    return 1.0
                return -poly_value(V)
            p0 = np.concatenate((rng.normal(0, 1.5, N - 1), [rng.uniform(-1, 4)], [rng.normal(0, 1)], rng.normal(0, 1, 2 * N)))
            r = minimize(f, p0, method='Nelder-Mead', options={'maxiter': 3000 * N, 'xatol': 1e-11, 'fatol': 1e-15})
            r = minimize(f, r.x, method='Nelder-Mead', options={'maxiter': 3000 * N, 'xatol': 1e-12, 'fatol': 1e-16})
            v = -r.fun
            if v > bestN:
                bestN, pb = v, r.x
        print("(2) N=%d pieces: best direct c_p - c_a = %.10f, kappa - best = %.2e, log10(ell) at best = %.2f"
              % (N, bestN, KAPPA - bestN, min(max(pb[N - 1], -2), 6)))
        overall = max(overall, (bestN, N), key=lambda z: z[0])
    assert overall[0] < KAPPA


def J0_steps(h, g):
    """step functions on N equal cells of (-1,0): h nondecreasing, g = w + h nonincreasing, w = g - h >= 0"""
    N = len(h)
    w = g - h
    dx = 1.0 / N
    tot = w.sum() * dx
    if tot > 1:
        w, h = w / tot, h / tot
    xs = np.linspace(-1, 0, N + 1)
    Wr = np.concatenate((1 - np.cumsum((w * dx)[::-1])[::-1], [1.0]))
    A = np.sum((Wr[:-1] + Wr[1:]) / 2 * dx)
    Ma = np.sum(dx * (xs[:-1] * (2 * Wr[:-1] + Wr[1:]) + xs[1:] * (Wr[:-1] + 2 * Wr[1:])) / 6)
    H = np.sum(h * dx)
    X = np.sum(h * (xs[1:] ** 2 - xs[:-1] ** 2) / 2)
    return (-A + 2 * X) / (2 + 2 * H) - Ma / A


def part3(N=40, trials=40):
    best = -1
    for trial in range(trials):
        def f(p):
            dh = p[:N] ** 2
            h = np.cumsum(dh) * (1 if trial % 2 else 0.5)
            dg = p[N:2 * N] ** 2
            wN = p[2 * N] ** 2
            gN = h[-1] + wN
            g = gN + np.concatenate((np.cumsum(dg[::-1])[::-1][1:], [0.0]))
            return -J0_steps(h, g)
        p0 = rng.normal(0, 0.5, 2 * N + 1)
        r = minimize(f, p0, method='L-BFGS-B', options={'maxiter': 20000})
        r = minimize(f, r.x, method='Powell', options={'maxiter': 200000, 'xtol': 1e-10, 'ftol': 1e-15})
        best = max(best, -r.fun)
    print("(3) direct max of J0 over step functions in class C (N=%d cells, %d starts): %.10f, kappa - best = %.2e"
          % (N, trials, best, KAPPA - best))
    assert best < KAPPA + 1e-12


if __name__ == "__main__":
    import sys
    parts = sys.argv[1:] or ['1', '2', '3']
    if '1' in parts:
        part1()
    if '2' in parts:
        part2()
    if '3' in parts:
        part3()
