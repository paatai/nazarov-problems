# Curated by Paata Ivanisvili
# Attempt to break Theorem 1 / (D_{1/2}) numerically: spectra M in Z^t that are unions of two linearly independent sets (Sidon constant
# bounded by an absolute constant). lambda(m) = min over f with spectrum in M, ||f||=1, and |E| = m of int_E |f|^2, computed by
# alternating minimization on a random sample of the torus (evidence only; a decay to 0 in t at fixed m would contradict the theorem).
import numpy as np
rng = np.random.default_rng(11)
def e(i, t): v = np.zeros(t, int); v[i] = 1; return v
def fam(name, n):
    if name == "translate":     # e_j, e_j + e_0 : (c_j + d_j z_0) z_j
        t = n+1; return np.array([e(j, t) for j in range(1, t)]+[e(j, t)+e(0, t) for j in range(1, t)])
    if name == "cycle":         # e_j, e_j + e_{j+1}
        t = n; return np.array([e(j, t) for j in range(t)]+[e(j, t)+e((j+1) % t, t) for j in range(t-1)])
    if name == "tree":          # e_j, e_j - e_{parent(j)}
        t = n; return np.array([e(j, t) for j in range(t)]+[e(j, t)-e((j-1)//2, t) for j in range(1, t)])
    if name == "4-regular":     # e_a + e_b, ab an edge of a circulant 4-regular graph
        t = n; return np.array([e(j, t)+e((j+s) % t, t) for s in (1, 3) for j in range(t)])
    if name == "random deg<=3": # second set: random small vectors, linearly independent
        t = n
        while True:
            B = np.array([sum((rng.integers(1, 3)*(1 if rng.random() < .5 else -1))*e(i, t) for i in rng.choice(t, 3, replace=False)) for _ in range(t)])
            if np.linalg.matrix_rank(B) == t: break
        return np.array([e(j, t) for j in range(t)]+list(B))
def lam(M, m, P=12000, starts=6, it=60):
    t = M.shape[1]; Y = rng.random((P, t)); A = np.exp(2j*np.pi*(Y @ M.T)); k = int(m*P); best = 9; arg = None
    for s in range(starts):
        c = rng.normal(size=len(M))+1j*rng.normal(size=len(M)); c /= np.linalg.norm(c); old = 9
        if s == 0: c = np.ones(len(M), complex)/np.sqrt(len(M))
        for _ in range(it):
            v = np.abs(A @ c)**2; I = np.argpartition(v, k)[:k]
            w, U = np.linalg.eigh(A[I].conj().T @ A[I]/P); c = U[:, 0]
            if old-w[0] < 1e-7: break
            old = w[0]
        if w[0] < best: best = w[0]; arg = c
    Y2 = rng.random((P, t)); v = np.sort(np.abs(np.exp(2j*np.pi*(Y2 @ M.T)) @ arg)**2)     # fresh sample, no overfitting
    return best, v[:k].sum()/P
for name in ("translate", "cycle", "tree", "4-regular", "random deg<=3"):
    for m in (0.5, 0.25):
        out = []
        for n in (4, 8, 16, 28):
            if name == "4-regular" and n < 8: continue
            M = fam(name, n); b, chk = lam(M, m); out.append("n=%d |M|=%d: %.5f (fresh %.5f)" % (n, len(M), b, chk))
        print("%-14s m=%.2f  " % (name, m), "; ".join(out), flush=True)
