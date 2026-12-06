"""Exact symbolic computations for the reduced 3-parameter problem (Section 4-5 of constructor_A.md).

Psi(n) for n = s*delta_{1-t} + c*delta_1 (two-atom measure on [0,1]) equals J(s,t,c) below.
Everything here is exact rational arithmetic (sympy); floating output is only for display.
"""
import sympy as sp

s, t, c, k, m, S, T = sp.symbols('s t c k m S T')


def moments_two_atom(s, t, c):
    r0 = 1 - t
    return [s + c, s * r0 + c, s * r0 ** 2 + c, s * r0 ** 3 + c]


def Psi_from_moments(m0, m1, m2, m3):
    A = 1 - m2 / 2
    Ma = -sp.Rational(1, 2) + (3 * m2 - m3) / 6
    H = m0 - m1
    X = -(m0 - 2 * m1 + m2) / 2
    return (-A + 2 * X) / (2 + 2 * H) - Ma / A


def main():
    J = sp.factor(sp.together(Psi_from_moments(*moments_two_atom(s, t, c))))
    print("J(s,t,c) =", J)
    # direct formula from the pentagon/hexagon family (independent derivation)
    q = s * (1 - t) ** 2
    A = 1 - q / 2 - c / 2
    Ma = -sp.Rational(1, 2) + q * (2 + t) / 6 + c / 3
    Jdirect = -(A + s * t ** 2) / (2 * (1 + s * t)) - Ma / A
    assert sp.simplify(J - Jdirect) == 0

    # compact coordinates m = s(1-t)
    Num = (1 - t) * (4 * m * (1 + t + t ** 2) - m ** 2 * (t ** 2 + 2 * t + 3) + 4 * c - 3 * c ** 2) - c * m * (6 - 4 * t)
    Den = 12 * (1 - t + m * t) * (2 - m * (1 - t) - c)
    assert sp.simplify(J.subs(s, m / (1 - t)) - Num / Den) == 0
    print("compact form verified: J = Num/Den with Num =", sp.expand(Num), "; Den =", Den)
    Phi = sp.expand(k * Den - Num)
    print("Phi(m,t,c;k) = k*Den - Num =", Phi)

    # critical equations of J0(s,t) = J(s,t,0)
    J0 = J.subs(c, 0)
    n0, d0 = sp.fraction(sp.factor(J0))
    dJs = sp.factor(sp.diff(n0, s) * d0 - n0 * sp.diff(d0, s))
    dJt = sp.factor(sp.diff(n0, t) * d0 - n0 * sp.diff(d0, t))
    print("num dJ0/ds =", dJs)
    print("num dJ0/dt =", dJt)
    Es = 3*s**2*t**5 - s**2*t**4 + 2*s**2*t**3 + 2*s**2*t**2 - 9*s**2*t + 3*s**2 + 4*s*t**3 + 4*s*t**2 + 4*s*t - 12*s + 8*t**2 + 8*t + 8
    Et = (s**3*t**6 - 4*s**3*t**5 + 3*s**3*t**4 + 8*s**3*t**3 - 17*s**3*t**2 + 12*s**3*t - 3*s**3 + 2*s**2*t**5
          - 20*s**2*t**4 + 12*s**2*t**3 + 16*s**2*t**2 - 22*s**2*t + 12*s**2 + 4*s*t**4 - 40*s*t**3 + 12*s*t**2
          + 8*s*t - 8*s - 24*t**2)
    assert sp.expand(dJs + 12 * (t - 1) * Es) == 0
    assert sp.expand(dJt - 12 * s * Et) == 0

    p6 = t**6 + 2*t**5 + 8*t**4 + 6*t**3 + 7*t**2 + 16*t - 4
    R = sp.factor(sp.resultant(Es, Et, s))
    print("Res_s(Es,Et) =", R)
    assert sp.Poly(p6, t).is_irreducible
    sigma = t**5/36 - t**4/12 + 5*t**3/36 - 19*t**2/36 + sp.Rational(4, 3)*t + sp.Rational(7, 9)
    # exact check that (sigma(t*), t*) solves both critical equations, for every root t* of p6
    for E in (Es, Et):
        r = sp.Poly(sp.expand(E.subs(s, sigma)), t).rem(sp.Poly(p6, t))
        assert r.is_zero, r
    print("verified: Es(sigma(t),t) = Et(sigma(t),t) = 0 mod p6(t)")

    # minimal polynomials
    ms = sp.factor(sp.resultant(p6, S - sigma, t))
    print("minpoly of s*:", ms)
    Kexpr = sp.together(J0.subs(s, sigma))
    kn, kd = sp.fraction(Kexpr)
    mk = sp.factor_list(sp.resultant(p6, sp.expand(kn - k * kd), t))
    print("minpoly of kappa (factor list):", mk)
    pk = 360*k**6 + 1992*k**5 + 3876*k**4 - 1890*k**3 + 129*k**2 + 34*k - 3
    assert sp.Poly(pk, k).is_irreducible
    # number of real roots of pk in (0, oo) and of p6 in (0,1): Sturm
    print("real roots of pk in (0,1):", sp.Poly(pk, k).count_roots(0, 1), " in (-oo,0):", sp.Poly(pk, k).count_roots(-100, 0))
    print("real roots of p6 in (0,1):", sp.Poly(p6, t).count_roots(0, 1), " total real:", sp.Poly(p6, t).count_roots())
    print("isolating interval of t*:", sp.Poly(p6, t).intervals(eps=sp.Rational(1, 10**30)))
    print("isolating interval of kappa:", [iv for iv in sp.Poly(pk, k).intervals(eps=sp.Rational(1, 10**30)) if iv[0][0] > 0])
    print("all real roots of pk (isolating intervals):", sp.Poly(pk, k).intervals())
    from sympy.polys.numberfields.galoisgroups import galois_group
    print("Galois group of pk:", galois_group(sp.Poly(pk, k), by_name=True)[0],
          "; of p6:", galois_group(sp.Poly(p6, t), by_name=True)[0])

    # other natural quantities at the optimum
    tt = [rt for rt in sp.Poly(p6, t).nroots(n=40) if rt.is_real and 0 < rt < 1][0]
    ss = sigma.subs(t, tt)
    mm = ss * (1 - tt)
    vals = dict(t=tt, s=ss, m=mm, a=1 - mm, A=1 - ss * (1 - tt) ** 2 / 2, H=ss * tt)
    for name, v in vals.items():
        print(name, sp.N(v, 30))
    # minimal polynomials of a = W(-1) = 1 - m*, and of c_p*, c_a*
    for name, expr in [("a=1-m", 1 - sigma * (1 - t)), ("r0=1-t", 1 - t), ("H=st", sigma * t)]:
        mp_ = sp.factor_list(sp.resultant(p6, sp.expand(S - expr), t))
        print("minpoly", name, mp_)
    return Phi


if __name__ == "__main__":
    main()
