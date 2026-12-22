# Curated by Paata Ivanisvili
"""The local pattern of Lemma 4.1 of constructor_A5.md, which constructor_A7.md uses (Section 2).

u = w_0 + eta w,  w_0 = cos y_2 - cos y_1,  w a sum of plane waves with |xi| = 1 and w(0) = 0, grad w(0) = 0, w(z) = -1 at the
points z != 0, |z| <= 9.5, of the lattice {pi k : k_1 + k_2 even}.  (The file takes |z| <= 11; the points with |z| = 9.93 are not needed for
the statement on |y| <= 9, and without them w is of moderate size.)
1. critical points of u in |y| <= 9 (Newton from a grid): the smallest |u| at a critical point other than 0;
2. random perturbations v of u by eps * (sum of 30 plane waves with |xi| <= 3, normalized in C^3), made critical at a point with value c:
   unique critical point with |v| <= c_3, its type, and the number of closed components of {v = 0} in |y| <= 8 for c < 0 and c > 0
   (Lemma 5.1: for c < 0 exactly one closed component more than for c > 0, and it surrounds the point (pi, 0)).
"""
import numpy as np
import contourpy

rng = np.random.default_rng(5)
Z = np.array([np.pi * np.array([i, j]) for i in range(-4, 5) for j in range(-4, 5)
              if (i + j) % 2 == 0 and 0 < np.pi * np.hypot(i, j) <= 9.5])
m = 60
ang = np.pi * (np.arange(m) + 0.5) / m
xi = np.stack([np.cos(ang), np.sin(ang)], 1)


def jet(y, xi, a, b):
    """value, gradient, Hessian of sum a cos + b sin at the rows of y"""
    th = y @ xi.T
    c, s = np.cos(th), np.sin(th)
    f = c @ a + s @ b
    q = -s * a + c * b
    g = q @ xi
    h = np.einsum("nm,mi,mj->nij", -(c * a + s * b), xi, xi)
    return f, g, h


O = np.zeros((1, 2))
rows = [np.concatenate([np.ones(m), np.zeros(m)]), np.concatenate([np.zeros(m), xi[:, 0]]), np.concatenate([np.zeros(m), xi[:, 1]])]
rows += [np.concatenate([np.cos(xi @ z), np.sin(xi @ z)]) for z in Z]
rhs = np.concatenate([[0, 0, 0], -np.ones(len(Z))])
sol, *_ = np.linalg.lstsq(np.array(rows), rhs, rcond=None)
print("points z: %d, residual of the linear system: %.1e" % (len(Z), np.abs(np.array(rows) @ sol - rhs).max()))
ax = np.linspace(-10, 10, 401)
g = np.stack(np.meshgrid(ax, ax, indexing="ij"), -1).reshape(-1, 2)
g = g[np.linalg.norm(g, axis=1) <= 10]
W = jet(g, xi, sol[:m], sol[m:])[0]
eta = 0.15 / np.abs(W).max()
XI = np.vstack([xi, [[1.0, 0.0], [0.0, 1.0]]])
A = np.concatenate([eta * sol[:m], [-1.0, 1.0]])
B = np.concatenate([eta * sol[m:], [0.0, 0.0]])
print("sup |w| on |y|<=10: %.2f, eta = %.4f" % (np.abs(W).max(), eta))


def crit(xi_, a, b, R=9.0):
    s = np.linspace(-R - 0.5, R + 0.5, 60)
    y = np.stack(np.meshgrid(s, s, indexing="ij"), -1).reshape(-1, 2)
    for _ in range(40):
        _, gr, h = jet(y, xi_, a, b)
        st = np.linalg.solve(h + 1e-12 * np.eye(2), gr[..., None])[..., 0]
        n = np.linalg.norm(st, axis=1, keepdims=True)
        y = y - st * np.minimum(1, 0.4 / np.maximum(n, 1e-300))
    f, gr, h = jet(y, xi_, a, b)
    ok = (np.abs(gr).max(1) < 1e-10) & (np.linalg.norm(y, axis=1) <= R)
    out = []
    for p, v, H in zip(y[ok], f[ok], h[ok]):
        if not any(np.linalg.norm(p - q[0]) < 1e-5 for q in out):
            out.append((p, v, np.linalg.det(H)))
    return out


C = crit(XI, A, B)
others = [abs(v) for p, v, D in C if np.linalg.norm(p) > 1e-6]
c3 = 0.5 * min(others)
print("critical points in |y|<=9: %d; value at 0: %.1e; smallest |u| at the others: %.4f; c_3 := half of it" %
      (len(C), [v for p, v, D in C if np.linalg.norm(p) < 1e-6][0], min(others)))
s = np.linspace(-8, 8, 2401)
gx, gy = np.meshgrid(s, s, indexing="ij")


def closed(xi_, a, b):
    U = np.zeros_like(gx)
    for x, p, q in zip(xi_, a, b):
        e = np.exp(1j * x[0] * s)[:, None] * np.exp(1j * x[1] * s)[None, :]
        U += p * e.real + q * e.imag
    n, around = 0, 0
    for c in contourpy.contour_generator(s, s, U.T).lines(0.0):
        if np.linalg.norm(c[0] - c[-1]) < 1e-12 and np.max(np.linalg.norm(c, axis=1)) <= 8:
            n += 1
            th = np.unwrap(np.arctan2(c[:, 1], c[:, 0] - np.pi))
            around += abs(th[-1] - th[0]) > 6
    return n, around


for rel in (0.0, 0.1, 0.25):
    eps = rel * c3
    res = []
    for trial in range(1 if eps == 0 else 12):
        k = 30
        x2 = rng.normal(size=(k, 2))
        x2 = x2 / np.linalg.norm(x2, axis=1)[:, None] * rng.uniform(0.2, 3, k)[:, None]
        a2, b2 = rng.normal(size=k), rng.normal(size=k)
        nrm = np.sum(np.hypot(a2, b2) * np.maximum(1, np.linalg.norm(x2, axis=1)) ** 3)   # bound for the C^3 norm
        X = np.vstack([XI, x2, [[0.0, 0.0]]])
        a, b = np.concatenate([A, eps * a2 / nrm, [0]]), np.concatenate([B, eps * b2 / nrm, [0]])
        near = [q for q in crit(X, a, b) if abs(q[1]) <= c3]
        ok = len(near) == 1 and near[0][2] < 0
        v0 = near[0][1]
        cnt = []
        for c in (-0.2 * c3, 0.2 * c3):          # shift the critical value to c
            a[-1] = c - v0
            cnt.append(closed(X, a, b))
        res.append((ok, cnt[0][0] - cnt[1][0], cnt[0][1], cnt[1][1]))
    print("|v-u|_{C^3} <= %.2f c_3: unique near-critical saddle in all cases: %s; (closed for c<0) - (closed for c>0): %s; loops around (pi,0): c<0 %s, c>0 %s"
          % (rel, all(r[0] for r in res), sorted({r[1] for r in res}), sorted({r[2] for r in res}), sorted({r[3] for r in res})))
