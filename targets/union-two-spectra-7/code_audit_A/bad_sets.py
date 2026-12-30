# Curated by Paata Ivanisvili
# Evidence only: heuristic minimum of int_E|f|^2, ||f||=1, over f and sets E of measure m, for the first n classes (V_c,U_c), 0 removed from U_c;
# generic labels = independent phases, psi generic = T^3. Alternating minimisation on random sample points.
import numpy as np
rng = np.random.default_rng(4)
def freq(p, n):
    F = []
    for i, c in enumerate(range(1, n + 1)):
        lab = np.eye(n)[i]
        F += [np.r_[s, c * s % p, c * s * s % p, lab] for s in range(p)] + [np.r_[-t % p, c * t % p, c * t * t % p, lab] for t in range(1, p)]
    return np.array(F)
def search(F, m, starts, Ns=12000, it=40):
    X = rng.random((Ns, F.shape[1])); W = np.exp(2j * np.pi * X @ F.T); k = int(m * Ns); best = 9
    for _ in range(starts):
        f = rng.normal(size=F.shape[0]) + 1j * rng.normal(size=F.shape[0])
        if _ % 2: f *= (rng.random(F.shape[0]) < 6 / F.shape[0] + .05)
        f /= np.linalg.norm(f) + 1e-12; old = 9
        for _ in range(it):
            idx = np.argpartition(np.abs(W @ f) ** 2, k)[:k]; G = W[idx].conj().T @ W[idx] / Ns
            ev, V = np.linalg.eigh(G); f = V[:, 0]
            if old - ev[0] < 1e-7: break
            old = ev[0]
        best = min(best, ev[0])
    return best
for p, ns in ((3, (1, 2)), (5, (1, 2, 4)), (7, (1, 2, 4, 6))):
    for n in ns:
        F = freq(p, n); print("p=%d classes=%d frequencies=%d: m=1/2: %.4f  m=1/4: %.5f" % (p, n, len(F), search(F, .5, 16), search(F, .25, 16)), flush=True)
