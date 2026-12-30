# Curated by Paata Ivanisvili
"""Numerical tests of the exact identities used in the proof of A1 (s = 1, K(x) = x/|x|^2).

T1  pointwise symmetrization with a direction e
T2  integrated identities for discrete measures, with the diagonal terms written out
    (for measures with bounded density the diagonal terms vanish)
T3  inversion identity |K(a)-K(b)| = |a-b|/(|a||b|)
"""
import numpy as np

rng = np.random.default_rng(20261229)


def K(v):
    return v / np.sum(v * v, axis=-1, keepdims=True)


def menger2(x, y, z):
    """square of the Menger curvature, from side lengths (Heron)"""
    a = np.linalg.norm(y - z, axis=-1)
    b = np.linalg.norm(x - z, axis=-1)
    c = np.linalg.norm(x - y, axis=-1)
    g = np.sum((y - x) ** 2, -1) * np.sum((z - x) ** 2, -1) - np.sum((y - x) * (z - x), -1) ** 2
    return 4 * g / (a * b * c) ** 2


def proj_len2(e, x, y, z):
    """|pi_P e|^2, P = span(y-x, z-x)"""
    u = y - x
    u = u / np.linalg.norm(u, axis=-1, keepdims=True)
    w = z - x
    w = w - np.sum(w * u, -1, keepdims=True) * u
    w = w / np.linalg.norm(w, axis=-1, keepdims=True)
    return np.sum(e * u, -1) ** 2 + np.sum(e * w, -1) ** 2


def cyc(f):
    """sum of f(x,y)f(x,z) over the three base points"""
    return lambda x, y, z: f(x, y) * f(x, z) + f(y, z) * f(y, x) + f(z, x) * f(z, y)


print("T1: max relative error of Sum_cyc (e.K)(e.K) = |pi_P e|^2 c^2/4 and Sum_cyc K.K = c^2/2")
for d in range(2, 8):
    n = 200000
    x, y, z, e = (rng.normal(size=(n, d)) for _ in range(4))
    e /= np.linalg.norm(e, axis=-1, keepdims=True)
    lhs = cyc(lambda p, q: np.sum(e * K(p - q), -1))(x, y, z)
    c2 = menger2(x, y, z)
    rhs = proj_len2(e, x, y, z) * c2 / 4
    tot = (
        np.sum(K(x - y) * K(x - z), -1)
        + np.sum(K(y - z) * K(y - x), -1)
        + np.sum(K(z - x) * K(z - y), -1)
    )
    scale = sum(
        1 / (np.linalg.norm(p - q, axis=-1) * np.linalg.norm(p - r, axis=-1))
        for p, q, r in ((x, y, z), (y, z, x), (z, x, y))
    )
    print(
        f"  d={d}: directional {np.max(np.abs(lhs - rhs) / scale):.2e},"
        f" total {np.max(np.abs(tot - c2 / 2) / scale):.2e},"
        f" max |pi_P e|^2 = {np.max(proj_len2(e, x, y, z)):.6f}"
    )

print("T2: discrete measures, N = 60 points in R^d, weights w = m*phi (diagonal terms j = k included)")
for d in (2, 3, 5):
    N = 60
    X = rng.normal(size=(N, d))
    m = rng.random(N)
    phi = rng.random(N)
    f = rng.random(N)
    D = X[:, None, :] - X[None, :, :]
    r2 = np.sum(D * D, -1)
    np.fill_diagonal(r2, 1.0)
    KK = D / r2[..., None]  # zero on the diagonal
    e = rng.normal(size=d)
    e /= np.linalg.norm(e)
    w = m * phi
    G = np.einsum("ijk,j->ik", KK, w)  # R(phi mu) at the points
    Gf = np.einsum("ijk,j->ik", KK, m * f)
    I, J, L = np.meshgrid(range(N), range(N), range(N), indexing="ij")
    mask = (I != J) & (J != L) & (I != L)
    I, J, L = I[mask], J[mask], L[mask]
    c2 = menger2(X[I], X[J], X[L])
    pe = proj_len2(e, X[I], X[J], X[L])
    # directional identity
    lhs = np.sum(w * (G @ e) ** 2)
    diag = np.einsum("i,j,ij->", w, w**2, (KK @ e) ** 2)
    rhs = np.sum(pe * c2 * w[I] * w[J] * w[L]) / 12 + diag
    # total identity
    lhs2 = np.sum(w * np.sum(G**2, -1))
    diag2 = np.einsum("i,j,ij->", w, w**2, np.sum(KK**2, -1))
    rhs2 = np.sum(c2 * w[I] * w[J] * w[L]) / 6 + diag2
    # virial identity: int R(phi mu).x phi dmu = (1/2)(int phi dmu)^2 - (1/2) sum w^2
    lhs3 = np.sum(w * np.sum(G * X, -1))
    rhs3 = 0.5 * (np.sum(w) ** 2 - np.sum(w**2))
    # mixed identity: (1/2) int c^2 f phi phi = int |R(phi mu)|^2 f + 2 int R(f mu).R(phi mu) phi
    lhs4 = 0.5 * np.sum(c2 * (m * f)[I] * w[J] * w[L])
    d1 = np.einsum("i,j,ij->", m * f, w**2, np.sum(KK**2, -1))
    d2 = np.einsum("i,j,ij->", w, m * f * w, np.sum(KK**2, -1))
    rhs4 = np.sum(m * f * np.sum(G**2, -1)) + 2 * np.sum(w * np.sum(Gf * G, -1)) - d1 - 2 * d2
    # antisymmetry
    asym = np.abs(np.sum(w[:, None] * G, 0)).max()
    print(
        f"  d={d}: directional {abs(lhs / rhs - 1):.1e}, total {abs(lhs2 / rhs2 - 1):.1e},"
        f" virial {abs(lhs3 / rhs3 - 1):.1e}, mixed {abs(lhs4 / rhs4 - 1):.1e}, antisymmetry {asym:.1e}"
    )

print("T3: inversion identity, max relative error")
for d in (2, 3, 6):
    a, b = rng.normal(size=(100000, d)), rng.normal(size=(100000, d))
    l = np.linalg.norm(K(a) - K(b), axis=-1)
    r = np.linalg.norm(a - b, axis=-1) / (np.linalg.norm(a, axis=-1) * np.linalg.norm(b, axis=-1))
    print(f"  d={d}: {np.max(np.abs(l / r - 1)):.1e}")
