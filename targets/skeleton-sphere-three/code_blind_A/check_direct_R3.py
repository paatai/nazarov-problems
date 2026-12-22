# Curated by Paata Ivanisvili
# Independent check of Theorem 1 in R^3 (no normal form): critical points from Newton's method on the
# sphere started on a grid, unstable direction from the Hessian, integration of X on the sphere.
import sys
import numpy as np
from scipy.integrate import solve_ivp
from common import random_sphere

rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 77)
N = int(sys.argv[2]) if len(sys.argv) > 2 else 60


def field(a, x):
    r2 = np.sum((a - x) ** 2, axis=1)
    F = np.sum((a - (a @ x)[:, None] * x) / r2[:, None], axis=0)
    return F, r2


def frame(x):
    u = np.cross(x, [1, 0, 0] if abs(x[0]) < 0.7 else [0, 1, 0])
    u /= np.linalg.norm(u)
    return u, np.cross(x, u)


def jac(a, x, h=1e-6):
    u, v = frame(x)
    J = np.zeros((2, 2))
    for k, e in enumerate((u, v)):
        p, q = x + h * e, x - h * e
        dF = (field(a, p / np.linalg.norm(p))[0] - field(a, q / np.linalg.norm(q))[0]) / (2 * h)
        J[:, k] = [dF @ u, dF @ v]
    return J, u, v


def criticals(a):
    out = []
    for x in random_sphere(rng, 60):
        for _ in range(60):
            F, r2 = field(a, x)
            if r2.min() < 1e-6:
                break
            J, u, v = jac(a, x)
            try:
                st = -np.linalg.solve(J, [F @ u, F @ v])
            except np.linalg.LinAlgError:
                break
            n = np.linalg.norm(st)
            if n > 0.2:
                st *= 0.2 / n
            x = x + st[0] * u + st[1] * v
            x /= np.linalg.norm(x)
            if n < 1e-12:
                break
        F, r2 = field(a, x)
        if r2.min() > 1e-6 and np.linalg.norm(F) < 1e-9 and all(np.linalg.norm(x - y) > 1e-6 for y in out):
            out.append(x)
    return out


tested = dev = skipped = 0
for trial in range(N):
    a = random_sphere(rng)
    if trial % 2:
        th = np.array([0, 2, 4]) * np.pi / 3
        a = np.stack([np.cos(th), np.sin(th), 0 * th], axis=1) + 0.25 * rng.normal(size=(3, 3))
        a /= np.linalg.norm(a, axis=1)[:, None]
    cr = criticals(a)
    J = [jac(a, x) for x in cr]
    ns = sum(np.linalg.det(j[0]) < 0 for j in J)
    if ns != len(cr) - ns + 1:
        skipped += 1
        continue
    dmin = min(np.linalg.norm(a[i] - a[j]) for i in range(3) for j in range(i))
    for x, (j, u, v) in zip(cr, J):
        if np.linalg.det(j) >= 0:
            continue
        lam, V = np.linalg.eigh((j + j.T) / 2)
        e = V[0, 1] * u + V[1, 1] * v               # eigenvalue > 0: descending direction
        ends = []
        for sg in (1, -1):
            y0 = x + sg * 1e-5 * e

            def rhs(t, y):
                y = y / np.linalg.norm(y)
                F, r2 = field(a, y)
                return F / np.linalg.norm(F) / np.sum(1 / np.sqrt(r2))

            def hit(t, y):
                return np.min(np.linalg.norm(a - y / np.linalg.norm(y), axis=1)) - 1e-3 * dmin
            hit.terminal = True
            sol = solve_ivp(rhs, (0, 300), y0 / np.linalg.norm(y0), method="DOP853", rtol=1e-9, atol=1e-11, events=hit)
            y = sol.y[:, -1]
            ends.append(int(np.argmin(np.linalg.norm(a - y / np.linalg.norm(y), axis=1))) if len(sol.t_events[0]) else None)
        order = np.argsort(np.linalg.norm(a - x, axis=1))
        tested += 1
        if set(ends) != {int(order[0]), int(order[1])}:
            dev += 1
            print("deviation", a.tolist(), x, ends, order)
print("triples", N, "skipped", skipped, " saddles tested", tested, " deviations", dev)
