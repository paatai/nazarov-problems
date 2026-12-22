# Curated by Paata Ivanisvili
"""Numerical check of the construction in Theorem B on a finite tree (evidence only, no proof uses it).

Binary tree of depth n (even), points x(w) = sum_l w_l rho_{l-1}(w), rho_l = rho_{l-1} * lamF (l odd), rho_{l-1} * lam[w_l] (l even).
kappa_l = 2^(l-1) rho_{l-1}; a0 = sum over even l of kappa_l^(1/2) (w_l - 1/2), a1 the same over odd l.
k(x,y) = (a0(x)-a0(y))^2 + 2 (a1(x)-a1(y)) (g(x)-g(y)), where g is the solution of X1 = 0, X = kernel k(x,y)/(2 sin((x-y)/2)).
Printed: max |X1|, size of g_m relative to gamma_m, norm of X on L^2, rank of k, and the numbers
E(N) = double mean of k(x,y) G_N(x-y) for many N (they should be almost constant in the middle range).
"""
import numpy as np

np.seterr(divide="ignore", invalid="ignore")


def tree(n, d, lamF, lam):
    M = 2 ** n
    w = ((np.arange(M)[:, None] >> np.arange(n - 1, -1, -1)) & 1).astype(float)
    rho = np.full(M, d, dtype=np.longdouble)
    x, a0, a1 = np.zeros(M, dtype=np.longdouble), np.zeros(M), np.zeros(M)
    kap = []
    for l in range(1, n + 1):
        kl = (2.0 ** (l - 1) * rho).astype(float)
        kap.append(kl)
        x += w[:, l - 1] * rho
        if l % 2 == 0:
            a0 += np.sqrt(kl) * (w[:, l - 1] - 0.5)
            rho = rho * np.where(w[:, l - 1] > 0, lam[1], lam[0])
        else:
            a1 += np.sqrt(kl) * (w[:, l - 1] - 0.5)
            rho = rho * lamF
    return w, x, a0, a1, kap


def run(n, d, lamF, lam, Ns=None):
    w, x, a0, a1, kap = tree(n, d, lamF, lam)
    M = len(x)
    # differences in extended precision
    dx = (x[:, None] - x[None, :]).astype(float)
    D = 2 * np.sin(dx / 2)
    np.fill_diagonal(D, np.inf)
    d0, d1 = a0[:, None] - a0[None, :], a1[:, None] - a1[None, :]
    h = (d0 ** 2 / D).sum(axis=1) / M
    W = d1 / D / M
    np.fill_diagonal(W, 0.0)
    L = np.diag(W.sum(axis=1)) - W
    g = np.linalg.solve(L + np.abs(L).max() * 1e-3 / M, -h / 2)     # rank-one term fixes the constant
    g -= g.mean()
    dg = g[:, None] - g[None, :]
    k = d0 ** 2 + 2 * d1 * dg
    K = k / D
    np.fill_diagonal(K, 0.0)
    X = K / M
    one = np.abs(X.sum(axis=1)).max()
    # martingale differences of g
    rel, cur = [], g.mean() * np.ones(M)
    for m in range(1, n + 1):
        c = g.reshape(2 ** m, -1).mean(axis=1).repeat(2 ** (n - m))
        gm = c - cur
        cur = c
        gam = np.sqrt(kap[m - 1] if m % 2 else kap[m - 2])
        rel.append(np.abs(gm / gam).max())
    nX = np.linalg.norm(X, 2)
    s = np.linalg.svd(k / M, compute_uv=False)
    print(f"n={n} lamF={lamF} lam={lam}: max|X1|={one:.1e}, |g_m|/gamma_m={np.round(rel, 3)}, norm X={nX:.3f}, sv of k={s[:6] / s[0]}")
    if Ns is None:
        Ns = np.unique(np.round(np.exp(np.linspace(0, np.log(20 / (x.max() * (lamF * min(lam)) ** (n // 2))), 240))))
    out = []
    for N in Ns:
        G = np.sin((N + 1) * dx / 2) * np.sin(N * dx / 2) / (N * np.sin(np.where(dx == 0, 1.0, dx) / 2) ** 2)
        np.fill_diagonal(G, 0.0)
        out.append((k * G).mean())
    xi = -np.log(lamF) - 0.5 * (np.log(lam[0]) + np.log(lam[1]))
    print("  leading value of c: pi/(2 E xi) =", round(np.pi / (2 * xi), 4))
    print("  E(N):", " ".join(f"{v:.2f}" for v in out[::4]))
    u = np.log(np.asarray(Ns, float))
    tot = np.sum(0.5 * (np.array(out)[1:] + np.array(out)[:-1]) * np.diff(u))
    print("  integral of E(N) dN/N divided by (number of blocks) * (E xi):", round(tot / (n / 2 * xi), 4))
    return Ns, np.array(out)


if __name__ == "__main__":
    for n in (4, 6, 8):
        run(n, 0.1, 0.05, (0.004, 0.0013))
    for n in (6, 8):
        run(n, 0.1, 0.06, (0.03, 0.0004))
