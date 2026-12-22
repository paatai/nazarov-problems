"""Exact computation for theta_0 = pi/4 (x_0 = sqrt 2, N = 4).  Real 8-periodic Verblunsky coefficients with
alpha_2 = alpha_6 = 0, alpha_0 = u = -alpha_4, alpha_1 = alpha_7 = v = -alpha_3 = -alpha_5.
The Szego image J (Geronimus relations) is 4-periodic with p1 = p3 = sqrt((1-u^2)(1-v^2)), p2 = 1-v, p4 = 1+v,
q1 = q4 = (1-v)u, q2 = q3 = -(1+v)u.  We factor the periodic and antiperiodic characteristic polynomials."""
import sympy as sp

E, u, v, c = sp.symbols('E u v c')
r2 = sp.sqrt(2)
a = {0: u, 1: v, 2: 0, 3: -v, 4: -u, 5: -v, 6: 0, 7: v}
al = lambda k: a[k % 8]
P2 = [sp.expand((1 - al(2 * n - 3)) * (1 - al(2 * n - 2) ** 2) * (1 + al(2 * n - 1))) for n in range(4)]   # p_n^2, n = 0..3 (bond n-1,n)
Q = [sp.expand((1 - al(2 * n - 1)) * al(2 * n) - (1 + al(2 * n - 1)) * al(2 * n - 2)) for n in range(4)]
print('p^2:', [sp.factor(x) for x in P2])
print('q  :', [sp.factor(x) for x in Q])
prodp = sp.sqrt(sp.factor(P2[0] * P2[1] * P2[2] * P2[3]))
prodp = (1 - u ** 2) * (1 - v ** 2) ** 2           # p_0 p_2 = (1-u^2)(1-v^2) [both equal], p_1 p_3 = (1-v)(1+v)
assert sp.expand(prodp ** 2 - P2[0] * P2[1] * P2[2] * P2[3]) == 0


def charpoly(sign):
    """det(E - J) for the 4x4 Floquet matrix with corner entry sign * p_0 (bond (3,0))"""
    p = [sp.Symbol('p%d' % i) for i in range(4)]
    M = sp.zeros(4)
    for n in range(4):
        M[n, n] = E - Q[n]
    for n in range(1, 4):
        M[n - 1, n] = M[n, n - 1] = -p[n]
    M[3, 0] = M[0, 3] = -sign * p[0]
    d = sp.expand(M.det())
    # replace even powers of p_i by P2, and p0 p1 p2 p3 by prodp
    d = d.subs(p[0] * p[1] * p[2] * p[3], sp.Symbol('PP'))
    d = sp.expand(d)
    for i in range(4):
        d = d.subs(p[i] ** 2, P2[i])
    d = sp.expand(d.subs(sp.Symbol('PP'), prodp))
    assert not d.free_symbols & set(p), d.free_symbols
    return d


Dp, Dm = charpoly(1), charpoly(-1)
print('periodic   :', sp.factor(Dp))
print('antiperiodic:', sp.factor(Dm))
fm = sp.factor_list(Dm, E, extension=r2)
print('antiperiodic over Q(sqrt2):', fm)
fp = sp.factor_list(Dp, E, extension=r2)
print('periodic over Q(sqrt2):', fp)
