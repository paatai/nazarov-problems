# Curated by Paata Ivanisvili
"""Local search for a small ratio rho = int_I |f| / sum |a_j|/j on long dyadic chains (Corollary 2), complex coefficients.  Evidence only.
Iteratively reweighted least squares: a <- G_w^{-1} c, c_j = a_j/(|a_j| j), w = 1/|f|; every step lowers a smoothed functional.  Starts: ones, alternating signs, random phases, and near null vectors
|x|^(-1/2) at one junction or at all junctions (the critical profile of the jump 1/2 in L^2).  Compared with consecutive integers, same N."""
import numpy as np, sys, time
rng = np.random.default_rng(4)
def chain(m, th): return np.concatenate([th[i - 1] + np.arange(2**i, 2**(i + 1) - 1) for i in range(1, m + 1)])
def starts(m, lam):
    N = len(lam); j = np.arange(1, N + 1); ends = np.cumsum([2**i - 1 for i in range(1, m + 1)]); S = [np.ones(N) + 0j, (-1.0)**j + 0j] + [np.exp(2j*np.pi*rng.random(N)) for _ in range(3)]
    for J in ([m - 2], range(m - 1)):
        for sg in (1, -1):
            a = np.zeros(N, complex)
            for i in J:
                e = ends[i]; L = min(2**(i + 1) - 1, N - e); x = np.arange(L); a[e:e + L] += (-1.0)**x*(x + .5)**-.5; a[e - L:e] += sg*((-1.0)**x*(x + .5)**-.5)[::-1][-min(L, e):] if L <= e else 0
            S.append(a + 1e-3)
    return S
def descend(lam, a, iters):
    N = len(lam); l = lam - lam.mean(); n = int(2.2*(l[-1] - l[0])) + 60; x, w = np.polynomial.legendre.leggauss(n); P = np.exp(1j*np.pi*x[:, None]*l[None]); w = w/2; j = np.arange(1, N + 1); best = 9.
    for it in range(iters):
        f = P@a; s = np.sum(np.abs(a)/j); r = w@np.abs(f)/s
        if r < best: best, ab = r, a.copy()
        elif it > 12 and r > best*(1 - 1e-5): break
        W = w/np.sqrt(np.abs(f)**2 + (3e-3*np.abs(f).max()*.75**it)**2 + 1e-24); G = (P.conj().T*W)@P; c = np.where(np.abs(a) > 0, a/np.maximum(np.abs(a), 1e-300), 1)/j
        a = np.linalg.solve(G + 1e-12*np.trace(G).real/N*np.eye(N), c); a /= np.abs(a).max()
    return best, ab
if __name__ == "__main__":
    for m in (4, 5, 6, 7, 8):
        t0 = time.time(); out = []
        for name, lam in (("alternating", chain(m, [.5*(i % 2) for i in range(1, m + 1)])), ("random twists", chain(m, rng.random(m))), ("integers", np.arange(1., 2**(m + 1) - 1 - m))):
            r = [descend(lam, a, 40)[0] for a in starts(m, lam)]; out.append(f"{name}: {min(r):.4f} (critical starts {min(r[5:]):.4f})")
        print(f"m={m} N={len(lam):3d}  smallest rho found  " + ";  ".join(out) + f"   ({time.time() - t0:.0f} s)", flush=True)
