# Curated by Paata Ivanisvili
"""Sanity checks for blind_reconstruction_A.md (evidence only, never proof).

1. Lemma 1: P_e(f) = -E(h,f) for a random discrete measure (diagonal removed), bounded h.
2. Lemma 4: the algebraic identity behind (1.3),
   E(v, w phi^2) = -J - E(w phi, w phi) + Q   for arbitrary v >= 0, w = (t-v)_+.
3. Lemma 5 (growth lemma): on finite pieces of disconnected AD-regular sets, solve the discrete
   equation E(u,f) = 0 for f supported in B(0,R), with exterior data in [-1,1] chosen to make the
   oscillation inside as large as possible, and print the oscillation in B(0,R/2).
"""
import itertools
import numpy as np

rng = np.random.default_rng(20261221)


def kernel(X, s):
    D = np.linalg.norm(X[:, None, :] - X[None, :, :], axis=2)
    np.fill_diagonal(D, 1.0)
    k = D ** (-s - 1.0)
    np.fill_diagonal(k, 0.0)
    return k


def E(u, f, k, m):
    du = u[:, None] - u[None, :]
    df = f[:, None] - f[None, :]
    return 0.5 * np.einsum("ij,ij,ij,i,j->", du, df, k, m, m)


def check_identities():
    N, d, s = 400, 3, 1.5
    X = rng.uniform(-1, 1, size=(N, d)) * np.array([6.0, 6.0, 0.7])
    m = rng.uniform(0.1, 1.0, size=N)
    k = kernel(X, s)
    h = X[:, 2]
    r = np.linalg.norm(X, axis=1)
    f = np.maximum(1 - r / 2, 0) * (X[:, 0] + 0.3 * X[:, 1] ** 2 - 0.4)
    psi = np.clip(4 - r, 0, 1)  # = 1 on B(0,3), a neighbourhood of supp f
    A = (h[:, None] - h[None, :]) * k  # <K(x-y),e>, x = row, y = column
    first = np.einsum("ij,ij,i,j->", A, 0.5 * (f[None, :] * psi[:, None] - psi[None, :] * f[:, None]), m, m)
    second = np.einsum("ij,j,i,i,j->", A, f, 1 - psi, m, m)
    P = first + second
    print("Lemma 1: P_e(f) = %.12f, -E(h,f) = %.12f" % (P, -E(h, f, k, m)))

    v = rng.uniform(0, 2, size=N)
    t = 0.7
    w = np.maximum(t - v, 0)
    phi = np.clip(2 - r / 2, 0, 1)
    J = np.einsum("i,j,j,ij,i,j->", np.maximum(v - t, 0), w, phi ** 2, k, m, m)
    dphi2 = (phi[:, None] - phi[None, :]) ** 2
    Q = 0.5 * np.einsum("i,j,ij,ij,i,j->", w, w, dphi2, k, m, m)
    print("Lemma 4: E(v,w phi^2) = %.12f, -J - E(w phi,w phi) + Q = %.12f"
          % (E(v, w * phi ** 2, k, m), -J - E(w * phi, w * phi, k, m) + Q))


def cantor(level, dim):
    """Points (left ends) of the Cantor set of dimension dim < 1 in [0,1), 2^level points."""
    lam = 2.0 ** (-1.0 / dim)
    pts = np.array([0.0])
    for _ in range(level):
        pts = np.concatenate([lam * pts, lam * pts + (1 - lam)])
    return np.sort(pts)


def growth(X, s, R, tag):
    """Worst oscillation of a discrete harmonic function in B(0,R/2), exterior data in [-1,1].

    u(x) = sum_y H(x,y) g(y) with the discrete Poisson kernel H; for two points x,x' the largest
    u(x)-u(x') over |g| <= 1 is the l^1 distance of H(x,.) and H(x',.), at most 2."""
    m = np.ones(len(X)) / len(X)
    k = kernel(X, s) * m[None, :]
    r = np.linalg.norm(X, axis=1)
    inn, out = np.where(r < R)[0], np.where(r >= R)[0]
    L = np.diag(k.sum(1)) - k
    H = np.linalg.solve(L[np.ix_(inn, inn)], k[np.ix_(inn, out)])
    core = np.where(r[inn] < R / 2)[0]
    if len(core) > 60:
        core = rng.choice(core, 60, replace=False)
    osc = max(np.abs(H[a] - H[b]).sum() for a, b in itertools.combinations(core, 2))
    print("%s: s = %.3f, inside %d, outside %d, worst osc in B(R/2) = %.4f (trivial bound 2)"
          % (tag, s, len(inn), len(out), osc))


if __name__ == "__main__":
    check_identities()
    # product of three Cantor sets: totally disconnected, dimension s = 3*0.5 = 1.5 (transient case s > 1)
    c = cantor(4, 0.5) - 0.0
    X = np.array(list(itertools.product(c, c, c)))
    X = X - X[0]
    for R in (0.3, 0.6, 0.9):
        growth(X, 1.5, R, "Cantor^3, dim 1.5, R=%.1f" % R)
    c2 = cantor(5, 0.4)
    g = np.linspace(0, 1, 40)
    X = np.array(list(itertools.product(g, c2)))
    X = X - X[0]
    for R in (0.3, 0.6):
        growth(X, 1.4, R, "line x Cantor, dim 1.4, R=%.1f" % R)
