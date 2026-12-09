"""R8 for q = 2, 3: two-parameter family of positive weights on the non-incidence blow-up (no empty sections):
a = (1-eps) delta_{x0} + eps * uniform(other points),  b = (1-dl) * uniform(lines through x0) + dl * uniform(other lines).
Path from uniform (eps = 1-1/n, dl = q^2/n) to (eps, dl) = (e1, e1/4).  Along the path report
rho = (1 - a^T N b)/(q^2/n) (= mu0 realised) and R = maxrect/(q/(q+1)^2); R8 at mu0 = rho needs R <= rho.
Exact maxrect by enumerating all point sets I (J = lines avoiding I). Also checks the analytic small-(eps,dl) bound
maxrect <= max((1-eps) dl, eps (1/4 + dl)) and the q>=4 failure of the balanced choice dl = eps/4."""
import numpy as np, sys
sys.path.insert(0, '.')
from r8_projective import pg2
rows = []
for q in (2, 3):
    pts, lines, inc = pg2(q); n = len(pts); N = np.array(inc, float)
    x0 = 0
    pencil = N[x0].astype(bool)
    Is = []; Js = []
    for mask in range(1, 1 << n):
        I = np.array([(mask >> i) & 1 for i in range(n)], bool)
        J = ~(N[I].any(0))
        if J.any(): Is.append(I); Js.append(J)
    Is = np.array(Is, float); Js = np.array(Js, float)
    def weights(eps, dl):
        a = np.full(n, eps / (n - 1)); a[x0] = 1 - eps
        b = np.where(pencil, (1 - dl) / (q + 1), dl / q ** 2)
        return a, b
    e1 = 1e-3
    ok = True; worst = -1; rho_min = 9
    ts = np.linspace(0, 1, 4001)
    for t in ts:
        eps = (1 - 1 / n) * (1 - t) + e1 * t
        dl = (q * q / n) * (1 - t) + (e1 / 4) * t
        a, b = weights(eps, dl)
        rho = (1 - a @ N @ b) / (q * q / n)
        mr = np.max((Is @ a) * (Js @ b))
        R = mr / (q / (q + 1) ** 2)
        worst = max(worst, R - rho); rho_min = min(rho_min, rho)
        if R > rho + 1e-12: ok = False
        if eps <= 0.5:
            assert mr <= max((1 - eps) * dl, eps * (0.25 + dl)) + 1e-12
    s = (f'q={q}: path of {len(ts)} points, rho ranges over [{rho_min:.5f}, 1], max(R - rho) = {worst:.4f} '
         f'-> {"R <= rho along the whole path" if ok else "VIOLATED somewhere"}; incidence construction covers mu0 <= {(q+1)/q**2:.4f}')
    print(s, flush=True); rows.append(s)
for q in (2, 3, 4, 5, 7, 8, 9):
    n = q * q + q + 1
    lhs = 0.25; rhs = (0.25 + q / (q + 1)) * n / (q * (q + 1) ** 2)
    s = f'balanced small-weight family dl = eps/4, q={q}: need 1/4 <= {rhs:.4f}: {"ok" if lhs <= rhs else "fails"}'
    print(s); rows.append(s)
open(__file__.replace('.py', '.txt'), 'w').write('\n'.join(rows) + '\n')
