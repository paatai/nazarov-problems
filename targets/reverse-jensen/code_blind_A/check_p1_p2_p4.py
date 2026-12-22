"""Evidence (not proof) for P1, P2, P4: finite symmetric chains with an ultrametric Green matrix.

If rho is an ultrametric with 0 < rho(i,i) <= min_j rho(i,j), then G = 1/rho is the Green matrix of a
symmetric chain with killing (inverse of a diagonally dominant M-matrix).  We
  * scale q so that ||T|| = r,
  * form the potential kernel of the chain conditioned to hit y,
        U(w,z) = G(w,z) q(z) G(z,y) / G(w,y) = mu(z)/d(w,z),
        d(w,z) = G(w,y) G(z,y) / G(w,z),  mu(z) = G(z,y)^2 q(z),
  * compare log E_{x,y}[exp A] = log (I-U)^{-1} 1 (x) with E_{x,y}[A] = U 1 (x),
  * test every inequality of the written proof: (2.1) Hoelder, (2.3)-(2.5) and the final product.
P4: a subset V with ||T_V|| = r although ||T|| > 1.
"""
import numpy as np

rng = np.random.default_rng(174)


def random_tree_ultrametric(depth, branching, ratio, jitter):
    """Leaves of a tree; distance = height of the last common ancestor."""
    n = branching ** depth
    lev = np.arange(n)
    rho = np.zeros((n, n))
    heights = {}
    for k in range(1, depth + 1):
        anc = lev // branching ** k
        prev = lev // branching ** (k - 1)
        for a in range(branching ** (depth - k)):
            heights[(k, a)] = ratio ** k * np.exp(jitter * rng.random())
        same = (anc[:, None] == anc[None, :]) & (prev[:, None] != prev[None, :])
        h = np.array([heights[(k, a)] for a in anc])
        rho = np.where(same, h[:, None], rho)
    diag = np.array([np.min(rho[i][np.arange(n) != i]) for i in range(n)])
    rho[np.arange(n), np.arange(n)] = diag * rng.uniform(0.2, 1.0, n)
    return rho


def caterpillar_ultrametric(n, ratio):
    """d(i,j) = ratio^max(i,j): one point on every scale (long chains of scales)."""
    i = np.arange(n)
    m = np.maximum(i[:, None], i[None, :]).astype(float)
    return ratio ** m


def opnorm(G, q):
    s = np.sqrt(q)
    return np.linalg.norm(s[:, None] * G * s[None, :], 2)


def quasi_const(d):
    n = d.shape[0]
    best = 0.0
    for v in range(n):
        mx = np.maximum(d[:, v][:, None], d[v, :][None, :])
        best = max(best, np.max(d / mx))
    return best


def expmoment(U, beta):
    """E_w exp(int beta dA) = (I - U diag(beta))^{-1} 1; None if the spectral radius is >= 1."""
    M = U * beta[None, :]
    if np.max(np.abs(np.linalg.eigvals(M))) >= 1 - 1e-12:
        return None
    return np.linalg.solve(np.eye(U.shape[0]) - M, np.ones(U.shape[0]))


def test_steps(U, mu, d, K, gamma, Sigma, x):
    """Check (2.1), (2.3), (2.4)+(2.5), and the product bound for the starting point x.  Returns worst slack (<= 1 is fine)."""
    n = len(mu)
    N = 2
    while gamma * (1 - 1 / N) < 1 - 1e-15:
        N += 1
    worst = 0.0
    dx = d[x]
    k = np.ceil(np.log(dx) / np.log(K) - 1e-12).astype(int)     # shell index: K^(k-1) < d <= K^k
    u = np.sum(mu / dx)
    full = expmoment(U, np.ones(n))[x]
    logprod = 0.0
    for i in range(N):
        good = (k - i) % N != 0
        block = np.floor_divide(k - i, N)
        js = np.unique(block[good]) if good.any() else []
        D = np.zeros(n)
        psi_prev = np.ones(n)
        for j in js:
            Wj = good & (block == j)
            Dprev = D > 0
            D = np.where(Wj, 1.0, D)
            psi = expmoment(U, gamma * D)
            g = np.where(Wj, psi, 0.0)
            Ug = U @ g
            S = max(Ug[x], np.max(Ug[Dprev]) if Dprev.any() else 0.0)
            worst = max(worst, psi[x] / (psi_prev[x] * (1 + gamma * S)))
            s = K ** (N * (j + 1) + i - 1.0)
            B = np.sum(mu[dx <= s * (1 + 1e-12)])
            worst = max(worst, S / (K ** N / s * np.sum(g * mu)))
            worst = max(worst, np.sum(g * mu) / (Sigma * B))
            psi_prev = psi
        val = psi_prev[x]
        worst = max(worst, val / np.exp(min(700, 4 / 3 * gamma * Sigma * K ** N * u)))
        logprod += np.log(val) / N
    worst = max(worst, full / np.exp(logprod))
    return worst


def run(name, rho, r, q_kind):
    n = rho.shape[0]
    G = 1 / rho
    L = np.linalg.inv(G)
    off = L - np.diag(np.diag(L))
    assert off.max() < 1e-8 * np.abs(L).max() and (L.sum(1) > -1e-8 * np.abs(L).max()).all(), "not a Green matrix"
    if q_kind == "random":
        q = rng.random(n) ** 4
    elif q_kind == "critical":           # q ~ 1/(size of the finest scale): many scales contribute equally
        q = np.array([rho[i, i] for i in range(n)]) * (0.5 + rng.random(n))
    elif q_kind == "caterpillar":
        q = np.diag(rho).copy()
    q *= r / opnorm(G, q)
    ratios, worst, umax, supu = [], 0.0, 0.0, 0.0
    ys = range(n) if n <= 30 else rng.choice(n, 12, replace=False)
    for y in ys:
        h = G[:, y]
        d = np.outer(h, h) / G
        mu = h ** 2 * q
        U = mu[None, :] / d
        u = U.sum(1)
        F = expmoment(U, np.ones(n))
        ratios.append(np.max(np.log(F) / u))
        umax = max(umax, u.max())
        K = max(2.0, quasi_const(d))
        gamma = 2 / (1 + r)
        Sigma = 1 / (1 - gamma * r)
        s = np.sqrt(mu)
        assert np.linalg.norm(s[:, None] * U / s[None, :], 2) < r + 1e-9        # (3.3)
        xs = range(n) if n <= 30 else rng.choice(n, 12, replace=False)
        for x in xs:
            worst = max(worst, test_steps(U, mu, d, K, gamma, Sigma, x))
    print(f"{name:34s} n={n:4d} ||T||={r:.2f}  max E[A]={umax:8.3f}  max log E[e^A]/E[A]={max(ratios):7.3f}  "
          f"worst slack of the proof's inequalities={worst:.6f}")
    return max(ratios), worst


def run_p4(rho, r, name):
    n = rho.shape[0]
    G = 1 / rho
    L = np.linalg.inv(G)
    q = np.array([rho[i, i] for i in range(n)]) * (0.5 + rng.random(n))
    V = rng.random(n) < 0.6
    idx = np.where(V)[0]
    GV = np.linalg.inv(L[np.ix_(idx, idx)])
    q *= r / opnorm(GV, q[idx])
    full = opnorm(G, q)
    best, umax = 0.0, 0.0
    for y in range(n):
        h = G[:, y]
        UV = GV * (q[idx] * h[idx])[None, :] / h[idx][:, None]
        F = np.linalg.solve(np.eye(len(idx)) - UV, np.ones(len(idx)))
        u = (G[np.ix_(idx, idx)] * (q[idx] * h[idx])[None, :] / h[idx][:, None]).sum(1)
        assert (F >= 1 - 1e-9).all()
        best = max(best, np.max(np.log(F) / u))
        umax = max(umax, u.max())
    print(f"P4 {name:31s} n={n:4d} ||T_V||={r:.2f} ||T||={full:.3f}  max mean={umax:8.3f}  max log E/mean={best:7.3f}")


def run_nonsymmetric(rho, r, name):
    """P1 as stated: a NON-symmetric chain, killed on leaving a random set V, so that its potential kernel U is only
    dominated by mu(z)/d(w,z) with a non-symmetric quasi-metric d; the L2 norm is that of U, not of 1/d."""
    n = rho.shape[0]
    L0 = np.linalg.inv(1 / rho)
    W = np.maximum(-(L0 - np.diag(np.diag(L0))), 0) * rng.uniform(0.4, 1.6, (n, n))
    kill = np.maximum(L0.sum(1), 1e-3 * np.diag(L0)) * rng.uniform(0.5, 1.5, n)
    L = np.diag(W.sum(1) + kill) - W
    G = np.linalg.inv(L)
    assert (G > 0).all()
    q = np.array([rho[i, i] for i in range(n)]) * (0.5 + rng.random(n))
    idx = np.where(rng.random(n) < 0.75)[0]
    m = len(idx)
    UV = np.linalg.inv(L[np.ix_(idx, idx)]) * q[idx][None, :]
    s = np.sqrt(q[idx])
    c = r / np.linalg.norm(s[:, None] * UV / s[None, :], 2)
    q, UV = q * c, UV * c
    mu, d = q[idx], (1 / G)[np.ix_(idx, idx)]
    assert (UV <= mu[None, :] / d * (1 + 1e-9)).all()
    K = max(2.0, quasi_const(d))
    gamma = 2 / (1 + r)
    s = np.sqrt(mu)
    Sig = np.linalg.norm(s[:, None] * np.linalg.inv(np.eye(m) - gamma * UV) / s[None, :], 2)
    worst = max(test_steps(UV, mu, d, K, gamma, Sig, x) for x in range(m))
    F = np.linalg.solve(np.eye(m) - UV, np.ones(m))
    u = (mu[None, :] / d).sum(1)
    asym = np.max(np.maximum(G / G.T, G.T / G))
    print(f"P1 {name:20s} n={n:4d} |V|={m:3d} ||U||={r:.2f} K={K:6.2f} max G(u,w)/G(w,u)={asym:6.2f}  max mean={u.max():7.3f}  "
          f"max log E/mean={np.max(np.log(F) / u):6.3f}  worst slack={worst:.6f}")


if __name__ == "__main__":
    for r in (0.3, 0.6, 0.8):
        run_nonsymmetric(random_tree_ultrametric(6, 2, 4.0, 0.5), r, "random tree")
        run_nonsymmetric(caterpillar_ultrametric(24, 3.0), r, "caterpillar")
    for r in (0.3, 0.6, 0.8):
        run("random tree, random q", random_tree_ultrametric(5, 2, 2.5, 0.5), r, "random")
        run("random tree, critical q", random_tree_ultrametric(7, 2, 3.0, 0.3), r, "critical")
        run("ternary tree, critical q", random_tree_ultrametric(4, 3, 4.0, 0.3), r, "critical")
        run("caterpillar (one point per scale)", caterpillar_ultrametric(24, 2.0), r, "caterpillar")
    for r in (0.3, 0.6, 0.8):
        run_p4(random_tree_ultrametric(6, 2, 2.0, 0.5), r, "random tree")
        run_p4(random_tree_ultrametric(4, 3, 3.0, 0.5), r, "ternary tree")
