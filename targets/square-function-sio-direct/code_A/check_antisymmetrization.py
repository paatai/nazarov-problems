# Curated by Paata Ivanisvili
# Sanity check of Proposition 9.1, Steps 1, 2 (constructor_A.md): antisymmetrization in x <-> z and the
# reduction to collinear triples, on random point clouds and random triangles in R^3 (P_n = Legendre polynomials).
import numpy as np
from numpy.polynomial import legendre as Leg
rng = np.random.default_rng(5)

def bump(v):                       # C_c^infty((1/2, 2))
    v = np.asarray(v, float); out = np.zeros_like(v)
    m = (v > .5) & (v < 2)
    w = (v[m] - 1.25) / .75
    out[m] = np.exp(1 - 1 / (1 - w**2))
    return out
kap  = lambda v: bump(v) * np.cos(3 * v)
kapp = lambda v: bump(v) * (1 + np.sin(2 * v))
def P(n, c):
    a = np.zeros(n + 1); a[n] = 1
    return Leg.legval(np.clip(c, -1, 1), a)

def W_direct(X, w, n, tj, tk):
    D = X[None] - X[:, None]; R = np.linalg.norm(D, axis=2); np.fill_diagonal(R, 1e9)
    om = D / R[..., None]; tot = 0.
    for i in range(len(X)):
        A = kap(R[i] / tj) / tj * w; B = kapp(R[i] / tk) / tk * w
        tot += w[i] * A @ P(n, om[i] @ om[i].T) @ B
    return tot

def W_antisym(X, w, n, tj, tk):
    D = X[None] - X[:, None]; R = np.linalg.norm(D, axis=2); np.fill_diagonal(R, 1e9)
    tot = 0.
    for i in range(len(X)):
        for k in range(len(X)):
            q = R[i, k]
            if k == i or not (tk / 2 < q < 2 * tk): continue
            p, r = R[i].copy(), R[k].copy()
            c = (D[i] @ D[i, k]) / (p * q); c2 = (p * c - q) / r
            psi = (kap(p / tj) * P(n, c) - kap(r / tj) * P(n, c2)) / (2 * tj)
            psi[[i, k]] = 0
            tot += w[i] * w[k] * kapp(np.array([q / tk]))[0] / tk * (psi @ w)
    return tot

X = rng.normal(size=(160, 3)) * .5; w = rng.random(160)
for n in (1, 3, 5):
    for m in (3, 4):
        tj, tk = 1.2, 1.2 * 2.**-m
        a, b = W_direct(X, w, n, tj, tk), W_antisym(X, w, n, tj, tk)
        # y = z and y = x terms: y = z needs p = q, impossible for m >= 3 unless supports meet
        print(f"n={n} m={m}: direct {a:+.10e}  antisymmetrized {b:+.10e}  diff {abs(a-b):.1e}")

for n in (1, 3, 5, 9):
    out = []
    for m in (4, 6, 8, 10):
        tj = 1.; tk = 2.**-m
        p = rng.uniform(.25, 4, 400000); q = rng.uniform(tk / 2, 2 * tk, p.size)
        th = np.concatenate([rng.uniform(0, np.pi, p.size // 2), 10**rng.uniform(-3, 0, p.size // 4),
                             np.pi - 10**rng.uniform(-3, 0, p.size // 4)])
        c = np.cos(th); r = np.sqrt(p*p - 2*p*q*c + q*q); c2 = (p*c - q) / r
        psi = (kap(p) * P(n, c) - kap(r) * P(n, c2)) / 2
        e = (kap(p + q) - kap(p - q)) / 4; o = (2 * kap(p) - kap(p - q) - kap(p + q)) / 4
        out.append(np.max(np.abs(psi - e - o * c) / np.sin(th)**2) * 2.**m / n**6)
    print(f"n={n}: sup |Psi-e-o cos| 2^m /(n^6 sin^2) for m=4,6,8,10:", " ".join(f"{v:.3f}" for v in out))
