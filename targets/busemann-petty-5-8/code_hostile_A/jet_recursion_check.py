"""Hostile check of Theorem 3.6 (constructor_A.md): n = 4 bodies of revolution, jets at the pole and the equator.

(BP5) for n = 4, integrated:  G(s) = int_0^s g(z) dz = C' s / H(s),  g(z) = rho(arccos z)^3,  H(s) = h(arcsin s).
Germs (all even):
  equator support  H = sum E_j w^{2j}, w = cos(alpha);   equator radial  g = sum e_j z^{2j}, z = sin(elevation)
  pole support     H = sum P_j s^{2j}, s = sin(alpha);   pole radial     g = sum p_j y^{2j}, y = sin(psi)
  (i)  int_0^s g_eq = C' s / H_pole(s)                                   (s -> 0)
  (ii) int_0^w g_pole(y) y (1-y^2)^(-1/2) dy = C'/R - C' sqrt(1-w^2)/H_eq(w)   (w -> 0)
Exact rational arithmetic (fractions.Fraction) on truncated power series.  Checks, for several rational (R, Z):
  (1) triangularity of support->radial at both points: e_m (p_m) unchanged when E_j (P_j), j > m, are perturbed;
  (2) the coefficient equations are affine in the new unknown, with the pivots claimed (C'/E_0^2 and C'/P_0^2);
  (3) the recursion started from (R, Z), C' = R^3 Z, reproduces exactly the jets of the ellipse E_{R,Z} to order 2J;
  (4) negative control: a wrong C' (C' != R^3 Z) makes the m = 0 equations inconsistent.
"""
from fractions import Fraction as F
import random

N = 26  # series length (powers 0..N-1)
J = 11  # orders m = 1..J checked


def mul(a, b):
    c = [F(0)] * N
    for i, x in enumerate(a):
        if x == 0:
            continue
        for j in range(N - i):
            if b[j] != 0:
                c[i + j] += x * b[j]
    return c


def add(*ss):
    return [sum(t) for t in zip(*ss)]


def scal(k, a):
    return [k * x for x in a]


def inv(a):
    b = [F(0)] * N
    b[0] = 1 / a[0]
    for n in range(1, N):
        b[n] = -sum(a[k] * b[n - k] for k in range(1, n + 1)) / a[0]
    return b


def powr(a, r, a0r):
    """a^r for a series with a[0] > 0; a0r = a[0]^r supplied exactly."""
    # b = a0r * (1 + u)^r, u = a/a0 - 1, via the ODE  a b' = r a' b
    b = [F(0)] * N
    b[0] = a0r
    for n in range(1, N):
        # n a0 b_n = sum_{k=1}^{n} (r k - (n - k)) a_k b_{n-k}
        b[n] = sum((r * k - (n - k)) * a[k] * b[n - k] for k in range(1, n + 1)) / (n * a[0])
    return b


def deriv(a):
    return [(i + 1) * a[i + 1] for i in range(N - 1)] + [F(0)]


def integ(a):
    return [F(0)] + [a[i] / (i + 1) for i in range(N - 1)]


def compose(a, b):
    """a(b(x)), b[0] = 0."""
    assert b[0] == 0
    res = [F(0)] * N
    p = [F(1)] + [F(0)] * (N - 1)
    for k in range(N):
        if a[k] != 0:
            res = add(res, scal(a[k], p))
        p = mul(p, b)
    return res


def revert(a):
    """inverse series of a (a[0]=0, a[1]!=0)."""
    x = [F(0), F(1)] + [F(0)] * (N - 2)
    b = [F(0), 1 / a[1]] + [F(0)] * (N - 2)
    for _ in range(N):
        err = add(compose(a, b), scal(-1, x))
        if all(e == 0 for e in err):
            break
        b = add(b, scal(-1 / a[1], err))
    return b


def fact(k):
    r = 1
    for i in range(2, k + 1):
        r *= i
    return r


SIN = [F(0)] * N
COS = [F(0)] * N
for k in range(N):
    if k % 2 == 1:
        SIN[k] = F((-1) ** (k // 2), fact(k))
    else:
        COS[k] = F((-1) ** (k // 2), fact(k))


def even_series(coefs):
    a = [F(0)] * N
    for j, c in enumerate(coefs):
        if 2 * j < N:
            a[2 * j] = F(c)
    return a


def radial_from_support(coefs, where):
    """coefs: support germ as even series in w = sin(nu) (equator) or s = sin(alpha) (pole).
    returns g = rho^3 as even series in z = sin(elevation) (equator) or y = sin(psi) (pole)."""
    h = compose(even_series(coefs), SIN)  # h as function of the angle (nu or alpha)
    hp = deriv(h)
    if where == "eq":  # Y = (h cos nu - h' sin nu, h sin nu + h' cos nu); z = Y_z/|Y|
        Ya = add(mul(h, COS), scal(-1, mul(hp, SIN)))
        Yb = add(mul(h, SIN), mul(hp, COS))
    else:  # Y = (h sin a + h' cos a, h cos a - h' sin a); y = Y_r/|Y|
        Yb = add(mul(h, SIN), mul(hp, COS))
        Ya = add(mul(h, COS), scal(-1, mul(hp, SIN)))
    rho2 = add(mul(Ya, Ya), mul(Yb, Yb))
    r0 = F(coefs[0])
    rho = powr(rho2, F(1, 2), r0)
    t = mul(Yb, inv(rho))  # z (equator) or y (pole) as a function of the angle
    ang = revert(t)
    g = powr(rho2, F(3, 2), r0 ** 3)
    return compose(g, ang)


def ellipse_support_eq(R, Z):  # sqrt(R^2 (1-w^2) + Z^2 w^2)
    a = [F(0)] * N
    a[0] = F(R) ** 2
    a[2] = F(Z) ** 2 - F(R) ** 2
    return powr(a, F(1, 2), F(R))


def ellipse_support_pole(R, Z):  # sqrt(Z^2 (1-s^2) + R^2 s^2)
    a = [F(0)] * N
    a[0] = F(Z) ** 2
    a[2] = F(R) ** 2 - F(Z) ** 2
    return powr(a, F(1, 2), F(Z))


ISQ = powr([F(1), F(0), F(-1)] + [F(0)] * (N - 3), F(-1, 2), F(1))  # (1-y^2)^(-1/2)
SQ = powr([F(1), F(0), F(-1)] + [F(0)] * (N - 3), F(1, 2), F(1))  # (1-w^2)^(1/2)


def eq_ii_coeff(Ecoefs, gpole, Cp, R, m):
    lhs = integ(mul(gpole, mul([F(0), F(1)] + [F(0)] * (N - 2), ISQ)))
    rhs = add([F(Cp) / F(R)] + [F(0)] * (N - 1), scal(-F(Cp), mul(SQ, inv(even_series(Ecoefs)))))
    return (lhs[2 * m] - rhs[2 * m])


def eq_i_coeff(geq, Pcoefs, Cp, m):
    lhs = integ(geq)
    rhs = scal(F(Cp), mul([F(0), F(1)] + [F(0)] * (N - 2), inv(even_series(Pcoefs))))
    return lhs[2 * m + 1] - rhs[2 * m + 1]


out = []
random.seed(1)
for (R, Z) in [(F(1), F(3, 5)), (F(2), F(7, 3)), (F(5, 4), F(5, 4))]:
    Cp = R ** 3 * Z
    E = [R] + [F(0)] * J
    P = [Z] + [F(0)] * J
    ell_E = ellipse_support_eq(R, Z)
    ell_P = ellipse_support_pole(R, Z)
    tri_ok = True
    piv = []
    for m in range(1, J + 1):
        gpole = radial_from_support(P[:m], "pole")  # needs p_0..p_{m-1} only
        # triangularity spot check: perturb P_m, P_{m+1}: p_0..p_{m-1} must not change
        Ppert = P[:m] + [F(random.randint(-9, 9), 7), F(random.randint(-9, 9), 11)]
        gp2 = radial_from_support(Ppert, "pole")
        tri_ok &= all(gpole[2 * j] == gp2[2 * j] for j in range(m))
        c0 = eq_ii_coeff(E[:m] + [F(0)], gpole, Cp, R, m)
        c1 = eq_ii_coeff(E[:m] + [F(1)], gpole, Cp, R, m)
        c2 = eq_ii_coeff(E[:m] + [F(2)], gpole, Cp, R, m)
        affine = (c2 - c1) == (c1 - c0)
        slope_ii = c1 - c0
        E[m] = -c0 / slope_ii
        geq = radial_from_support(E[:m + 1], "eq")
        Epert = E[:m + 1] + [F(random.randint(-9, 9), 5), F(random.randint(-9, 9), 13)]
        ge2 = radial_from_support(Epert, "eq")
        tri_ok &= all(geq[2 * j] == ge2[2 * j] for j in range(m + 1))
        d0 = eq_i_coeff(geq, P[:m] + [F(0)], Cp, m)
        d1 = eq_i_coeff(geq, P[:m] + [F(1)], Cp, m)
        d2 = eq_i_coeff(geq, P[:m] + [F(2)], Cp, m)
        affine &= (d2 - d1) == (d1 - d0)
        slope_i = d1 - d0
        P[m] = -d0 / slope_i
        piv.append((m, affine, abs(slope_ii) == Cp / R ** 2, abs(slope_i) == Cp / Z ** 2))
        if m <= 2:
            out.append(f"   m={m}: affine={affine}, slope(ii)={slope_ii} (C'/E0^2={Cp / R ** 2}), "
                       f"slope(i)={slope_i} (C'/P0^2={Cp / Z ** 2})")
    match = all(E[m] == ell_E[2 * m] for m in range(J + 1)) and all(P[m] == ell_P[2 * m] for m in range(J + 1))
    out.append(f"R={R}, Z={Z}: triangularity spot checks OK: {tri_ok}")
    out.append(f"   affine with pivots C'/E0^2 (ii) and C'/P0^2 (i) at every order m=1..{J}: "
               f"{all(a and b and c for (_, a, b, c) in piv)}")
    out.append(f"   recursion = ellipse jets (E_m, P_m), m=0..{J} (orders up to {2 * J}): {match}")
    out.append(f"   E_1..E_3 = {[str(x) for x in E[1:4]]}; ellipse: {[str(ell_E[2 * k]) for k in range(1, 4)]}")
    # m = 0 consistency of (i)/(ii): e_0 = R^3, p_0 = Z^3 and C' = R^3 Z
    geq0 = radial_from_support([R], "eq")
    gp0 = radial_from_support([Z], "pole")
    out.append(f"   m=0: e_0 = {geq0[0]} (R^3 = {R ** 3}), p_0 = {gp0[0]} (Z^3 = {Z ** 3}); "
               f"(i) at s^1: e_0 - C'/P_0 = {geq0[0] - Cp / Z}; (ii) at w^0: C'/R - C'/E_0 = {Cp / R - Cp / R}")
    bad = Cp * F(11, 10)
    out.append(f"   negative control C' -> 1.1 C': (i) at s^1 residual = {geq0[0] - bad / Z} (nonzero => inconsistent)")
print("\n".join(out))
open("jet_recursion_check.txt", "w").write("\n".join(out) + "\n")
