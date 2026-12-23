# Curated by Paata Ivanisvili
"""Numerical test (not used in the proof) of the cell decomposition of constructor_A3.md in R^3 and R^4.

Random finite contact sets P on the sphere with 0 in conv P, random directions v, bodies K = conv(P u cap u random points).
The points p_j, the vector x_c and the cells are built exactly as in Section 3, and int_{K n C_j} (<x,v>-gamma) dx is computed for every cell.
Printed: the largest value over all cells (relative to |K|), which has to be <= 0 up to the discretisation error.
"""
import sys
import numpy as np
from scipy.optimize import brentq, minimize
from scipy.integrate import quad
from scipy.spatial import ConvexHull


def constants(d):
    n = d - 1
    f = lambda h: quad(lambda a: np.cos(a) ** (d - 2) * (np.cos(a) - h), 0, np.arccos(h), epsabs=1e-14)[0] - h ** d / (n * d)
    h = brentq(f, 0.5, 1 - 1e-9, xtol=1e-14)
    S = np.sqrt(1 - h * h)
    kap = (1 / n - h ** n * (1 - S) / d) / (1 - h)
    return h, d * h / (d + 1), d * (1 - h), kap - 1


def select(P, v, rho):
    """returns (index list, vectors a_j, case)"""
    B = lambda x, y: x @ y - (1 + rho) * (x @ v) * (y @ v)
    m = len(P)
    G = np.array([[B(P[i], P[j]) for j in range(m)] for i in range(m)])
    hv = P @ v
    best = None
    for start in range(4 * m):
        w0 = np.random.dirichlet(np.ones(m) * 0.5)
        r = minimize(lambda w: w @ G @ w + 50 * max(0, w @ hv) ** 2, w0, jac=None, method="SLSQP", bounds=[(0, 1)] * m,
                     constraints=[{"type": "eq", "fun": lambda w: w.sum() - 1}], options=dict(maxiter=300, ftol=1e-14))
        w = r.x
        if w @ hv < -1e-9 and w @ G @ w < -1e-7 and (best is None or w @ G @ w < best[0]):
            best = (w @ G @ w, w)
    if best is not None:
        w = best[1]
        x = w @ P
        J = [j for j in range(m) if abs(B(x, P[j]) - B(x, x)) < 1e-4 and w[j] > 1e-5]
        return J, [P[j] - x for j in J], "i"
    # case (ii): all points with a positive weight in a representation of 0
    J = list(range(m))
    return J, [P[j] for j in J], "ii"


def directions(d, N, rng):
    if d == 3:
        k = np.arange(N) + 0.5
        z = 1 - 2 * k / N
        ph = np.pi * (1 + 5 ** 0.5) * k
        r = np.sqrt(1 - z * z)
        return np.c_[r * np.cos(ph), r * np.sin(ph), z]
    U = rng.normal(size=(N, d))
    return U / np.linalg.norm(U, axis=1)[:, None]


def run(d, trials, N, seed):
    rng = np.random.default_rng(seed)
    np.random.seed(seed)
    h, g, eps, rho = constants(d)
    worst, used, cases, tot = -9.0, 0, {"i": 0, "ii": 0}, -9.0
    while used < trials:
        v = rng.normal(size=d); v /= np.linalg.norm(v)
        k = rng.integers(2, d + 3)
        P = rng.normal(size=(k, d))
        P -= np.outer(P @ v, v) * rng.choice([0.4, 0.8, 1.0])            # prefer moderate tilt
        P /= np.linalg.norm(P, axis=1)[:, None]
        if rng.random() < 0.5:                                          # add nearly antipodal points
            q = -P[0] + 0.3 * rng.random() * rng.normal(size=d); P = np.vstack([P, q / np.linalg.norm(q)])
        try:
            hull = ConvexHull(np.vstack([P, 1e-3 * rng.normal(size=(2, d))])) if len(P) <= d else ConvexHull(P)
            if len(P) > d and hull.equations[:, -1].max() > -1e-6:
                continue
            if len(P) <= d:
                continue
        except Exception:
            continue
        if (P @ v).min() <= -eps:
            continue
        J, A, case = select(P, v, rho)
        B = lambda x, y: x @ y - (1 + rho) * (x @ v) * (y @ v)
        norm = [B(a, a) for a in A]
        if min(norm) <= 1e-9:
            if case == "ii":
                continue
            print("non-spacelike a_j", norm, case); continue
        t = rng.uniform(0.7, 0.97)
        cap = rng.normal(size=(60, d)); cap /= np.linalg.norm(cap, axis=1)[:, None]
        cap = cap[(cap @ v) >= 0]
        cap = cap + v * rng.uniform(0.5, 4)
        cap /= np.linalg.norm(cap, axis=1)[:, None]
        X = np.vstack([P, cap, v[None]])
        H = ConvexHull(X)
        U = directions(d, N, rng)
        nn, off = H.equations[:, :-1], -H.equations[:, -1]
        R = 1 / (U @ nn.T / off).max(axis=1)
        Uv = U @ v
        Q = R ** d * (R * Uv / (d + 1) - g / d)
        V = R ** d / d
        S = np.array([(U @ a - (1 + rho) * (a @ v) * Uv) / np.sqrt(nm) for a, nm in zip(A, norm)])
        cell = S.argmax(axis=0)
        vals = [Q[cell == j].sum() / V.sum() for j in range(len(A))]
        worst = max(worst, max(vals)); tot = max(tot, Q.sum() / V.sum())
        used += 1; cases[case] += 1
    print("d", d, "trials", used, "cases", cases, "largest cell value / |K| : %.5f" % worst, " largest total: %.5f" % tot, flush=True)


if __name__ == "__main__":
    run(3, 150, 20000, 1)
    run(4, 60, 60000, 2)
