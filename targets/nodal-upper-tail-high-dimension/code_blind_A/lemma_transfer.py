# Curated by Paata Ivanisvili
# Test (evidence only) of the transfer lemma: if a finite set Y in T^M has Lagrange functions of degree <= 3t/2 (each variable) with L^2 norm <= G, then the
# evaluation map of degree <= t has at least |Y|/(4(3+2 log t)^M) singular values >= (2G)^(-1/2). Random, clustered and lattice-like sets, M=1,2.
import numpy as np
rng = np.random.default_rng(1)
def freqs(t, M):
    r = np.arange(-t, t+1); g = np.meshgrid(*[r]*M, indexing='ij'); return np.stack([x.ravel() for x in g], 1)
def ev(Y, t, M): return np.exp(1j*(Y@freqs(t, M).T))            # rows: points; functions sum c_k e^{ik.x}, L^2 norm = |c|
def test(Y, t, M):
    E = ev(Y, 3*t//2, M); G = np.linalg.norm(np.linalg.pinv(E), axis=0).max()      # minimal norm Lagrange functions
    s = np.linalg.svd(ev(Y, t, M), compute_uv=False); n = np.sum(s >= (2*G)**-.5)
    return G, n, len(Y)/(4*(3+2*np.log(t))**M)
worst, cnt = np.inf, 0
for trial in range(400):
    M = int(rng.integers(1, 3)); t = int(2*rng.integers(1, 9 if M == 1 else 4)); kmax = min((3*t//2*2+1)**M, 60); k = int(rng.integers(1, kmax+1))
    typ = trial % 4
    if typ == 0: Y = rng.uniform(0, 2*np.pi, (k, M))
    elif typ == 1:
        c = rng.uniform(0, 2*np.pi, (max(1, k//4), M)); Y = c[rng.integers(0, len(c), k)]+10**rng.uniform(-3, -1)*rng.normal(size=(k, M))
    elif typ == 2: Y = 10**rng.uniform(-3, 0)*rng.normal(size=(k, M))
    else: Y = (2*np.pi*rng.integers(0, 3*t+1, (k, M))/(3*t+1)+1e-3*rng.normal(size=(k, M)))
    Y = np.unique(np.round(Y, 14), axis=0)
    if np.linalg.matrix_rank(ev(Y, 3*t//2, M)) < len(Y): continue
    G, n, need = test(Y, t, M); cnt += 1; worst = min(worst, n/need)
print("configurations tested: %d; minimum of (number of large singular values)/(lower bound) = %.2f (must be >= 1)" % (cnt, worst))
