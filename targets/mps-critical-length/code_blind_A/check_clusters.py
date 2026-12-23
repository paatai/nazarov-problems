# Curated by Paata Ivanisvili
# Stronger form of R1: arbitrary real frequencies (no separation), rank j replaced by the number nu(j) of clusters of length 1/L.
import numpy as np
from scipy.optimize import linprog
rng = np.random.default_rng(8)


def value(lam, weight, L, nt=140, Q=12):
    N = len(lam)
    x = (np.arange(nt) + .5) / nt * L / 2
    E = np.exp(2j * np.pi * np.outer(x, lam))
    A = np.vstack([np.hstack([(np.exp(-2j * np.pi * q / Q) * E).real, -np.eye(nt)]) for q in range(Q)])
    c = np.concatenate([np.zeros(N), np.full(nt, L / nt)])
    res = linprog(c, A_ub=A, b_ub=np.zeros(len(A)), A_eq=np.concatenate([weight, np.zeros(nt)])[None, :], b_eq=[1.0], bounds=[(0, None)] * (N + nt), method='highs')
    return res.fun


def nu(lam, L):
    s, k, out = lam[0], 1, []
    for l in lam:
        if l >= s + 1 / L:
            s, k = l, k + 1
        out.append(k)
    return np.array(out, float)


for L in (1.0, 0.3):
    worst = 9
    for it in range(14):
        n = int(rng.integers(3, 15))
        cen = np.cumsum(rng.uniform(.3, 3, n)) / L
        lam = np.sort(np.concatenate([c + rng.uniform(-.6, .6, int(rng.integers(1, 5))) / L for c in cen]))
        worst = min(worst, value(lam, 1 / nu(lam, L), L) / L)
    print("L=%.1f: smallest value of (norm)/(L sum a_j/nu(j)) over a>=0 for 14 clustered sets: %.3f" % (L, worst), flush=True)

# sector: symmetrization inequality int |f| >= int |sum Re(e^{-i theta} a_j) e(lambda_j t)|
bad = 0
x = (np.arange(4000) + .5) / 4000 - .5
for _ in range(300):
    N = int(rng.integers(1, 20))
    L = rng.uniform(.1, 2)
    lam = rng.uniform(-20, 20, N)
    a = rng.normal(size=N) + 1j * rng.normal(size=N)
    th = rng.uniform(0, 7)
    E = np.exp(2j * np.pi * np.outer(L * x, lam))
    bad += np.abs(E @ a).mean() < np.abs(E @ (np.exp(-1j * th) * a).real).mean() - 1e-9
print("symmetrization: violations", bad, "of 300")
