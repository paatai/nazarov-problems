# Curated by Paata Ivanisvili
"""Numerical check of the rank-three version of Theorem B (supplement) on finite trees (evidence only).

Tree as in check_theorem_B.py.  p, q = p - s0 a1 (s0 = 2 / (2 lamF)^(1/2)) with  int Dp Dq / D = 0  (Newton iteration from p = a0);
then c from the triangular system (S.4) of the supplement (fixed point iteration).  k3(w,w') = c(w') - c(w) + p(w) (q(w') - q(w)), rank 3,
X = kernel k3 / D, D = 2 sin((x - x')/2).  Printed: components of E_n = -(symmetric part)1, X1, X^t 1, norm of X, singular values of k3, size of p - a0,
size of c relative to the martingale part, and the double means of k3 G_N (difference of the averages) for many N.
"""
import numpy as np
from check_theorem_B import tree


def run(n, d, lamF, lam):
    w, x, a0, a1, kap = tree(n, d, lamF, lam)
    M = len(x)
    dx = (x[:, None] - x[None, :]).astype(float)
    D = 2 * np.sin(dx / 2)
    np.fill_diagonal(D, np.inf)
    s0 = 2 / np.sqrt(2 * lamF)
    diff = lambda f: f[:, None] - f[None, :]
    d1 = diff(a1)
    p = a0.copy()
    one = np.ones(M)
    for it in range(12):
        dp = diff(p)
        F = (dp * (dp - s0 * d1) / D).sum(1) / M
        W = (2 * dp - s0 * d1) / D / M
        J = np.diag(W.sum(1)) - W
        step = np.linalg.solve(J + np.abs(J).max() * 1e-3 / M, -F)
        step -= step.mean()
        p = p + step
        if np.abs(F).max() < 1e-9:
            break
    q = p - s0 * a1
    dp, dq = diff(p), diff(q)
    # level of the first difference
    lev = np.zeros((M, M), dtype=int)
    for l in range(n, 0, -1):
        lev[w[:, l - 1][:, None] != w[:, l - 1][None, :]] = l
    ex = lambda f, m: f.reshape(2 ** m, -1).mean(1).repeat(2 ** (n - m))
    c0 = np.zeros(M)                                   # martingale part  - sum P_{j-1} q_j
    for m in range(1, n + 1):
        c0 -= ex(p, m - 1) * (ex(q, m) - ex(q, m - 1))
    psi = [np.zeros(M) for _ in range(n)]
    sgn = [2 * w[:, l - 1] - 1 for l in range(1, n + 1)]
    for it in range(40):
        c = c0 + sum(sgn[m] * kap[m] * psi[m] for m in range(n))
        SD = (diff(c) + 0.5 * (p[:, None] + p[None, :]) * dq) / D / M
        e = [None] + [np.where(lev == l, SD, 0).sum(1) for l in range(1, n + 1)]
        E, worst = np.zeros(M), 0.0
        upd = []
        for m in range(n):
            if m > 0:
                E = E + e[m]
            r = ex(e[m + 1], m) + (ex(E, m) - ex(E, m - 1) if m > 0 else 0)
            upd.append(r)
            worst = max(worst, np.abs(r).max())
        psi = [a - b for a, b in zip(psi, upd)]
        if worst < 1e-11:
            break
    Etot = sum(e[1:])
    comp = [np.abs(ex(Etot, m) - (ex(Etot, m - 1) if m else 0)).max() for m in range(n + 1)]
    print("  components of E_n (levels 0..n):", " ".join(f"{v:.1e}" for v in comp), " max|psi| =", round(max(np.abs(a).max() for a in psi), 3))
    k3 = -diff(c) - p[:, None] * dq
    X = k3 / D / M
    r1, r2 = X @ one, X.T @ one
    sv = np.linalg.svd(k3 / M, compute_uv=False)
    print(f"n={n} lamF={lamF} lam={lam}: |X1|={np.linalg.norm(r1)/M**.5:.1e} |X^t1|={np.linalg.norm(r2)/M**.5:.1e} "
          f"norm X={np.linalg.norm(X, 2):.3f}  sv(k3)={sv[:4]/sv[0]}  |p-a0|/|a0|={np.linalg.norm(p-a0)/np.linalg.norm(a0):.3f}")
    Ns = np.unique(np.round(np.exp(np.linspace(0, np.log(20 / (x.max() * (lamF * min(lam)) ** (n // 2))), 60)).astype(float)))
    out = []
    for N in Ns:
        G = np.sin((N + 1) * dx / 2) * np.sin(N * dx / 2) / (N * np.sin(np.where(dx == 0, 1.0, dx) / 2) ** 2)
        np.fill_diagonal(G, 0.0)
        out.append((k3 * G).mean())
    print("  mean of k3 G_N:", " ".join(f"{v:.2f}" for v in out))


if __name__ == "__main__":
    for n in (2, 4, 6, 8):
        run(n, 0.1, 0.05, (0.004, 0.0013))
    for n in (4, 6):
        run(n, 0.1, 0.06, (0.03, 0.0004))
