# Curated by Paata Ivanisvili
# Growth of the operators behind Idea 12 (SKETCH.md): one defect block S = {i+f} of length L between integer runs.  Printed: the norm of
# b -> sum b_j Psi_j for |b_j| = 1 (normalized by sqrt(L)) and the operator norm; the same for the leakage of the lattice dual composed with
# this map (normalized by the ranks ~ L).  Logarithmic growth for f = 1/2, L^{1/4} for f = 1/4.  Floating point, evidence only.
import numpy as np
def psi_matrix(L, f):
    """columns: coefficients x_n (n = 0..L) of Psi_j for S = {i+f}, i < L, all missing integers 0..L (vectorized, 0<f<1)."""
    n = np.arange(L + 1)[:, None]; i = np.arange(L)[None, :]
    A = np.log(np.abs(n - i - f)); B = np.array([np.log(np.abs(np.delete(np.arange(L + 1), k) - k)).sum() for k in range(L + 1)])
    lam = np.arange(L) + f
    logc = np.array([np.log(np.abs(lam[j] - np.arange(L + 1))).sum() - np.log(np.abs(np.sin(np.pi * lam[j])))
                     - np.log(np.abs(lam[j] - np.delete(lam, j))).sum() for j in range(L)])
    sc = np.array([np.sign(np.sin(np.pi * lam[j])) * np.prod(np.sign(lam[j] - np.arange(L + 1))) * np.prod(np.sign(lam[j] - np.delete(lam, j))) for j in range(L)])
    logX = A.sum(1)[:, None] - A - B[:, None] + logc[None, :]
    sg = np.prod(np.sign(n - i - f), axis=1)[:, None] * np.sign(n - i - f) * np.array([(-1.0) ** (L - k) for k in range(L + 1)])[:, None] * (-1.0) ** n * sc[None, :]
    return np.pi * sg * np.exp(logX)

def mod1_sup(M, rng, starts=6, iters=300):
    """max ||M u|| over |u_j| = 1 (monotone MM iteration), and the operator norm by power iteration."""
    best = 0.0
    G = M.conj().T @ M
    v = rng.normal(size=M.shape[1]) + 1j * rng.normal(size=M.shape[1])
    for _ in range(500): v = G @ v; v /= np.linalg.norm(v)
    op = np.sqrt(np.linalg.norm(G @ v))
    for s in range(starts):
        u = np.exp(1j * np.angle(v)) if s == 0 else np.exp(2j * np.pi * rng.random(M.shape[1]))
        for _ in range(iters):
            u2 = G @ u; u2 = np.exp(1j * np.angle(u2 + 1e-300))
            if np.linalg.norm(u2 - u) < 1e-9: break
            u = u2
        best = max(best, np.linalg.norm(M @ u))
    return best, op

rng = np.random.default_rng(2)
for f in [0.5, 0.25]:
    for L in [16, 64, 256, 1024]:
        X = psi_matrix(L, f)
        # integer runs before (length L/2) and after (length 2L); ranks: run start rank ~ L/2; weights 1/rank relative to L (normalized: rank ~ L..)
        nb = np.concatenate([np.arange(-L // 2, 0), np.arange(L + 1, L + 1 + 2 * L)])  # integer positions of the neighbouring integer runs
        rk = np.concatenate([np.arange(L // 2, L), np.arange(2 * L, 4 * L)]) + 1.0     # ranks (half-integer run has ranks L+1..2L)
        lam = np.arange(L) + f
        Leak = np.sinc(lam[:, None] - nb[None, :]) / rk[None, :]
        T = X @ Leak
        s1, o1 = mod1_sup(X, rng); s2, o2 = mod1_sup(T, rng)
        print(f"f={f} L={L}: Psi: mod-1 sup/sqrt(L)={s1/np.sqrt(L):.3f} op={o1:.3f} | leak+Psi: mod-1 sup*sqrt(L)={s2*np.sqrt(L):.3f} op*sqrt(L)... {o2*np.sqrt(L):.3f}", flush=True)
