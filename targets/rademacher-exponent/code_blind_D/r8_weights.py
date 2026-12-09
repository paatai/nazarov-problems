"""R8, intermediate mu0: non-incidence blow-up of PG(2,q) with positive class weights a (points), b (lines) that are
partitions of Omega and T (so no section is empty and both families keep VC dimension 2).
rho(a,b) = (1 - a^T N b) / (q^2/n)   (the mu0 realised),   R(a,b) = max_{I x J incidence-free} a(I) b(J) / (q/(q+1)^2).
R8 at mu0 = rho needs R <= rho.  Random local search for the smallest rho with R <= rho (heuristic, q = 2, 3).
Also: the incidence construction realises every mu0 <= (q+1)/q^2."""
import numpy as np, itertools, sys
sys.path.insert(0, '.')
from r8_projective import pg2
rng = np.random.default_rng(7)
lines_out = []
for q in (2, 3):
    pts, lines, inc = pg2(q); n = len(pts)
    N = np.array(inc, float)
    # all incidence-free (I, J) with J maximal = lines avoiding I
    masks = []
    for mask in range(1, 1 << n):
        I = np.array([(mask >> i) & 1 for i in range(n)], bool)
        J = ~(N[I].any(0))
        if J.any(): masks.append((I, J))
    Is = np.array([m[0] for m in masks], float); Js = np.array([m[1] for m in masks], float)
    def stats(a, b):
        rho = (1 - a @ N @ b) / (q * q / n)
        R = np.max((Is @ a) * (Js @ b)) / (q / (q + 1) ** 2)
        return rho, R
    u = np.ones(n) / n
    rho_u, R_u = stats(u, u)
    best_rho = rho_u; best = (u, u)
    for restart in range(60):
        x = np.zeros(n); y = np.zeros(n)
        cur = 1.0
        step = 0.3
        for it in range(3000):
            x2 = x + step * rng.normal(size=n); y2 = y + step * rng.normal(size=n)
            a = np.exp(x2) / np.exp(x2).sum(); b = np.exp(y2) / np.exp(y2).sum()
            rho, R = stats(a, b)
            if R <= rho and rho < cur:
                x, y, cur = x2, y2, rho
            if it % 500 == 499: step *= 0.7
        if cur < best_rho:
            best_rho = cur
            best = (np.exp(x) / np.exp(x).sum(), np.exp(y) / np.exp(y).sum())
    s = (f'q={q}: uniform rho={rho_u:.4f}, R={R_u:.4f}; smallest rho found with R<=rho: {best_rho:.4f}; '
         f'incidence construction covers mu0 <= {(q + 1) / q ** 2:.4f}; '
         f'gap {"closed" if best_rho <= (q + 1) / q ** 2 else "open"} for this q (heuristic search)')
    print(s, flush=True); lines_out.append(s)
open(__file__.replace('.py', '.txt'), 'w').write('\n'.join(lines_out) + '\n')
