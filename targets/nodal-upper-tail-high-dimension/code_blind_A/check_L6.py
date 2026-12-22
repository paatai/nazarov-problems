# Curated by Paata Ivanisvili
# Numerical test (evidence only) of the stronger Lemma 6 of the report: for even t >= 2, N_Y(3t/2, sqrt(2) eta^2) <= 4(3+2 log t)^M N_Y(t, eta), where N_Y(t, eta) is the
# number of singular values >= eta of the evaluation map L_t -> l^2(Y) (trigonometric polynomials of degree <= t in each variable, normalized L^2 norm).
# Random, clustered and nearly regular sets Y, M = 1, 2; all thresholds eta at the singular values of the degree-t map (worst cases) and a grid.
import numpy as np
rng = np.random.default_rng(7)
def freqs(t, M):
    r = np.arange(-t, t+1); g = np.meshgrid(*[r]*M, indexing='ij'); return np.stack([x.ravel() for x in g], 1)
def sv(Y, t, M): return np.linalg.svd(np.exp(1j*(Y@freqs(t, M).T)), compute_uv=False)
worst, n = 0.0, 0
for trial in range(600):
    M = 1 + trial % 2; t = int(2*rng.integers(1, 10 if M == 1 else 4)); k = int(rng.integers(2, 70))
    typ = (trial//2) % 3
    if typ == 0: Y = rng.uniform(0, 2*np.pi, (k, M))
    elif typ == 1:
        c = rng.uniform(0, 2*np.pi, (max(1, k//6), M)); Y = c[rng.integers(0, len(c), k)]+10**rng.uniform(-4, -1)*rng.normal(size=(k, M))
    else: Y = 2*np.pi*rng.integers(0, 4*t, (k, M))/(4*t)+10**rng.uniform(-5, -2)*rng.normal(size=(k, M))
    s1, s2 = sv(Y, t, M), sv(Y, 3*t//2, M)
    etas = np.concatenate([s1*(1+1e-9), s1*(1-1e-9), 10**np.linspace(-8, 2, 40)])
    for eta in etas:
        if eta <= 0: continue
        lhs = np.sum(s2 >= np.sqrt(2)*eta**2); rhs = 4*(3+2*np.log(t))**M*np.sum(s1 >= eta)
        n += 1; worst = max(worst, lhs/rhs if rhs > 0 else (np.inf if lhs > 0 else 0))
print("Lemma 6 (threshold sqrt(2) eta^2): %d (set, eta) pairs tested; max of left side / right side = %.3f (claim: <= 1)" % (n, worst))
