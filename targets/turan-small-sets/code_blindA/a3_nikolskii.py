"""Evidence for the Nikolskii constant used in A3(a): sup_{[0,1]}|f| <= (pi n/2) ||f||_{L2[0,1]} for f in T_n
(Erdelyi 2017, Thm 2.3, via Denisov 2016).  For a frequency set lam, K(t,t) = v(t)^* G^{-1} v(t), G_jk = int_0^1 e^{i(l_j-l_k)t}dt,
is the square of the best constant at the point t.  We report max_t K(t,t)/n^2 (the claim needs <= pi^2/4 = 2.467) and try to
maximise K(0,0)/n^2 over frequency sets (mpmath, 60 digits, so near-polynomial configurations are resolved).
"""
import mpmath as mp
import numpy as np
from scipy.optimize import minimize

mp.mp.dps = 60


def Kdiag(lam, t):
    n = len(lam)
    G = mp.matrix(n, n)
    for j in range(n):
        for k in range(n):
            d = lam[j] - lam[k]
            G[j, k] = mp.mpf(1) if d == 0 else (mp.exp(1j * d) - 1) / (1j * d)
    v = mp.matrix([mp.exp(1j * l * t) for l in lam])
    x = mp.lu_solve(G, v)
    return mp.re(sum(mp.conj(v[i]) * x[i] for i in range(n)))


def max_over_t(lam, nt=41):
    ts = [mp.mpf(i) / (nt - 1) for i in range(nt)]
    return max(Kdiag(lam, t) for t in ts)


def lam_from_gaps(g):
    lam = [mp.mpf(0)]
    for gi in g:
        lam.append(lam[-1] + mp.mpf(abs(gi)) + mp.mpf("1e-8"))
    return lam


if __name__ == "__main__":
    rng = np.random.default_rng(7)
    print("random frequency sets: max_t K(t,t)/n^2")
    worst = 0
    for n in [2, 3, 4, 6, 8]:
        for spread in [0.01, 1, 5, 20, 100]:
            for _ in range(3):
                lam = [mp.mpf(0)] + sorted(mp.mpf(float(s)) for s in rng.uniform(0, spread, n - 1))
                r = max_over_t(lam, nt=21) / n**2
                worst = max(worst, float(r))
        print(f"  n={n}: running max ratio = {worst:.4f}")
    print("optimise K(0,0)/n^2 over gaps (Nelder-Mead from random starts)")
    for n in [2, 3, 4, 5]:
        best = 0
        for trial in range(6):
            g0 = rng.uniform(0.01, 8, n - 1)
            f = lambda g: -float(Kdiag(lam_from_gaps(g), mp.mpf(0))) / n**2
            res = minimize(f, g0, method="Nelder-Mead", options=dict(maxiter=600, xatol=1e-6, fatol=1e-9))
            best = max(best, -res.fun)
        print(f"  n={n}: best K(0,0)/n^2 found = {best:.6f}   (pi^2/4 = {np.pi**2/4:.4f}; polynomial limit = 1)")
