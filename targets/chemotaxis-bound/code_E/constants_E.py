"""Arithmetic checks for constructor_E.md (Lemmas E2-E4, Proposition E5, Theorem E). Evidence for the arithmetic only.
Usage: python3 constants_E.py
"""
import numpy as np

r1 = 2 ** -0.5


def eps_ratio(g, V):
    """eps(g, V) / (g^2 e^{-3g/32}), evaluated without overflow (L = 3 beta0/16 = 3g/32 - 3/4)."""
    b0 = g / 2 - 4
    L = 3 * b0 / 16
    num = b0 ** 2 * V / 16 + b0 ** 1.5 * (3 * V) ** 0.5 / 8
    return np.exp(0.75) * (num / (-np.expm1(-L)) + 1) / g ** 2


def eps(g, V):
    return eps_ratio(g, V) * g ** 2 * np.exp(-3 * g / 32)


def K(g):
    return max(640 * np.pi, 66.9 + 60.9 * g ** 0.25)


ok = True


def check(name, val, bound):
    global ok
    good = val <= bound
    ok &= good
    print(f"{'ok ' if good else 'BAD'} {name}: {val:.6g} <= {bound:.6g}")


gs = np.exp(np.linspace(np.log(100), np.log(1e12), 4000))
check("a1/(r1/2) at gamma=100", 2 + 2 * 2 ** 0.5 / 10, 2.3)
check("a/rho for a>a1: 1+2/(gamma a1)", 1 + 2 / (100 * (r1 + 0.1)), 1.03)
check("e^(1/4)*2.3", np.exp(0.25) * 2.3, 2.954)
check("J(3/2) with a=r1", 12 / r1 ** 2 + 8 * 1.5 ** 0.5 / r1, 37.9)
check("16*b/a^2*sqrt(3/2) with b/a^2<=4", 16 * 4 * 1.5 ** 0.5, 78.4)
check("8*(b/a)*(1/2) with b/a<=2sqrt2", 8 * 2 * 2 ** 0.5 / 2, 11.4)
check("sqrt(8 pi)*2*sqrt(2)", (8 * np.pi) ** 0.5 * 2 * 2 ** 0.5, 14.2)
check("sqrt(2)+sqrt(4 pi)(6.3/sqrt2)", 2 ** 0.5 + (4 * np.pi) ** 0.5 * 6.3 / 2 ** 0.5, 17.3)
check("sqrt(4 pi)*2*sqrt(2)", (4 * np.pi) ** 0.5 * 2 * 2 ** 0.5, 10.1)
check("12.2+1.78*2*sqrt(2)", 1.78 * 2 * 2 ** 0.5, 5.04)
check("K_gamma/gamma^(1/4), gamma>=100", max(K(g) / g ** 0.25 for g in gs), 636)
check("1.78*sqrt(2)", 1.78 * 2 ** 0.5, 2.52)
z = np.linspace(1, 1e4, 200001)
check("arcsinh z - log(3z), z>=1", float(np.max(np.arcsinh(z) - np.log(3 * z))), 0.0)
# exponentially small terms, sup over gamma >= 100
t1 = max(K(g) * (17.3 + 10.1 * g ** 0.5) * eps(g, 0.5) ** 0.5 for g in gs)
t2 = max(37.9 * (1 + 14.2 * g ** 0.5) * eps(g, 1.5) for g in gs)
t3 = max(2 ** (-g / 4) * K(g) for g in gs)
print(f"    eps(100,1/2)={eps(100, 0.5):.4g}, eps(100,3/2)={eps(100, 1.5):.4g}, eps(100,2)={eps(100, 2):.4g}")
print(f"    sup_g K(17.3+10.1 g^.5) eps(g,1/2)^.5 = {t1:.4g}   (term (i))")
print(f"    sup_g 37.9(1+14.2 g^.5) eps(g,3/2) = {t2:.4g}   (excursion part of (iii))")
print(f"    sup_g 2^(-g/4) K(g) = {t3:.4g}   (case (c), rho<r/2)")
check("sup eps(g,2)/(g^2 e^{-3g/32}), gamma>=100", max(eps_ratio(g, 2.0) for g in gs), 10.0)


def theorem_E_bound(g, CA):
    A = CA * g ** 0.5
    omega2 = A * 2.954 * (37.9 + np.pi ** 0.5 * (78.4 + 11.4 * np.log(216 * g)) + 37.9 * (1 + 14.2 * g ** 0.5) * eps(g, 1.5))
    omega3 = K(g) * (12.2 + 2.52 * (g ** 0.25 + 2 / g))
    omega1 = K(g) * (17.3 + 10.1 * g ** 0.5) * eps(g, 0.5) ** 0.5
    E5 = (omega1 + omega2 + omega3) / (2 * np.pi)
    caseC = (12.2 + 5.04 * g ** 0.5) * (3.2 + 3.6 + 16 * CA ** 0.5 + 2 ** (-g / 4) * K(g)) / (2 * np.pi)
    caseD1 = K(g) / (2 * np.pi) * (12.3 + 3.56 * g ** 0.25)
    far = 18.3 * K(g) / (2 * np.pi) + 700 + 680 * g ** 0.25
    return max(E5, caseC, caseD1, far, 320), E5, caseC, caseD1, far


# one explicit (unoptimized) constant for Theorem E
for CA in [7.76, 60.0]:
    sup = max(theorem_E_bound(g, CA)[0] / (g ** 0.5 * np.log(g)) for g in gs)
    print(f"    C_A={CA}: sup over gamma in [1e2,1e12] of bound/(g^.5 log g) = {sup:.4g}")
    for g in [1e2, 1e4, 4e8, 1e12]:
        M, E5, cC, cD, far = theorem_E_bound(g, CA)
        print(f"      gamma={g:.0e}: E5={E5:.3g} (c)={cC:.3g} (d,D1')={cD:.3g} far={far:.3g}  ratio={M / (g ** 0.5 * np.log(g)):.4g}")
print("ALL OK" if ok else "SOME CHECK FAILED")
