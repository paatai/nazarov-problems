"""Symbolic checks of auxiliary facts used in blind_reconstruction_A.md (evidence only).

1. Heat equation d/dt g_t = d^2/(da db) g_t for the standard bivariate normal density with correlation t.
2. Kostlan Hessian on the unit sphere at p = e_0: Var D^2F(e_i,e_j) = n(n-1)(1+delta_ij), Cov(D^2F(e_i,e_j), F(p)) = 0.
3. Spectral moments of k(r) = cos^n(r/sqrt n): m_{2j} = E Z^{2j}, Z = (n - 2 Bin(n,1/2))/sqrt(n); the formulas
   m_4 = 3 - 2/n, m_6 = 15 - 30/n + 16/n^2, m_8 = 105 - 420/n + 588/n^2 - 272/n^3, and
   D_4 = (m_4 - 1)(m_6 - m_4^2) = 12 (1-1/n)^2 (1-2/n).
4. Closed form tr S_2 = 2 - 2 c^{2n-2} - (n-1)^2 c^{2n-4} s^4 from k, k', k''.
"""
import sympy as sp

a, b, t = sp.symbols('a b t', real=True)
g = 1 / (2 * sp.pi * sp.sqrt(1 - t ** 2)) * sp.exp(-(a ** 2 - 2 * t * a * b + b ** 2) / (2 * (1 - t ** 2)))
print("1. heat equation residual:", sp.simplify(sp.diff(g, t) - sp.diff(g, a, b)))

for n in (3, 5, 8):
    m = 3
    u = sp.symbols('u0:%d' % (m + 1)); v = sp.symbols('v0:%d' % (m + 1))
    K = sum(x * y for x, y in zip(u, v)) ** n
    subs = {**{u[i]: (1 if i == 0 else 0) for i in range(m + 1)}, **{v[i]: (1 if i == 0 else 0) for i in range(m + 1)}}
    ok = True
    for (i, j, k, l) in ((1, 1, 1, 1), (1, 2, 1, 2), (1, 1, 2, 2), (1, 2, 2, 3), (2, 3, 2, 3)):
        val = sp.diff(K, u[i], u[j], v[k], v[l]).subs(subs)
        exp = n * (n - 1) * ((1 if (i, j) == (k, l) or (i, j) == (l, k) else 0) + (1 if i == j and k == l and i != k else 0)) \
            if not (i == j == k == l) else 2 * n * (n - 1)
        exp = n * (n - 1) * (int(i == k and j == l) + int(i == l and j == k))
        ok &= (val == exp)
    c0 = sp.diff(K, u[1], u[2]).subs(subs), sp.diff(K, u[1], u[1]).subs(subs)
    print("2. n=%d: E[D2F(e_i,e_j) D2F(e_k,e_l)] = n(n-1)(d_ik d_jl + d_il d_jk): %s; Cov(D2F, F) entries: %s" % (n, ok, c0))

X = sp.symbols('X')
for n in (3, 4, 7, 20):
    Bn = [sp.binomial(n, j) / sp.Integer(2) ** n for j in range(n + 1)]
    mom = lambda q: sum(w * sp.Rational(n - 2 * j) ** q for j, w in enumerate(Bn)) / sp.Integer(n) ** (q // 2)
    m4, m6, m8 = mom(4), mom(6), mom(8)
    f4 = 3 - sp.Rational(2, n); f6 = 15 - sp.Rational(30, n) + sp.Rational(16, n ** 2)
    f8 = 105 - sp.Rational(420, n) + sp.Rational(588, n ** 2) - sp.Rational(272, n ** 3)
    D4 = (m4 - 1) * (m6 - m4 ** 2)
    print("3. n=%d: m4,m6,m8 = %s, %s, %s; formulas match: %s; D4 = %s = 12(1-1/n)^2(1-2/n): %s" % (
        n, m4, m6, m8, (m4 == f4, m6 == f6, m8 == f8), D4, D4 == 12 * (1 - sp.Rational(1, n)) ** 2 * (1 - sp.Rational(2, n))))
    # also check m_{2j} = (-1)^j k^{(2j)}(0) for k(r) = cos^n(r/sqrt n)
    r = sp.symbols('r')
    k = sp.cos(r / sp.sqrt(n)) ** n
    print("   derivative check:", [sp.nsimplify(sp.limit((-1) ** j * sp.diff(k, r, 2 * j), r, 0)) == mom(2 * j) for j in (1, 2, 3)])

n_, th = sp.symbols('n theta', positive=True)
c, s = sp.cos(th), sp.sin(th)
k0 = c ** n_; k1 = -sp.sqrt(n_) * c ** (n_ - 1) * s; k2 = (n_ - 1) * c ** (n_ - 2) * s ** 2 - c ** n_
lhs = 2 - k0 ** 2 - 2 * k1 ** 2 - k2 ** 2
rhs = 2 - 2 * c ** (2 * n_ - 2) - (n_ - 1) ** 2 * c ** (2 * n_ - 4) * s ** 4
print("4. tr S_2 closed form residual:", sp.simplify(sp.expand(sp.powsimp(lhs - rhs, force=True)).rewrite(sp.cos)),
      " numeric spot check:", [sp.N((lhs - rhs).subs({n_: nn, th: tt})) for nn, tt in ((3, 0.3), (17, 1.1), (40, 2.5))])
