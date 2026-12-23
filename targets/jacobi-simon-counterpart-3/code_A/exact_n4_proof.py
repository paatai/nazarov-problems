"""Exact verification for Theorem 1 (theta_0 = pi/4).  Everything is a finite computation with rational polynomials.
(1) The 8-periodic real Verblunsky coefficients (u, v, 0, -v, -u, -v, 0, v): Geronimus coefficients of the Szego image,
    periodic and antiperiodic characteristic polynomials (factorizations).
(2) Gap at -sqrt2 for the single harmonic u = 2c, v = sqrt2 c: the inequality G >= 2 sqrt2 c^3 (1 - c^2) (0 < c <= 1/4),
    via s1 s2 <= 2(1 - 3c^2) and (s1 + s2)^2 <= 8(1 - x), x = 2c^2(1 - c^2), and (1 - x)^(-1/2) >= 1 + x/2.
(3) Gap at -sqrt2 for the corrected harmonic u = 2c - c^3, v = sqrt2 (c + c^3/2): Taylor series starts with c^5.
(4) Gap at sqrt2 for the single harmonic: 4 sqrt2 c + O(c^3)."""
import sympy as sp

E, u, v, c = sp.symbols('E u v c', real=True)
a = {0: u, 1: v, 2: 0, 3: -v, 4: -u, 5: -v, 6: 0, 7: v}
al = lambda k: a[k % 8]
P2 = [sp.factor((1 - al(2 * n - 3)) * (1 - al(2 * n - 2) ** 2) * (1 + al(2 * n - 1))) for n in range(4)]
Q = [sp.factor((1 - al(2 * n - 1)) * al(2 * n) - (1 + al(2 * n - 1)) * al(2 * n - 2)) for n in range(4)]
print('(1) a_n^2 (bond n-1,n), n = 0..3:', P2)
print('    b_{n+1} (site n), n = 0..3   :', Q)
pr = (1 - u ** 2) * (1 - v ** 2) ** 2
assert sp.expand(pr ** 2 - P2[0] * P2[1] * P2[2] * P2[3]) == 0
# p_0 = 1 + v, p_2 = 1 - v, p_1 = p_3 = sqrt((1-u^2)(1-v^2)); product = pr
assert sp.expand((1 + v) ** 2 - P2[0]) == 0 and sp.expand((1 - v) ** 2 - P2[2]) == 0
assert sp.expand(P2[1] - P2[3]) == 0 and sp.expand(P2[1] - (1 - u ** 2) * (1 - v ** 2)) == 0


def det(eps):
    M = sp.zeros(4)
    for n in range(4):
        M[n, n] = E - Q[n]
    for n in range(1, 4):
        M[n - 1, n] = M[n, n - 1] = -sp.Symbol('p%d' % n)
    M[3, 0] = M[0, 3] = -eps * sp.Symbol('p0')
    d = sp.expand(M.det())
    d = d.subs(sp.Symbol('p0') * sp.Symbol('p1') * sp.Symbol('p2') * sp.Symbol('p3'), pr)
    for n in range(4):
        d = d.subs(sp.Symbol('p%d' % n) ** 2, P2[n])
    return sp.factor(sp.expand(d))


Dp, Dm = det(1), det(-1)
print('    periodic     det(E - J) =', Dp)
print('    antiperiodic det(E - J) =', Dm)
Q1 = E ** 2 + 2 * (u * v - v) * E - 2 * (1 + u) + 2 * v ** 2 * (1 - u)
Q2 = E ** 2 + 2 * (u * v + v) * E - 2 * (1 - u) + 2 * v ** 2 * (1 + u)
assert sp.expand(Dm - Q1 * Q2) == 0 or sp.expand(Dm + Q1 * Q2) == 0
s1, s2 = sp.sqrt((1 + u) * (2 - v ** 2 * (1 - u))), sp.sqrt((1 - u) * (2 - v ** 2 * (1 + u)))
for root in (v * (1 - u) - s1, v * (1 - u) + s1):
    assert sp.simplify(Q1.subs(E, root)) == 0
for root in (-v * (1 + u) - s2, -v * (1 + u) + s2):
    assert sp.simplify(Q2.subs(E, root)) == 0
print('    antiperiodic eigenvalues: v(1-u) -+ s1, -v(1+u) -+ s2,  s1^2 = (1+u)(2-v^2(1-u)), s2^2 = (1-u)(2-v^2(1+u))')
print('    s1^2 - s2^2 =', sp.factor(sp.expand((1 + u) * (2 - v ** 2 * (1 - u)) - (1 - u) * (2 - v ** 2 * (1 + u)))))

# (2) single harmonic
sub = {u: 2 * c, v: sp.sqrt(2) * c}
S1, S2 = sp.expand(((1 + u) * (2 - v ** 2 * (1 - u))).subs(sub)), sp.expand(((1 - u) * (2 - v ** 2 * (1 + u))).subs(sub))
print('(2) s1^2 =', S1, ';  s2^2 =', S2)
print('    s1^2 + s2^2 =', sp.expand(S1 + S2), ';  s1^2 s2^2 =', sp.expand(S1 * S2))
print('    (1-3c^2)^2 - (s1 s2/2)^2 =', sp.factor(sp.expand((1 - 3 * c ** 2) ** 2 - S1 * S2 / 4)))
print('    8(1 - 2c^2(1-c^2)) - (s1^2 + s2^2 + 4(1 - 3c^2)) =', sp.expand(8 * (1 - 2 * c ** 2 * (1 - c ** 2)) - (S1 + S2 + 4 * (1 - 3 * c ** 2))))
Gf = sp.lambdify(c, 8 * c / (sp.sqrt(S1) + sp.sqrt(S2)) - 2 * sp.sqrt(2) * c - 2 * sp.sqrt(2) * c ** 3 * (1 - c ** 2), 'mpmath')
import mpmath as mp
mp.mp.dps = 40
print('    min over c = j/4000, 1 <= j <= 1000, of (G - 2 sqrt2 c^3(1-c^2))/c^5 (sanity check, should be > 0):', mp.nstr(min(Gf(mp.mpf(j) / 4000) / (mp.mpf(j) / 4000) ** 5 for j in range(1, 1001)), 6))
G = 8 * c / (sp.sqrt(S1) + sp.sqrt(S2)) - 2 * sp.sqrt(2) * c
print('    Taylor series of the gap at -sqrt2:', sp.series(G, c, 0, 8))
# (3) corrected harmonic
sub3 = {u: 2 * c - c ** 3, v: sp.sqrt(2) * (c + c ** 3 / 2)}
T1, T2 = ((1 + u) * (2 - v ** 2 * (1 - u))).subs(sub3), ((1 - u) * (2 - v ** 2 * (1 + u))).subs(sub3)
G3 = 2 * v.subs(sub3) - 4 * u.subs(sub3) / (sp.sqrt(T1) + sp.sqrt(T2))
print('(3) Taylor series of the corrected gap at -sqrt2:', sp.series(G3, c, 0, 8))
# (4) critical gap
G4 = 2 * sp.sqrt(2) * c + 8 * c / (sp.sqrt(S1) + sp.sqrt(S2))
print('(4) Taylor series of the gap at sqrt2:', sp.series(G4, c, 0, 4))
