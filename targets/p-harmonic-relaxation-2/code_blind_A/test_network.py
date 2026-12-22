# Curated by Paata Ivanisvili
"""Checks of the inequalities inside the proof of the elliptic estimate, p > 2.

For h (p-harmonic, boundary data of many scales) and the barrier g (g - Mg = eta = 1):
  secant conductances c(e), top set A = {w >= M/2}, potential psi with unit current,
  (5.5)  M/2 <= sum psi lambda
  (5.8)  R (M/n)^(p-2) / n                               bounded
  (5.12) sum psi(u) c(u) / (n^2 D^theta)                 bounded
  (5.9)  Q^((p-2)/(p-1)) r / (m_r + 1), Q <= inflow + sources of {psi > r}, both flows
"""
import sys
import time
import numpy as np
from prelax import solve, random_graph, lollipop, path
from test_elliptic import chain_with_clique, theta


def phi(x, p):
    return np.sign(x) * np.abs(x) ** (p - 1)


def analyse(G, b, p):
    n, N = G.n, G.N
    h, r1, _ = solve(G, b, p, 0.0, maxit=500)
    g, r2, _ = solve(G, b, p, 1.0, f0=h[:n], maxit=500)
    if r2 > 1e-5 or r1 > 1e-9 * max(1e-300, np.abs(b).max()):
        return None
    w = g - h
    w[n:] = 0
    M = w.max()
    E = np.array([(a, c) for a, c in G.edges if a < n], dtype=int)
    dg = g[E[:, 0]] - g[E[:, 1]]
    dh = h[E[:, 0]] - h[E[:, 1]]
    dw = w[E[:, 0]] - w[E[:, 1]]
    # secant slope by quadrature-free formula where possible
    F = phi(dg, p) - phi(dh, p)
    s = np.abs(dg) + np.abs(dh)
    small = np.abs(dw) <= 1e-6 * s
    c = np.where(small, (p - 1) * np.abs(dh) ** (p - 2), F / np.where(dw == 0, 1, dw))
    c = np.abs(c)
    F = np.where(small, c * dw, F)
    A = np.where(w[:n] >= M / 2)[0]
    L = np.zeros((n, n))
    for (a, d), ce in zip(E, c):
        L[a, a] += ce
        if d < n:
            L[d, d] += ce
            L[a, d] -= ce
            L[d, a] -= ce
    free = np.setdiff1d(np.arange(n), A)
    psi = np.zeros(N)
    psi[A] = 1.0
    if len(free):
        psi[free] = np.linalg.lstsq(L[np.ix_(free, free)], -L[np.ix_(free, A)].sum(axis=1), rcond=None)[0]
    cur = (L[A] @ psi[:n]).sum()
    if not cur > 0:
        return None
    psi /= cur
    R = 1 / cur
    lam = np.zeros(N)
    np.add.at(lam, E[:, 0], F)
    np.add.at(lam, E[:, 1], -F)
    cu = np.zeros(N)
    np.add.at(cu, E[:, 0], c)
    np.add.at(cu, E[:, 1], c)
    out = {"5.5": 2 * (psi[:n] * lam[:n]).sum() / M,
           "3.1": M / (n ** 2 * G.D ** theta(p)),
           "5.8": R * (M / n) ** (p - 2) / n,
           "5.12": (psi[:n] * cu[:n]).sum() / (n ** 2 * G.D ** theta(p))}
    q59 = 0
    for flow, k in ((phi(dh, p), h), (F, w)):
        div = np.zeros(N)
        np.add.at(div, E[:, 0], flow)
        np.add.at(div, E[:, 1], -flow)
        for r in np.unique(psi[:n]):
            for rr in (0.999999 * r,):
                if rr <= 0 or rr >= R:
                    continue
                V = psi > rr
                a, d = E[:, 0], E[:, 1]
                # flow positive from a to d
                inflow = flow[(~V[a]) & V[d] & (flow > 0)].sum() - flow[V[a] & (~V[d]) & (flow < 0)].sum()
                src = np.maximum(div[:n][V[:n]], 0).sum() if k is w else 0.0
                Q = inflow + src
                m = ((psi > rr / 2) & (psi <= rr)).sum()
                q59 = max(q59, Q ** ((p - 2) / (p - 1)) * rr / (m + 1))
    out["5.9"] = q59
    return out


def main():
    rng = np.random.default_rng(99)
    budget = float(sys.argv[1]) if len(sys.argv) > 1 else 120
    for p in (2.2, 2.6, 3.0, 4.0):
        t0 = time.time()
        best = {}
        low = 9e9
        cnt = 0
        while time.time() - t0 < budget / 4:
            n = int(rng.integers(2, 16))
            kind = rng.integers(5)
            if kind == 0 and n >= 4:
                G = chain_with_clique(n, max(2, n // 2))
            elif kind == 1:
                G = lollipop(n, max(2, n // 2))
            elif kind == 2:  # many boundary vertices, large boundary degrees
                G = random_graph(rng, n, 150, rng.choice([0, 0.5, 1.0]), rng.choice([0, 0.02, 0.3]))
            else:
                G = random_graph(rng, n, int(rng.integers(1, 6)), rng.choice([0, 0.1, 0.5, 1.0]), rng.choice([0, 0.05, 0.3]))
            b = rng.choice([-1, 1], G.N - n) * 10.0 ** rng.uniform(-2, 4, G.N - n)
            o = analyse(G, b, p)
            if o is None:
                continue
            cnt += 1
            low = min(low, o["5.5"])
            for k in ("3.1", "5.8", "5.9", "5.12"):
                best[k] = max(best.get(k, 0), o[k])
        print("p=%.1f  %d cases:  min of 2 sum(psi lambda)/M = %.4f (claim >= 1);" % (p, cnt, low),
              "  ".join("max (%s) = %.3f" % (k, v) for k, v in best.items()), flush=True)


if __name__ == "__main__":
    main()
