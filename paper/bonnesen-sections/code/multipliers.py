"""Exact (sympy) checks of the spherical-harmonic multipliers used in constructor_A.md.

On S^2, for Y in H_k (Funk-Hecke):
  R Y   = 2*pi*P_k(0) * Y                       (R f(u) = int_{C_u} f, C_u = great circle u^perp)
  C Y   = pi * int_{-1}^{1} |t| P_k(t) dt * Y     (C f(u) = 1/2 int_{S^2} |<u,v>| f(v) dv)
  (Delta+2) Y = -(k-1)(k+2) Y
  hemispherical transform: int_{<v,u> > 0} Y(v) dv = 2*pi*int_0^1 P_k(t) dt * Y(u)
Checks:
  (1) R = C o (Delta+2) on every H_k (k even: identity of multipliers; k odd: both sides vanish).
  (2) int_0^1 P_k = P_{k-1}(0)/(k+1) for odd k, hence Q Y = q_k Y with q_k = 2*pi*k*P_{k-1}(0) for odd k
      (Q f(u) = int_{C_u} d_u f = -int_{hemisphere} Delta f = k(k+1) * hemispherical transform).
  (3) beta_L = 2*pi*L^2*(P_{2L-2}(0) - P_{L-1}(0)^2) > 0 for odd L >= 3, = 0 for L = 1,
      and the closed form (C(4j,2j) - C(2j,j)^2)/16^j for L = 2j+1.
"""
import sympy as sp

t = sp.symbols('t', real=True)


def P0(k):
    return sp.legendre(k, 0)


def check_R_equals_C_Delta2(kmax=40):
    for k in range(0, kmax + 1):
        Pk = sp.legendre(k, t)
        c_k = sp.pi * sp.integrate(sp.Abs(t) * Pk, (t, -1, 1))
        c_k = sp.pi * (sp.integrate(-t * Pk, (t, -1, 0)) + sp.integrate(t * Pk, (t, 0, 1)))
        r_k = 2 * sp.pi * P0(k)
        lhs = sp.simplify(-(k - 1) * (k + 2) * c_k)
        assert sp.simplify(lhs - r_k) == 0, (k, lhs, r_k)
    print(f"(1) R = C(Delta+2) on H_k verified exactly for k = 0..{kmax}")


def check_Q_multiplier(kmax=41):
    for k in range(1, kmax + 1, 2):
        Pk = sp.legendre(k, t)
        hemi = sp.integrate(Pk, (t, 0, 1))
        assert sp.simplify(hemi - P0(k - 1) / (k + 1)) == 0, k
    print(f"(2) int_0^1 P_k = P_(k-1)(0)/(k+1) verified for odd k = 1..{kmax}; q_k = 2 pi k P_(k-1)(0)")
    for k in (1, 3, 5, 7, 9):
        print(f"    q_{k} = {sp.nsimplify(2 * sp.pi * k * P0(k - 1))}")


def check_beta(Lmax=61):
    for L in range(1, Lmax + 1, 2):
        beta = 2 * sp.pi * L**2 * (P0(2 * L - 2) - P0(L - 1) ** 2)
        j = (L - 1) // 2
        closed = 2 * sp.pi * L**2 * (sp.binomial(4 * j, 2 * j) - sp.binomial(2 * j, j) ** 2) / sp.Integer(16) ** j
        assert sp.simplify(beta - closed) == 0, L
        if L == 1:
            assert beta == 0
        else:
            assert beta > 0, L
    print(f"(3) beta_L = 2 pi L^2 (P_(2L-2)(0) - P_(L-1)(0)^2): 0 for L=1, > 0 for odd L = 3..{Lmax}")
    for L in (3, 5, 7, 9, 11):
        beta = 2 * sp.pi * L**2 * (P0(2 * L - 2) - P0(L - 1) ** 2)
        print(f"    beta_{L} = {sp.nsimplify(beta)} = {float(beta):.6f}")


def check_bilinear_highest_weight(kmax=9):
    """beta_{k,l} = 2 pi k l (P_{k+l-2}(0) - P_{k-1}(0) P_{l-1}(0)) for odd k, l (top-degree constant of B(Y_k, Y_l))."""
    for k in range(1, kmax + 1, 2):
        row = []
        for l in range(1, kmax + 1, 2):
            b = 2 * sp.pi * k * l * (P0(k + l - 2) - P0(k - 1) * P0(l - 1))
            row.append(f"{float(b):9.4f}")
        print(f"    beta_({k},l), l=1,3,..: " + " ".join(row))


if __name__ == "__main__":
    check_R_equals_C_Delta2()
    check_Q_multiplier()
    check_beta()
    check_bilinear_highest_weight()
