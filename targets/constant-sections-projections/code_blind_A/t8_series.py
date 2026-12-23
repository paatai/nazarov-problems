# Curated by Paata Ivanisvili
"""d=3: formal power series psi_c = c psi_1 + c^2 psi_2 + c^3 psi_3 (normalised by int psi_c tau^-2 = c) for max_p J_{K_2} = max_p J_{K_1}.
   psi_1 = kernel of the linearisation; psi_2, psi_3 solve the linearised equation with the second and third order defects as right sides.
   If the nonlinear problem is solvable, the defect of the partial sums is O(c^2), O(c^3), O(c^4).
   The defect is also measured by the brute force program of t7_bruteforce.py, which uses the support function only."""
import numpy as np
from numpy.polynomial import chebyshev as Ch
from bodies import Body
from t3_linearisation import setup, linear_matrix
from t4_kernel import symbol
from t7_bruteforce import max_section, area_projection

d, z0, P, Q, amp = 3, .7, 1, -1.05, 1.0
K1, a, zs, t0, Ct = setup(d, z0, P, Q, amp); L = 1 - t0
e = np.array([.004, .008, .012, .016, .02, .024]) * (1 - zs) / .3; S = symbol(K1, zs + e); tau = S[-1][0] - t0
C, g1 = np.polyfit(tau, np.log(S[-1][1] / S[1][1]) / ((S[1][0] - S[-1][0]) / tau ** 2), 3)[::-1][:2]
M, NQ, NC = 70, 140, 240; zz = zs + (1 - zs) * (1 + np.cos(np.pi * (np.arange(M) + .5) / M)) / 2; J1, p1 = K1.maxJ(zz, nq=NQ); grid = np.linspace(t0, 1, 400)[1:]


def family(q, ex, N):
    """psi=t U'-U and psi' for U = E^q (tau/L)^ex T_j"""
    def ev(t):
        t = np.asarray(t, float); ta = t - t0; s = 2 * ta / L - 1; tt = t[..., None]; I = np.eye(N)
        E = (np.exp(-q * C * (1 / ta - 1 / L)) * (ta / L) ** ex)[..., None]; r = (q * C / ta ** 2 + ex / ta)[..., None]; dr = (-2 * q * C / ta ** 3 - ex / ta ** 2)[..., None]
        T = [np.stack([Ch.chebval(s, Ch.chebder(I[j], m)) * (2 / L) ** m for j in range(N)], -1) for m in range(3)]
        return tt * E * (r * T[0] + T[1]) - E * T[0], tt * E * ((r * r + dr) * T[0] + 2 * r * T[1] + T[2])
    return ev


fams = [family(1, g1, 12), family(2, 2 * g1 - 4, 12), family(3, 3 * g1 - 8, 10)]; Ns = (12, 12, 10)
ev = lambda t: tuple(np.concatenate(q, -1) for q in zip(*[f(t) for f in fams]))
sc = np.abs(ev(grid)[0]).max(0); A = linear_matrix(K1, zz, p1, ev, sum(Ns), nq=NQ, Nc=NC) / sc; u1 = np.ones(sum(Ns)) / sc      # defect not divided by 1-z
body = lambda x: Body(d, a, t0, (lambda t: tuple(q @ (x / sc) for q in ev(t))), Nc=NC)
defect = lambda x: body(x).maxJ(zz, p1, nq=NQ)[0] - J1
damp = np.concatenate([np.exp(-.5 * np.arange(n)) for n in Ns])


def solve(rhs, val, n, rcond):
    k = sum(Ns[:n]); B = np.vstack([A[:, :k], 1e-3 * u1[None, :k]]) * damp[:k]; x = np.zeros(sum(Ns))
    x[:k] = damp[:k] * np.linalg.lstsq(B, np.append(rhs, 1e-3 * val), rcond=rcond)[0]; return x


if __name__ == "__main__":
    size = lambda x: np.abs(ev(grid)[0] @ (x / sc)).max()
    x1 = solve(0 * zz, 1., 1, 1e-13); c = 5e-6; f2 = (defect(c * x1) + defect(-c * x1)) / (2 * c * c); x2 = solve(-f2, 0., 2, 1e-7)
    c = 4e-6; f3 = (defect(c * x1 + c * c * x2) - defect(-c * x1 + c * c * x2)) / (2 * c ** 3); x3 = solve(-f3, 0., 3, 1e-7)
    print("max|psi_1|=%.3g max|psi_2|=%.3g max|psi_3|=%.3g; relative defect of the linear equations: %.1e %.1e %.1e" % (size(x1), size(x2), size(x3), np.abs(A @ x1).max() / size(x1) / np.abs(A).max(), np.abs(A @ x2 + f2).max() / np.abs(f2).max(), np.abs(A @ x3 + f3).max() / np.abs(f3).max()))
    print("max over z of |max_p J_2 - max_p J_1| for the partial sums of order 1, 2, 3:")
    for c in (8e-6, 4e-6, 2e-6, 1e-6):
        r = [np.abs(defect(x)).max() for x in (c * x1, c * x1 + c * c * x2, c * x1 + c * c * x2 + c ** 3 * x3)]
        print("   c=%.0e:  %.2e  %.2e  %.2e     divided by c^2, c^3, c^4: %.2e %.2e %.2e" % ((c,) + tuple(r) + tuple(q / c ** k for q, k in zip(r, (2, 3, 4)))), flush=True)
    c = 3e-6; X = [c * x1, c * x1 + c * c * x2, c * x1 + c * c * x2 + c ** 3 * x3]; g = np.zeros(sum(Ns)); g[1] = size(X[2]) / size(np.eye(sum(Ns))[1]); Ks = [body(x) for x in X + [g]]
    tt = np.linspace(-1, 1, 4001); print("c=%.0e: max|psi|=%.2e; smallest radius of curvature of K_1 %.3f, of K_2 %.3f" % (c, size(X[2]), K1.fun(tt.copy())[3].min(), Ks[2].fun(tt.copy())[3].min()))
    print("brute force:  z     M(K_1)          M(K)-M(K_1) for the partial sums of order 1, 2, 3 and for another flat psi of the same size;    P(K_2)-P(K_1)")
    for z in (.3, .72, .75, .8, .85, .9):
        p0 = float(K1.maxJ(np.array([z]), nq=120)[1][0]); m0 = max_section(K1, z, p0)[0]; Pr = [area_projection(K, z) for K in (K1, Ks[2])]
        print("            %.2f  %.12f   " % (z, m0) + "  ".join("%+.1e" % (max_section(K, z, p0)[0] - m0) for K in Ks) + "       %+.1e" % (Pr[1] - Pr[0]), flush=True)
