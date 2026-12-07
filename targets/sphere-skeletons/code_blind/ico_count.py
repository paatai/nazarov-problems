"""Exact count of the critical points of V for the icosahedral configuration (vertices 0, infinity and the roots of
z^10 + 11 z^5 - 1), via conj(z) = R(z), R = p'/(12 p - z p'), p = z^11 + 11 z^6 - z.

With r = |z|^2 and w = z^5 the equation is (r-11) w^2 + 66 (r-1) w + (1-11 r) = 0.
 * complex pair of roots (discriminant < 0): |w|^2 = (1-11r)/(r-11) = r^5  <=>  r^6 - 11 r^5 + 11 r - 1 = 0;
 * real root w = sigma*rho^5 (rho = |z|): P_sigma(rho) = (rho^2-11) rho^10 + 66 sigma (rho^2-1) rho^5 + 1 - 11 rho^2 = 0.
Each admissible (r, w) gives 5 points z.  Also checks the tetrahedron/octahedron reductions done by hand.
"""
import sympy as sp

r, rho, z = sp.symbols('r rho z', positive=True)

# discriminant of the quadratic in w, as a function of r
disc = sp.expand((66 * (r - 1)) ** 2 - 4 * (r - 11) * (1 - 11 * r))
print('discriminant/400 =', sp.factor(disc / 400))
crit_r = sp.Poly(r ** 6 - 11 * r ** 5 + 11 * r - 1, r)
print('complex case: r^6-11r^5+11r-1 =', sp.factor(crit_r.as_expr()))
for root in sp.Poly(crit_r, r).real_roots():
    if root > 0:
        d = disc.subs(r, root)
        print('   positive root r =', root, '~', sp.N(root), ' discriminant there ~', sp.N(d), '(need < 0)')

total = 10  # from r = 1, w = +-i (checked above: discriminant < 0 there)
for sigma in (1, -1):
    Ps = sp.Poly((rho ** 2 - 11) * rho ** 10 + 66 * sigma * (rho ** 2 - 1) * rho ** 5 + 1 - 11 * rho ** 2, rho)
    n_pos = Ps.count_roots(0, None) if False else sp.Poly(Ps.as_expr(), rho).count_roots(0, 10 ** 6)
    roots = [sp.N(x, 12) for x in Ps.real_roots() if x > 0]
    sq = sp.gcd(Ps, Ps.diff(rho))
    print(f'sigma={sigma:+d}: #positive roots = {n_pos}, roots ~ {roots}, squarefree: {sq.degree() == 0}')
    total += 5 * n_pos
print('total number of finite critical points (icosahedron) =', total, ' (5N-10 = 50; 0 and infinity are vertices)')

# sanity: numerical check that the claimed roots satisfy conj(z) = R(z)
p = z ** 11 + 11 * z ** 6 - z
R = sp.diff(p, z) / (12 * p - z * sp.diff(p, z))
Rf = sp.lambdify(z, R, 'mpmath')
import mpmath as mp
mp.mp.dps = 30
worst = 0
for sigma in (1, -1):
    Ps = sp.Poly((rho ** 2 - 11) * rho ** 10 + 66 * sigma * (rho ** 2 - 1) * rho ** 5 + 1 - 11 * rho ** 2, rho)
    for x in Ps.real_roots():
        if x > 0:
            for k in range(5):
                zz = mp.mpf(sp.N(x, 40)) * mp.exp(1j * (mp.pi * (0 if sigma > 0 else 1) + 2 * mp.pi * k) / 5)
                worst = max(worst, abs(mp.conj(zz) - Rf(zz)))
for k in range(10):
    zz = mp.exp(1j * (mp.pi / 2 + mp.pi * k) / 5)
    worst = max(worst, abs(mp.conj(zz) - Rf(zz)))
print('max |conj(z)-R(z)| over the 50 points =', mp.nstr(worst, 5))

# tetrahedron (vertices 0, sqrt2*omega^k; infinity = face centre) and octahedron (0, +-1, +-i, infinity)
t = sp.symbols('t', positive=True)
r3 = 2 * sp.sqrt(2)
g1 = sp.Poly(4 * t ** 3 + 3 * r3 * t ** 2 - r3, t)
g2 = sp.Poly(4 * t ** 3 - 3 * r3 * t ** 2 + r3, t)
print('tetrahedron: positive roots', len([x for x in sp.real_roots(g1) if x > 0]) if False else
      (sp.Poly(g1, t, domain='EX'), ))
u = sp.symbols('u', positive=True)
print('octahedron: u^3-5u^2-5u+1 =', sp.factor(u ** 3 - 5 * u ** 2 - 5 * u + 1, extension=sp.sqrt(2)),
      '; u^3-5u^2+5u-1 =', sp.factor(u ** 3 - 5 * u ** 2 + 5 * u - 1, extension=sp.sqrt(3)))
