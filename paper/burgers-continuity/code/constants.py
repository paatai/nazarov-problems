"""Constants of Theorem 7.1 and Theorem A (exact symbolic check plus a numerical table).

Run: python3 constants.py > constants.txt
"""
import sympy as sp
import mpmath as mp

r, th, M = sp.symbols("r theta M", positive=True)

A1 = (1 + th) ** (1 + 2 * r) / (th ** (2 * r) * (1 - th) * (1 - 2 * r))
A2 = (M + 1) ** (2 + 2 * r) / ((1 + th) * th ** (1 + 2 * r))
lead = (1 + 1 / M) ** (1 + 2 * r)

K_general = lead + (A1 + A2) / 2
K_claim = 2 ** (1 + 2 * r) + 3 ** (1 + 2 * r) / (2 * (1 - 2 * r)) + 2 ** (3 + 4 * r) / 3

K_half_one = sp.simplify(K_general.subs({th: sp.Rational(1, 2), M: 1}))
A1_half = sp.simplify(A1.subs(th, sp.Rational(1, 2)))
A2_half_one = sp.simplify(A2.subs({th: sp.Rational(1, 2), M: 1}))
print("A1(theta=1/2)           =", A1_half, "   expected 3^(1+2r)/(1-2r):",
      sp.simplify(sp.expand_power_base(A1_half - 3 ** (1 + 2 * r) / (1 - 2 * r), force=True)) == 0)
print("A2(theta=1/2, M=1)      =", A2_half_one, "   expected 2^(4+4r)/3:",
      sp.simplify(sp.expand_power_base(A2_half_one - 2 ** (4 + 4 * r) / 3, force=True)) == 0)
diff = sp.simplify(sp.expand_power_base(sp.powsimp(K_half_one - K_claim, force=True), force=True))
print("K(theta=1/2, M=1) - K_r =", diff)
for rv in [sp.Rational(1, 10), sp.Rational(3, 10), sp.Rational(9, 20)]:
    print(f"   check at r={rv}: {sp.N(K_half_one.subs(r, rv) - K_claim.subs(r, rv), 30)}")


def c_r_quad(rv):
    # 4 sin^2(pi s) = 2 - 2 cos(2 pi s); on (1, inf) integrate the constant part exactly
    head = mp.quad(lambda s: 4 * mp.sin(mp.pi * s) ** 2 * s ** (-1 - 2 * rv), [0, 0.5, 1])
    tail = 1 / rv - 2 * mp.quadosc(lambda s: mp.cos(2 * mp.pi * s) * s ** (-1 - 2 * rv), [1, mp.inf], period=1)
    return 2 * (head + tail)


def c_r_closed(rv):
    return 2 * mp.pi * (2 * mp.pi) ** (2 * rv) / (mp.gamma(1 + 2 * rv) * mp.sin(mp.pi * rv))


mp.mp.dps = 20
print("\nNormalising constant c_r = int_R 4 sin^2(pi s) |s|^(-1-2r) ds:")
print("   r      quadrature              2pi(2pi)^(2r)/(Gamma(1+2r) sin(pi r))")
for rv in [0.1, 0.25, 0.3, 0.45]:
    print(f"   {rv:<5}  {mp.nstr(c_r_quad(rv), 15):<22}  {mp.nstr(c_r_closed(rv), 15)}")

print("\nK_r = 2^(1+2r) + 3^(1+2r)/(2(1-2r)) + 2^(3+4r)/3   (Theorem A, theta=1/2, M=1)")
print("   r      2^(1+2r)   3^(1+2r)/(2(1-2r))   2^(3+4r)/3     K_r      15+9/(2(1-2r))")
for rv in [0.01, 0.05, 0.1, 0.2, 0.3, 0.4, 0.45, 0.49, 0.499]:
    t1 = 2 ** (1 + 2 * rv)
    t2 = 3 ** (1 + 2 * rv) / (2 * (1 - 2 * rv))
    t3 = 2 ** (3 + 4 * rv) / 3
    print(f"   {rv:<6} {t1:9.4f}   {t2:14.4f}      {t3:10.4f}   {t1+t2+t3:10.4f}   {15+9/(2*(1-2*rv)):10.4f}")

print("\nOther admissible choices in Theorem 7.1 (leading factor and A1, A2):")
for thv, Mv in [(0.5, 1.0), (0.5, 4.0), (0.3, 10.0)]:
    for rv in [0.3, 0.45]:
        a1 = float(A1.subs({th: thv, r: rv}))
        a2 = float(A2.subs({th: thv, M: Mv, r: rv}))
        ld = float(lead.subs({M: Mv, r: rv}))
        print(f"   theta={thv}, M={Mv:<4}, r={rv}: (1+1/M)^(1+2r)={ld:.4f}, A1={a1:.4f}, A2={a2:.4f}")

# Section 9.1: minimise K(theta, M) = (1+1/M)^(1+2r) + (A1 + A2)/2 over 0 < theta < 1, M >= theta
from scipy.optimize import minimize
Kf = sp.lambdify((th, M, r), K_general, "math")


def K_opt(rv):
    best = None
    for th0 in (0.2, 0.35, 0.5, 0.65):
        for M0 in (0.5, 1.0, 2.0):
            # theta = 1/(1+e^-a), M = theta + e^b
            f = lambda p: Kf(1 / (1 + mp.e ** -p[0]), 1 / (1 + mp.e ** -p[0]) + mp.e ** p[1], rv)
            p0 = [float(mp.log(th0 / (1 - th0))), float(mp.log(max(M0 - th0, 1e-3)))]
            res = minimize(lambda p: float(f(p)), p0, method="Nelder-Mead",
                           options={"xatol": 1e-10, "fatol": 1e-12, "maxiter": 20000})
            if best is None or res.fun < best.fun:
                best = res
    a, b = best.x
    thv = 1 / (1 + float(mp.e) ** -a)
    return best.fun, thv, thv + float(mp.e) ** b


print("\nOptimising theta and M in Theorem 7.1 (with E_1, E_2 <= C(u_0)/2):")
print("   r       K_r        min K(theta,M)   at theta, M         relative decrease")
for rv in [0.1, 0.2, 0.3, 0.4, 0.45, 0.49, 0.499]:
    Kr = float(K_claim.subs(r, rv))
    Km, thv, Mv = K_opt(rv)
    print(f"   {rv:<6} {Kr:10.4f}   {Km:10.4f}       {thv:.3f}, {Mv:.3f}        {1 - Km / Kr:.3f}")
