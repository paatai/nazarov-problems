# Curated by Paata Ivanisvili
# Numerical evidence only (not a proof) for claim P5 of targets/dini-threshold/blind_statements_A.md.
#
# (i)   W(eps) := int_0^inf sigma |K_eps(sigma)^* u|^2 dsigma, computed in closed form (Gram matrix of the exponentials, 60 digits).
# (ii)  the same quantity from the matrix ODE A f' = -(I-Q) f, f(0) = A^{-1}u, via the identity
#       int_0^inf sigma |f|^2 = <X2 f0, f0>, X2 from two Lyapunov equations  (independent of the closed form).
# (iii) the limit eps -> 0 of formula (7.1), and the claimed lower bound.
import mpmath as mp
import numpy as np
from scipy.linalg import solve_continuous_lyapunov

mp.mp.dps = 60


def closed_form(N, gamma, eps):
    eps = mp.mpf(eps)
    s = [eps ** n for n in range(2 * N)]  # eigenvalues of A

    def gram(al, be):  # (g_al, g_be)_*, g_al = exp(-sigma/al)/al
        return al * be / (al + be) ** 2

    total = mp.mpf(0)
    # odd components N^{-1/2} g_{beta_b}
    for b in range(N):
        total += gram(s[2 * b + 1], s[2 * b + 1]) / N
    # even components: coefficients in the basis g_{alpha_a}, g_{beta_b}
    for a in range(N):
        al = s[2 * a]
        coef = {2 * a: mp.mpf(0)}
        for b in range(N):
            be = s[2 * b + 1]
            q = (gamma / mp.pi) / (b - a + mp.mpf(1) / 2)
            coef[2 * a] += q * al / (al - be) / mp.sqrt(N)
            coef[2 * b + 1] = -q * be / (al - be) / mp.sqrt(N)
        for i, ci in coef.items():
            for j, cj in coef.items():
                total += ci * cj * gram(s[i], s[j])
    return total


def limit_71(N, gamma):
    tot = mp.mpf(0)
    for a in range(N):
        row = [(gamma / mp.pi) / (b - a + mp.mpf(1) / 2) for b in range(N)]
        tot += sum(row[a:]) ** 2 + sum(r ** 2 for r in row[:a])
    return (1 + tot / N) / 4


def lyapunov(N, gamma, eps):
    # f' = -M f, M = A^{-1}(I-Q);  X1 = int e^{-sM^T} e^{-sM} ds, X2 = int s e^{-sM^T} e^{-sM} ds
    n = 2 * N
    A = np.diag([eps ** k for k in range(n)])
    Q = np.zeros((n, n))
    for a in range(N):
        for b in range(N):
            Q[2 * a, 2 * b + 1] = gamma / np.pi / (b - a + 0.5)
    M = np.linalg.solve(A, np.eye(n) - Q)
    X1 = solve_continuous_lyapunov(-M.T, -np.eye(n))
    X2 = solve_continuous_lyapunov(-M.T, -X1)
    u = np.zeros(n)
    u[1::2] = N ** -0.5
    f0 = np.linalg.solve(A, u)
    return f0 @ X2 @ f0, np.linalg.norm(Q, 2)


if __name__ == "__main__":
    print("Lyapunov check (double precision) against the closed form")
    for N, eps in [(2, 0.3), (3, 0.3), (3, 0.5), (4, 0.5)]:
        ly, nq = lyapunov(N, 0.9, eps)
        print(f"N={N} eps={eps}: Lyapunov {ly:.10f}  closed form {mp.nstr(closed_form(N, mp.mpf('0.9'), eps), 11)}  |Q|={nq:.6f}")
    print("limit eps->0 (gamma = 0.9 and 0.25)")
    for gamma in (mp.mpf("0.9"), mp.mpf("0.25")):
        for N in (2, 4, 8, 16, 32):
            lim = limit_71(N, gamma)
            vals = [mp.nstr(closed_form(N, gamma, e), 8) for e in ("1e-1", "1e-2", "1e-4")]
            low = (1 + (gamma / mp.pi) ** 2 * (mp.log(2 * N + 1) - 1) ** 2) / 4
            print(f"gamma={mp.nstr(gamma,3)} N={N:3d}: W(1e-1,1e-2,1e-4)={vals}  limit(7.1)={mp.nstr(lim,8)}  "
                  f"lower bound 1/4[..]={mp.nstr(low,8)}  claimed={mp.nstr(low/(1+gamma),8)}")
