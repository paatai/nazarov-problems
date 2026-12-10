"""(N1') R1 with general segment lengths s_i (needed because R2 applies R1 to Pi K, whose segments are A_i I_i):
   Pi K = W + sum_i 4 s_i J_i (Z|E_i + C_i) + sum_i A'_i I_i,  A'_i = a_i + 4 s_j w^i_k + 4 s_k w^i_j + 4 s_j s_k.
Also checks the face area of Pi K at e_i with general s:  |G_i + A'_j I_j + A'_k I_k| = 16 s_i^2 zeta_i + 16 s_i (A'_j nu_ij + A'_k nu_ik)
+ 4 A'_j A'_k, by evaluating the predicted planar support function with the polygon method (closed-form check of the formula).
"""
import numpy as np
from numerics_P3 import Body, hPi, hW, hN, J, jk, E, polygon_area_from_support

rng = np.random.default_rng(11)
worst = 0.0
for trial in range(4):
    r = rng.uniform(0.3, 1.5, 3); p = rng.uniform(0.2, 1.2, 3); q = rng.uniform(0.2, 1.2, 3); s = rng.uniform(0.3, 3.0, 3)
    body = Body(r, p, q)
    body.seg = [s[i] * E[i] for i in range(3)]
    D = body.data()
    a, w = D['a'], D['w']
    Ap = np.array([a[i] + 4 * s[jk(i)[0]] * w[i, jk(i)[1]] + 4 * s[jk(i)[1]] * w[i, jk(i)[0]] + 4 * s[jk(i)[0]] * s[jk(i)[1]]
                   for i in range(3)])

    def hG(i, u):
        x = u - u[i] * E[i]
        return 4 * s[i] * hN(body, i, J(i, x))

    for _ in range(25):
        u = rng.normal(size=3); u /= np.linalg.norm(u)
        pred = hW(body, u) + sum(hG(i, u) for i in range(3)) + sum(Ap[i] * abs(u[i]) for i in range(3))
        worst = max(worst, abs(hPi(body, u) - pred) / hPi(body, u))
    for i in range(3):
        j, k = jk(i)
        face = lambda x: hG(i, x) + Ap[j] * abs(x[j]) + Ap[k] * abs(x[k])
        poly = polygon_area_from_support(face, E[j], E[k], N=180)
        nu = D['nu']
        formula = 16 * s[i]**2 * D['zeta'][i] + 16 * s[i] * (Ap[j] * nu(i, j) + Ap[k] * nu(i, k)) + 4 * Ap[j] * Ap[k]
        worst_face = abs(poly - formula) / formula
        print(f'trial {trial+1} i={i+1}: face area polygon {poly:.9g} vs formula {formula:.9g} (rel {worst_face:.1e})')
print(f'(N1prime) max rel. error of R1 with general s over 100 directions: {worst:.2e}')
