# Curated by Paata Ivanisvili
# Numerical sanity check (evidence only) for the main estimate |S|^2_{L^2(mu)} >= c * sum_P D(P)^2 mu(P) on Cantor-type measures with
# large branching:  d = 3, s = 1.5, every cell has n = m^3 children placed near a jittered m^3 grid (spacing ~ diam/m = n^{-1/3} diam),
# child diameter = n^{-1/s} * diam(parent) (so the densities D(P) are constant when the masses are equal), masses m_i <= A mu(P)/n.
# Depth 2; the leaves are represented by points.  S(x) = int_{E \ L(x)} K(x-y) dmu(y), K(x) = x/|x|^{s+1}.
import numpy as np
d, s = 3, 1.5

def cell_children(n_side, rng, jitter):
    g = (np.arange(n_side)+0.5)/n_side-0.5
    P = np.stack(np.meshgrid(g, g, g, indexing='ij'), -1).reshape(-1, 3)
    P = P+jitter*(rng.random(P.shape)-0.5)/n_side
    return P/np.sqrt(3)                                   # diameter about 1

def forces(X, m, own):
    # F_i = sum over j not in the same leaf (own = leaf index; leaves are points) of K(x_i-x_j) m_j; chunked
    N = len(X); F = np.zeros((N, 3))
    for a in range(0, N, 1000):
        diff = X[a:a+1000, None]-X[None]
        r2 = (diff**2).sum(-1)
        r2[np.arange(len(diff)), np.arange(a, a+len(diff))] = np.inf
        F[a:a+1000] = (diff*(r2**(-(s+1)/2)*m[None])[..., None]).sum(1)
    return F

def run(n_side, A, jitter, seed):
    rng = np.random.default_rng(seed)
    n = n_side**3
    lam = n**(-1/s)
    root = cell_children(n_side, rng, jitter)
    w1 = rng.uniform(0, A, n); w1 /= w1.sum()             # masses of the children of the root
    X, M, cells = [], [], []
    for i in range(n):
        c = cell_children(n_side, rng, jitter)*lam+root[i]
        w2 = rng.uniform(0, A, n); w2 = w2/w2.sum()*w1[i]
        X.append(c); M.append(w2)
        cells.append((w1[i], lam))
    X = np.concatenate(X); M = np.concatenate(M)
    cells.append((1.0, 1.0))
    E = sum((mu/delta**s)**2*mu for mu, delta in cells)
    F = forces(X, M, None)
    S2 = (M*(F**2).sum(1)).sum()
    return S2/E, n, len(X)

for n_side in (3, 4):
    for A, jit in ((1.0001, 0.0), (2.0, 0.5), (4.0, 0.9)):
        vals = [run(n_side, A, jit, seed)[0] for seed in range(3)]
        print('n=%3d children, masses ~ U(0,%.0f)/n normalized, jitter %.1f: |S|^2/E = %s' % (n_side**3, A, jit, np.round(vals, 3)), flush=True)
