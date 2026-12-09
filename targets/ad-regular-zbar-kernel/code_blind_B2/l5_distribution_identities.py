"""Exact (symbolic) check of the distributional identities used in L5 and in the span version L5'.

Claims checked, as identities of distributions on C (pairing <T, phi> = int T phi dm_2):
  (a) d_zbar C = pi delta                       i.e. <C, -d_zbar phi> = pi phi(0)
  (b) d_zbar^2 K = -pi d_z delta                i.e. <K, d_zbar^2 phi> = pi d_z phi(0)
  (c) P = d_z^2 d_zbar^2 maps
        K    -> -pi d_z^3 delta         <K,  P phi> =  pi d_z^3 phi(0)
        Kbar -> -pi d_zbar^3 delta      <Kb, P phi> =  pi d_zbar^3 phi(0)
        C    ->  pi d_z^2 d_zbar delta  <C,  P phi> = -pi d_z^2 d_zbar phi(0)
        Cbar ->  pi d_z d_zbar^2 delta  <Cb, P phi> = -pi d_z d_zbar^2 phi(0)
  where K = zbar/z^2, Kb = z/zbar^2, C = 1/z, Cb = 1/zbar.

Test functions phi = z^a zbar^b exp(-z zbar), 0 <= a, b <= 5 (these span a dense set of Schwartz functions near 0
for the purpose of checking the local identities; both sides are exact rationals times pi).

Integration rule (exact): int_C z^p zbar^q exp(-|z|^2) dm_2 = pi * p!  if p == q >= 0, and 0 if p != q,
valid whenever p + q >= -1 (absolute integrability near 0).  Wirtinger calculus: z, zb independent symbols.
"""
import sympy as sp

z, zb = sp.symbols('z zb')
G = sp.exp(-z * zb)


def integrate_poly_times_gauss(expr):
    """expr = (Laurent polynomial in z, zb) * exp(-z zb); return int over C exactly."""
    poly = sp.expand(sp.simplify(expr / G))
    total = sp.Integer(0)
    for term in sp.Add.make_args(poly):
        c, mon = term.as_coeff_Mul()
        powers = mon.as_powers_dict()
        pz = int(powers.get(z, 0))
        pzb = int(powers.get(zb, 0))
        assert pz + pzb >= -1, ("non-integrable monomial", term)
        rest = sp.simplify(mon / (z ** pz * zb ** pzb))
        c = c * rest
        if pz == pzb:
            assert pz >= 0
            total += c * sp.pi * sp.factorial(pz)
    return sp.simplify(total)


def at0(expr):
    return sp.simplify(expr.subs({z: 0, zb: 0}))


K = zb / z ** 2
Kb = z / zb ** 2
C = 1 / z
Cb = 1 / zb

ok = True
nonzero = {}
for a in range(6):
    for b in range(6):
        phi = z ** a * zb ** b * G
        dz = lambda f, n=1: sp.diff(f, z, n)
        dzb = lambda f, n=1: sp.diff(f, zb, n)
        checks = [
            ("(a) dzb C = pi delta", integrate_poly_times_gauss(C * (-dzb(phi))), sp.pi * at0(phi)),
            ("(b) dzb^2 K = -pi dz delta", integrate_poly_times_gauss(K * dzb(phi, 2)), sp.pi * at0(dz(phi))),
            ("(c) P K", integrate_poly_times_gauss(K * dz(dzb(phi, 2), 2)), sp.pi * at0(dz(phi, 3))),
            ("(c) P Kbar", integrate_poly_times_gauss(Kb * dz(dzb(phi, 2), 2)), sp.pi * at0(dzb(phi, 3))),
            ("(c) P C", integrate_poly_times_gauss(C * dz(dzb(phi, 2), 2)), -sp.pi * at0(dz(dzb(phi, 1), 2))),
            ("(c) P Cbar", integrate_poly_times_gauss(Cb * dz(dzb(phi, 2), 2)), -sp.pi * at0(dz(dzb(phi, 2), 1))),
        ]
        for name, lhs, rhs in checks:
            if sp.simplify(lhs - rhs) != 0:
                ok = False
                print("MISMATCH", name, "a,b =", a, b, lhs, rhs)
            if rhs != 0:
                nonzero.setdefault(name, []).append(((a, b), rhs))

print("all distributional identities verified on z^a zbar^b exp(-|z|^2), 0<=a,b<=5:", ok)
for name, lst in nonzero.items():
    print(f"  {name}: {len(lst)} test functions with nonzero value, e.g. (a,b)={lst[0][0]} -> {lst[0][1]}")
