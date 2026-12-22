# Curated by Paata Ivanisvili
"""Common tools: the l^p-relaxation update on finite graphs with boundary.

Vertices 0..n-1 are interior, n..N-1 are boundary vertices.
A graph is stored as a padded neighbour table (only for interior vertices).
"""
import numpy as np


class Graph:
    def __init__(self, n, N, edges):
        self.n, self.N = n, N
        E = set()
        for a, b in edges:
            if a != b:
                E.add((min(a, b), max(a, b)))
        self.edges = sorted(E)
        nb = [[] for _ in range(N)]
        for a, b in self.edges:
            nb[a].append(b)
            nb[b].append(a)
        self.nb = nb
        d = max(len(nb[u]) for u in range(n))
        self.tab = np.zeros((n, d), dtype=int)
        self.mask = np.zeros((n, d), dtype=bool)
        for u in range(n):
            k = len(nb[u])
            self.tab[u, :k] = nb[u]
            self.mask[u, :k] = True
        self.EI = sum(1 for a, b in self.edges if a < n and b < n)
        self.D = max(1.0, 2.0 * self.EI / n)

    def connected(self):
        seen = {0}
        st = [0]
        while st:
            a = st.pop()
            for b in self.nb[a]:
                if b not in seen:
                    seen.add(b)
                    st.append(b)
        return len(seen) == self.N


def pmean_rows(vals, mask, p, iters=200):
    """argmin_y sum |y - vals|^p for every row (bisection, p > 1)."""
    big = np.where(mask, vals, -np.inf).max(axis=1)
    small = np.where(mask, vals, np.inf).min(axis=1)
    if p == 2:
        return (np.where(mask, vals, 0.0)).sum(axis=1) / mask.sum(axis=1)
    lo, hi = small.copy(), big.copy()
    for _ in range(iters):
        mid = 0.5 * (lo + hi)
        x = mid[:, None] - vals
        s = np.where(mask, np.sign(x) * np.abs(x) ** (p - 1), 0.0).sum(axis=1)
        up = s > 0
        hi = np.where(up, mid, hi)
        lo = np.where(up, lo, mid)
        if np.all((hi - lo) <= 4e-16 * np.maximum(np.abs(hi), np.abs(lo)) + 1e-300):
            break
    return 0.5 * (lo + hi)


def M_all(G, f, p, iters=200):
    return pmean_rows(f[G.tab], G.mask, p, iters)


def M_one(G, f, u, p, iters=80):
    v = f[G.nb[u]]
    if p == 2:
        return v.mean()
    lo, hi = v.min(), v.max()
    for _ in range(iters):
        mid = 0.5 * (lo + hi)
        x = mid - v
        if (np.sign(x) * np.abs(x) ** (p - 1)).sum() > 0:
            hi = mid
        else:
            lo = mid
        if hi - lo <= 1e-15 * max(1.0, abs(hi)):
            break
    return 0.5 * (lo + hi)


def solve(G, bvals, p, eta=0.0, f0=None, tol=1e-11, maxit=400000):
    """Solve f = M f + eta on I, f = bvals on B.  Newton steps on the
    linearisation (weights |y - f_z|^{p-2}), safeguarded by fixed point steps."""
    n, N = G.n, G.N
    f = np.zeros(N)
    f[n:] = bvals
    f[:n] = bvals.mean() if f0 is None else f0
    scale = max(1e-300, np.abs(bvals).max(), eta)
    res_old = None
    for it in range(maxit):
        y = M_all(G, f, p)
        r = y + eta - f[:n]
        res = np.abs(r).max()
        if res <= tol * (eta if eta > 0 else scale):
            break
        # Newton candidate
        x = np.abs(y[:, None] - f[G.tab])
        with np.errstate(divide="ignore"):
            if p >= 2:
                w = np.where(G.mask, (x + 1e-14 * scale) ** (p - 2), 0.0)
            else:
                w = np.where(G.mask, (x + 1e-14 * scale) ** (p - 2), 0.0)
        P = w / w.sum(axis=1, keepdims=True)
        A = np.eye(n)
        rows = np.repeat(np.arange(n), G.tab.shape[1])
        cols = G.tab.ravel()
        pv = P.ravel()
        good = G.mask.ravel() & (cols < n)
        np.subtract.at(A, (rows[good], cols[good]), pv[good])
        ok = False
        try:
            dx = np.linalg.solve(A, r)
            for lam in (1.0, 0.5, 0.25, 0.1, 0.03):
                g = f.copy()
                g[:n] += lam * dx
                rr = np.abs(M_all(G, g, p) + eta - g[:n]).max()
                if rr < res * (1 - 0.1 * lam):
                    f = g
                    ok = True
                    break
        except np.linalg.LinAlgError:
            pass
        if not ok:
            for _ in range(20):
                f[:n] = M_all(G, f, p) + eta
    return f, res, it


# ---------- graphs ----------
def path(n):
    """boundary vertex n - 0 - 1 - ... - (n-1)"""
    return Graph(n, n + 1, [(i, i + 1) for i in range(n - 1)] + [(0, n)])


def lollipop(n, m):
    """clique on 0..m-1, path attached at vertex 0, boundary vertex at its end"""
    E = [(i, j) for i in range(m) for j in range(i + 1, m)]
    prev = 0
    for k in range(m, n):
        E.append((prev, k))
        prev = k
    E.append((prev, n))
    return Graph(n, n + 1, E)


def random_graph(rng, n, nb, dens, bdens):
    """random connected graph, n interior vertices, nb boundary vertices"""
    while True:
        E = []
        order = rng.permutation(n)
        for i in range(1, n):
            j = rng.integers(max(0, i - rng.integers(1, 4)), i)
            E.append((order[i], order[j]))
        for i in range(n):
            for j in range(i + 1, n):
                if rng.random() < dens:
                    E.append((i, j))
        for b in range(n, n + nb):
            E.append((int(rng.integers(n)), b))
            for i in range(n):
                if rng.random() < bdens:
                    E.append((i, b))
        G = Graph(n, n + nb, [(int(a), int(b)) for a, b in E])
        if G.connected():
            return G
