"""Remark 4.6 (half-plane constant) derived from Dzhrbashyan's Theorem 1, condition (4), independently of
the closed form printed in main.tex.

Dzhrbashyan (1957), Theorem 1, condition (4):
    liminf_R { (1/R) int_0^pi q(R sin th) sin th d th + (1/R^2) int_1^R x ( int_1^x log|Phi(u)Phi(-u)| u^-2 du ) dx } = -inf,
with Phi(x) = (2 pi)^{-1/2} int f(t) e^{-ixt} dt and q the Young dual of p(t) (here p(t) = B1 t^P, B1 < B).
In the normalization of main.tex, fhat(xi) = sqrt(2 pi) Phi(2 pi xi), so a decay exp(-B'|xi|^Q) of fhat on R_-
is a decay exp(-B' (|u|/(2 pi))^Q) of Phi at -u; Lemma R does not change the leading term.  Hence (4) holds iff
    J_Q / (Q (P B)^{Q/P})  <  B' / ((2 pi)^Q (Q^2 - 1))      (growth coefficient < decay coefficient, B1 -> B),
which is checked here by quadrature of both coefficients, the Legendre transform being computed numerically.
The resulting threshold for B^{1/P} B'^{1/Q} is compared with (2 pi/P)[(P-1)(Q^2-1) J_Q]^{1/Q} (main.tex) and b_2(P).
"""
import numpy as np
from scipy import integrate, optimize, special

PI = np.pi


def b2(P):
    Q = P / (P - 1)
    return 2 * PI * np.sin(PI / Q) / (P ** (1 / P) * Q ** (1 / Q))


def J(s):
    return np.sqrt(PI) * special.gamma((s + 2) / 2) / special.gamma((s + 3) / 2)


def legendre(y, P, B=1.0):
    """q(y) = sup_{t >= 0} (t y - B t^P), numerically."""
    if y <= 0:
        return 0.0
    tstar = (y / (P * B)) ** (1 / (P - 1))
    res = optimize.minimize_scalar(lambda t: -(t * y - B * t ** P), bounds=(0, 4 * tstar + 1), method="bounded",
                                   options={"xatol": 1e-12 * (tstar + 1)})
    return -res.fun


def main():
    print("1. Legendre transform: numerical sup vs closed form y^Q/(Q (P B)^{Q/P}), B = 1")
    for P in [1.25, 2.0, 5.0]:
        Q = P / (P - 1)
        errs = [abs(legendre(y, P) - y ** Q / (Q * P ** (Q / P))) / (y ** Q / (Q * P ** (Q / P))) for y in [0.3, 2.0, 50.0]]
        print(f"   P={P}: max rel. error {max(errs):.1e}")
    print("2. growth and decay coefficients of (4), and the resulting threshold for B^(1/P) B'^(1/Q)")
    for P in [1.25, 1.5, 2.0, 3.0, 5.0, 10.0]:
        Q = P / (P - 1)
        R = 1e6
        g = integrate.quad(lambda th: legendre(R * np.sin(th), P) * np.sin(th), 0, PI, limit=400)[0] / R / R ** (Q - 1)
        g_exact = J(Q) / (Q * P ** (Q / P))
        # (1/R^2) int_1^R x int_1^x (-(u/(2pi))^Q) u^-2 du dx  =  -(2pi)^-Q (1/R^2) int_1^R x (x^{Q-1}-1)/(Q-1) dx
        Rd = 1e12
        inner = lambda x: (x ** (Q - 1) - 1) / (Q - 1)
        d_num = -(2 * PI) ** (-Q) * integrate.quad(lambda s: np.exp(2 * s) * inner(np.exp(s)), 0, np.log(Rd),
                                                    limit=400, epsrel=1e-12)[0] / Rd ** 2 / Rd ** (Q - 1)
        d_exact = -(2 * PI) ** (-Q) / (Q * Q - 1)
        Bp_crit = g_exact / (-d_exact)            # with B = 1
        K_dz = Bp_crit ** (1 / Q)
        K_paper = (2 * PI / P) * ((P - 1) * (Q * Q - 1) * J(Q)) ** (1 / Q)
        print(f"   P={P:5.2f}: growth coeff {g:.8f} (exact {g_exact:.8f}); decay coeff at R=1e12 {d_num:.8f} "
              f"(limit {d_exact:.8f}); threshold from (4): {K_dz:.10f}; main.tex closed form: {K_paper:.10f}; "
              f"ratio to b2: {K_dz / b2(P):.4f}")
    print("3. constants used in Steps 4b and 6")
    cin = integrate.quad(lambda t: np.sin(t) * np.log(PI / (PI - t)), 0, PI, limit=200)[0]
    cin2 = integrate.quad(lambda s: (1 - np.cos(s)) / s, 0, PI)[0]
    print(f"   int_0^pi sin(t) log(pi/(pi-t)) dt = {cin:.12f} = Cin(pi) = {cin2:.12f} <= pi")


if __name__ == "__main__":
    main()
