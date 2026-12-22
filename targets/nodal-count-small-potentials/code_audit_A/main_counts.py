# Curated by Paata Ivanisvili
"""Nodal domains of the eigenfunctions of -Delta + t V (one cluster) with shift in a window J above the saddle value of the average.

D counts the domains on which |f| > 1e-10 max|f| somewhere.
usage: main_counts.py n L t eps [lo hi] [ppw list] [max number of functions]
V = x2^2 + 2 x3^2 + eps x1^4   (d = (0,1,2)).  L = 0: compression Pi_n V Pi_n (first order, t -> 0).
"""
import sys, time
import numpy as np, scipy.linalg as sla
from sphere_nodal import *

def eigen(n, terms, t, L):
    H, B = hamiltonian(n, terms, t, L)
    cl = parity_classes(B)
    mu, vec = [], []
    for k in range(8):
        ix = np.nonzero(cl == k)[0]
        w, v = sla.eigh(H[ix][:, ix].toarray())
        near = np.abs(w) <= n          # the n-th cluster
        for j in np.nonzero(near)[0]:
            c = np.zeros(B.dim); c[ix] = v[:, j]
            mu.append(w[j] / t); vec.append((k, c))
    o = np.argsort(mu)
    return B, np.array(mu)[o], [vec[i] for i in o]

if __name__ == "__main__":
    n, L, t, eps = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4])
    saddle = 1.0 + 3 / 8 * eps
    lo, hi = (float(sys.argv[5]), float(sys.argv[6])) if len(sys.argv) > 6 else (0.02, 0.15)
    ppw = [int(p) for p in sys.argv[7].split(",")] if len(sys.argv) > 7 else [40]
    nmax = int(sys.argv[8]) if len(sys.argv) > 8 else 12
    t0 = time.time()
    terms = [(1.0, (0, 2, 0)), (2.0, (0, 0, 2)), (eps, (4, 0, 0))]
    B, mu, vec = eigen(n, terms, t, L)
    assert len(mu) == 2 * n + 1
    sel = np.nonzero((mu > saddle + lo) & (mu < saddle + hi))[0]
    print(f"n={n} L={L} t={t} eps={eps}: {len(mu)} eigenvalues, saddle value of the average {saddle:.4f}, in window ({lo},{hi}) above it: {len(sel)}  [{time.time()-t0:.1f}s]", flush=True)
    if len(sel) > nmax:
        sel = sel[np.linspace(0, len(sel) - 1, nmax).astype(int)]
    res = []
    for j in sel:
        k, c = vec[j]
        row = [count(B, c, p) for p in ppw]
        res.append([r[1]['resolved'] for r in row])
        print(f"  mu-saddle={mu[j]-saddle:.4f} class={k} D={[r[1]['resolved'] for r in row]} D/n^2={[round(r[1]['resolved']/n**2,4) for r in row]} D/n={row[-1][1]['resolved']/n:.2f} crossings={row[-1][1]['crossings']} (all labels {row[-1][0]}, area fraction with |f|<1e-10 max: {row[-1][1]['unresolved_area']:.3f})", flush=True)
    res = np.array(res)
    print(f"mean D/n^2 {np.round(res.mean(0)/n**2,5)}, max D/n^2 {np.round(res.max(0)/n**2,5)}, mean D/n {np.round(res.mean(0)/n,3)}  [{time.time()-t0:.1f}s]")
