import sympy as sp
b, c, E = sp.symbols('b c E', real=True)


def setup(bv):
    al = {n: sp.expand(bv + 2 * c * sp.cos(sp.pi * sp.Rational(n, 3))) for n in range(6)}
    A = lambda k: al[k % 6]
    P2 = [sp.factor((1 - A(2 * n - 3)) * (1 - A(2 * n - 2) ** 2) * (1 + A(2 * n - 1))) for n in range(3)]
    Q = [sp.expand((1 - A(2 * n - 1)) * A(2 * n) - (1 + A(2 * n - 1)) * A(2 * n - 2)) for n in range(3)]
    return P2, Q


P2, Q = setup(0)
print('b = 0: product of p =', sp.factor(P2[0] * P2[1] * P2[2]))
prod0 = (1 - 4 * c ** 2) * (1 - c ** 2) ** 2
assert sp.expand(prod0 ** 2 - P2[0] * P2[1] * P2[2]) == 0
for eps in (1, -1):
    ch = sp.expand((E - Q[0]) * (E - Q[1]) * (E - Q[2]) - P2[1] * (E - Q[2]) - P2[2] * (E - Q[0]) - P2[0] * (E - Q[1]) - 2 * eps * prod0)
    print('b = 0, eps', eps, ':', sp.factor(ch))
print('constant alpha = b (c = 0): p^2 =', [sp.factor(x.subs(c, 0)) for x in setup(b)[0]], ' q =', [sp.expand(x.subs(c, 0)) for x in setup(b)[1]])
