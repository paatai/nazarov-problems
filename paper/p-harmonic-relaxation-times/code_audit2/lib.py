# Curated by Paata Ivanisvili
# Library of paper audit 2 (paper/p-harmonic-relaxation-times): l^p means, p-harmonic extensions, barriers, graphs.
import numpy as np


def phi(x, p):
    return np.sign(x) * np.abs(x) ** (p - 1)


def mean_p(vals, p):
    """argmin_y sum |y - vals|^p, by bisection (monotone equation (2.3))."""
    lo, hi = vals.min(), vals.max()
    if hi - lo < 1e-300:
        return lo
    for _ in range(80):
        mid = 0.5 * (lo + hi)
        if phi(mid - vals, p).sum() > 0:
            hi = mid
        else:
            lo = mid
        if hi - lo <= 1e-16 * max(1.0, abs(hi)):
            break
    return 0.5 * (lo + hi)


class Graph:
    """vertices 0..N-1, the first n are inner, the rest are boundary vertices; simple graph."""

    def __init__(self, n, nb, edges):
        self.n, self.N = n, n + nb
        E = {tuple(sorted(e)) for e in edges if e[0] != e[1]}
        self.E = sorted(e for e in E if e[0] < n)          # edges inside B are deleted
        self.nbr = [[] for _ in range(self.N)]
        for a, b in self.E:
            self.nbr[a].append(b); self.nbr[b].append(a)
        self.nbr = [np.array(x, int) for x in self.nbr]
        self.EI = [e for e in self.E if e[1] < n]
        self.D = max(1.0, 2 * len(self.EI) / n)

    def ok(self):
        seen = set(range(self.n, self.N)); st = list(seen)
        while st:
            x = st.pop()
            for y in self.nbr[x]:
                if y not in seen:
                    seen.add(y); st.append(y)
        return len(seen) == self.N

    def M(self, f, p):
        g = f.copy()
        for u in range(self.n):
            g[u] = mean_p(f[self.nbr[u]], p)
        return g


def solve(G, bval, lam, p, tol=1e-12, f0=None):
    """F = M F + lam on I, F = bval on B (lam a number or a vector on I): damped Newton for the convex energy-type equation.
    Unknown F on I and, for lam != 0, y = MF; we iterate on G(F) = F - MF - lam with the exact Jacobian of M."""
    n = G.n
    F = np.concatenate([np.full(n, bval.mean()), bval]) if f0 is None else f0.copy()
    lamv = np.full(n, lam, float) if np.isscalar(lam) else np.asarray(lam, float)
    # monotone start: Gauss-Seidel sweeps, then Newton with damping
    best = None
    for it in range(400):
        MF = G.M(F, p)[:n]
        res = F[:n] - MF - lamv
        r = np.abs(res).max()
        if best is None or r < best[0]:
            best = (r, F.copy())
        if r <= tol:
            return F
        J = np.eye(n)
        for u in range(n):
            nb = G.nbr[u]
            d = np.abs(MF[u] - F[nb])
            w = (d + 1e-13) ** (p - 2) if p >= 2 else (d + 1e-9) ** (p - 2)
            s = w.sum()
            w = w / s if s > 0 else np.full(len(nb), 1 / len(nb))
            for v, q in zip(nb, w):
                if v < n:
                    J[u, v] -= q
        step = np.linalg.solve(J, res)
        t = 1.0
        while t > 1e-6:
            F2 = F.copy(); F2[:n] -= t * step
            r2 = np.abs(F2[:n] - G.M(F2, p)[:n] - lamv).max()
            if r2 < r * (1 - 0.1 * t):
                break
            t /= 2
        else:
            # Gauss-Seidel sweep as a fallback
            F2 = F.copy()
            for u in list(range(n)) + list(range(n - 1, -1, -1)):
                F2[u] = mean_p(F2[G.nbr[u]], p) + lamv[u]
        F = F2
    return best[1] if best[0] < 1e-8 else None


# ---------------------------------------------------------------- graphs
def clique_path(m, L):
    """Gamma_1 of Section 8: clique 0..m-1 with x_0 = 0, path x_1..x_{L-1}, boundary x_L."""
    n = m + L - 1
    E = [(i, j) for i in range(m) for j in range(i)]
    pth = [0] + list(range(m, n)) + [n]
    E += list(zip(pth[:-1], pth[1:]))
    return Graph(n, 1, E)


def clique_two_paths(m, L):
    n = m + 2 * (L - 1)
    E = [(i, j) for i in range(m) for j in range(i)]
    a = [0] + list(range(m, m + L - 1)) + [n]
    b = [0] + list(range(m + L - 1, n)) + [n + 1]
    E += list(zip(a[:-1], a[1:])) + list(zip(b[:-1], b[1:]))
    return Graph(n, 2, E)


def path(n):
    return Graph(n, 1, [(i, i + 1) for i in range(n - 1)] + [(0, n)])


def random_graph(rng, nmax=14):
    while True:
        n = int(rng.integers(2, nmax)); nb = int(rng.integers(1, 2 * n))
        pi, pb = rng.choice([0.1, 0.3, 0.6, 1.0]), rng.choice([0.03, 0.1, 0.4])
        E = [(i, j) for i in range(n) for j in range(i) if rng.random() < pi]
        E += [(i, n + b) for i in range(n) for b in range(nb) if rng.random() < pb]
        if rng.random() < 0.7:
            q = rng.permutation(n)
            E += [(int(q[i]), int(q[i + 1])) for i in range(n - 1)]
        for b in range(nb):
            E.append((int(rng.integers(n)), n + b))
        G = Graph(n, nb, E)
        if G.ok():
            return G
