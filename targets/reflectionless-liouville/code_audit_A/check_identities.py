"""Sanity checks for the audit of reflectionless-liouville (evidence only, not proof).
1. Identity (2.2): pairing with psi and tail = - Dirichlet form (random finite point masses, any psi = 1 on supp f).
2. Algebraic identity behind the short energy argument (levels k, w=(k-u)_+, z=(u-k)_+).
3. Two and three parallel planes: the normal component of the field is not constant (consistent with Theorem A).
4. Growth lemma: harmonic functions of the order-1 form on a lattice (dimension s = n = 2) with data in [0,1] outside a ball:
   ratio  int_{B_R} w_k / (k int_{B_2R} w_k)  stays bounded in R and k.
"""
import numpy as np
rng = np.random.default_rng(1)

# 1. pairing identity
for (d, s) in [(2, 1.0), (3, 2.0), (3, 0.5), (3, 1.7), (4, 2.0)]:
    N = 60
    X = rng.normal(size=(N, d)); m = rng.uniform(0.1, 1, N)
    e = rng.normal(size=d); e /= np.linalg.norm(e)
    D = np.linalg.norm(X[:, None] - X[None], axis=2); np.fill_diagonal(D, 1.0)
    J = D ** (-s - 1); np.fill_diagonal(J, 0)
    v = X @ e
    Ke = (v[:, None] - v[None]) * J            # K(x-y).e, x=row, y=col
    supp = np.linalg.norm(X, axis=1) < 1.5
    f = np.where(supp, rng.normal(size=N), 0.0)
    f[supp] -= (f * m).sum() / m[supp].sum()
    psi = np.where(supp, 1.0, rng.uniform(0, 1, N))
    MM = m[:, None] * m[None]
    I = (Ke * 0.5 * (f[None] * psi[:, None] - psi[None] * f[:, None]) * MM).sum()
    II = ((Ke * f[None] * m[None]).sum(1) * (1 - psi) * m).sum()
    E = 0.5 * ((v[:, None] - v[None]) * (f[:, None] - f[None]) * J * MM).sum()
    print("pairing+form", d, s, I + II, -E, abs(I + II + E) < 1e-9)

    # 2. algebraic identity
    u = (v - v.min()) / (v.max() - v.min()); k = 0.2
    w = np.maximum(k - u, 0); z = np.maximum(u - k, 0); th = rng.uniform(0, 1, N)
    lhs = (u[:, None] - u[None]) * ((w * th**2)[:, None] - (w * th**2)[None])
    A = ((w * th)[:, None] - (w * th)[None]) ** 2
    B = w[:, None] * w[None] * (th[:, None] - th[None]) ** 2
    C = z[:, None] * (w * th**2)[None] + z[None] * (w * th**2)[:, None]
    print("  level identity max error", np.abs(lhs - (-A + B - C)).max())

# 3. finitely many parallel n-planes a_i + R^n with weights: field at plane i is c * sum_j m_j (a_i-a_j)/|a_i-a_j|
for trial in range(3):
    a = rng.normal(size=(5, 2)); mm = rng.uniform(.2, 1, 5)
    F = np.array([sum(mm[j] * (a[i] - a[j]) / np.linalg.norm(a[i] - a[j]) for j in range(5) if j != i) for i in range(5)])
    print("parallel planes: spread of the field", np.ptp(F, axis=0))

# 4. growth lemma on Z^2, order-1 form J=|x-y|^{-3}
def test(L, R, seed):
    g = np.arange(-L, L + 1); P = np.array([(a, b) for a in g for b in g], float)
    r = np.linalg.norm(P, axis=1); n = len(P)
    D = np.linalg.norm(P[:, None] - P[None], axis=2); np.fill_diagonal(D, 1); J = D ** -3.0; np.fill_diagonal(J, 0)
    inside = r <= 2 * R + 1e-9
    rg = np.random.default_rng(seed)
    data = (rg.uniform(size=n) < 0.5).astype(float) if seed % 2 else (P[:, 0] > 0).astype(float)
    Lap = np.diag(J.sum(1)) - J
    u = data.copy()
    ii = np.where(inside)[0]; oo = np.where(~inside)[0]
    u[ii] = np.linalg.solve(Lap[np.ix_(ii, ii)], J[np.ix_(ii, oo)] @ data[oo])
    out = []
    for k in (0.25, 0.1, 0.05):
        w = np.maximum(k - u, 0)
        a, b = w[r <= R].sum(), w[r <= 2 * R].sum()
        out.append((k, a / (k * b) if b > 0 else 0.0))
    return u[ii].min(), out
for R in (4, 6, 8):
    for seed in (0, 1):
        print("growth lemma R=%d" % R, seed, test(26, R, seed))
