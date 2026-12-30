# Curated by Paata Ivanisvili
# Hostile audit of Theorem D. Lists symmetric to 0: unions of symmetric progressions with steps D_i. R_L = real valued functions.
# (1) hypothesis: for random prescribed n-1 zeros in an interval of length 1.0 (|I|=1) the function has no further real zero there (steps < 2 pi); control: steps > 2 pi.
# (2) conclusion: N(F) <= N([b-|F|,b]), N(F)=max{|q(x)|: 0<=x<=min F, |q|<=1 on F}, by linear programming on grids, for random unions F of 2 or 3 intervals.
import numpy as np, sys
from scipy.optimize import linprog
from multiprocessing import Pool
def lam_list(parts):   # parts: list of (step, number)
    return np.sort(np.concatenate([D * (np.arange(m) - (m - 1) / 2) for D, m in parts]))
def basis(lam, x):     # real basis: for each positive value mu with multiplicity r: x^j cos, x^j sin (0<=j<r); zero with multiplicity r: x^j
    x = np.atleast_1d(x) - .5; cols = []; l = np.round(lam, 10)
    for mu in sorted(set(l[l >= -1e-12])):
        r = int((abs(l - mu) < 1e-9).sum())
        for j in range(r):
            if mu < 1e-9: cols.append((2 * x) ** j)
            else: cols += [(2 * x) ** j * np.cos(mu * x), (2 * x) ** j * np.sin(mu * x)]
    return np.array(cols).T
def N(lam, F, g=260, nb=7):
    L = sum(b - a for a, b in F); t = np.concatenate([np.linspace(a, b, max(12, int(g * (b - a) / L))) for a, b in F]); A = basis(lam, t); sc = np.linalg.qr(A)[1]; Q = np.linalg.solve(sc.T, A.T).T; best = 0
    for x in np.linspace(0, F[0][0], nb):
        v = np.linalg.solve(sc.T, basis(lam, x)[0]); r = linprog(-v, A_ub=np.vstack([Q, -Q]), b_ub=np.ones(2 * len(t)), bounds=[(None, None)] * len(v), method="highs")
        if r.status == 0: best = max(best, -r.fun)
    return best
def job(seed):
    rng = np.random.default_rng(seed); ctl = seed % 4 == 3; hi = 2 * np.pi * .97
    parts = [(rng.uniform(.5 * hi, hi) if not ctl else rng.uniform(1.15, 1.9) * 2 * np.pi, int(rng.integers(2, 5))) for _ in range(int(rng.integers(1, 3)))]; lam = lam_list(parts); n = len(lam)
    if n > 7 or basis(lam, 0.).shape[1] != n: return None
    # (1)
    ex = 0
    for _ in range(12):
        T = np.sort(rng.random(n - 1)); 
        if n > 2 and np.diff(T).min() < 1e-2: continue
        c = np.linalg.svd(basis(lam, T))[2][-1]; x = np.linspace(0, 1, 4001); v = basis(lam, x) @ c; ex = max(ex, int((v[1:] * v[:-1] < 0).sum()) - (n - 1))
    # (2)
    wr = 0
    for _ in range(3):
        K = int(rng.integers(2, 4)); c = np.sort(rng.random(2 * K)); c[-1] = 1.
        if np.diff(c).min() < .03 or c[0] < .02: continue
        F = [(c[2 * i], c[2 * i + 1]) for i in range(K)]; L = sum(b - a for a, b in F); a, b = N(lam, F), N(lam, [(1 - L, 1.)]); wr = max(wr, a / b if a > 1.0001 else 0)
    return ctl, ex, wr, [(round(D / 2 / np.pi, 3), m) for D, m in parts]
if __name__ == "__main__":
    with Pool(8) as P: R = [r for r in P.map(job, range(int(sys.argv[1]))) if r]
    for ctl, nm in ((False, "steps < 2 pi/|I| (hypothesis true)"), (True, "control: steps > 2 pi/|I|")):
        S = [r for r in R if r[0] == ctl]; w = max(S, key=lambda r: r[2]); print("%s: %d lists; largest number of extra zeros %d; largest N(F)/N(interval) = %.5f for (step/2pi, number) = %s" % (nm, len(S), max(r[1] for r in S), w[2], w[3]))
