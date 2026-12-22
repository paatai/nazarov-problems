# Curated by Paata Ivanisvili
# Exact check of the key identities of Section 5 on random functions of (P,Q,R).
import sympy as sp, random
from check_fields import a, b, c, E, P, Q, R, A2
random.seed(3)
s = sp.Rational(7, 3)
Es = lambda f: sp.expand(E(f) / 2 + s * f)
def poly(n=4, d=4):
    return sum(random.randint(-5, 5) * P**random.randint(0, d) * Q**random.randint(0, d) * R**random.randint(0, d) for _ in range(n))
def op(H, f): return sp.expand(H(f))
def q(H, f): return sp.expand(op(H, op(H, f)) - Es(Es(f)))            # H^2 + mu, mu = -Es^2
def sq2(H, sg, f):                                                    # ((sg*H - 2)^2 + mu) f
    g = sp.expand(sg * op(H, f) - 2 * f); g = sp.expand(sg * op(H, g) - 2 * g); return sp.expand(g - Es(Es(f)))
F = poly()
one4 = lambda f: sp.expand(f - 4 * Es(Es(f)))                          # 4 mu + 1
# If [u,v] = u - v then (4mu+1)(u-v) = q_u ((v-2)^2+mu) - q_v ((u-2)^2+mu)   (adjoint form).
# As vector fields: [b,a] = -(b-a) -> u=-a? use pairs (u,v) with [u,v]=u-v: (-a,-b), (a,-c), (b,c).
for name, (H1, s1), (H2, s2) in (('(-a,-b)', (a, -1), (b, -1)), ('(a,-c)', (a, 1), (c, -1)), ('(b,c)', (b, 1), (c, 1))):
    comm = sp.expand(s1 * s2 * (op(H1, op(H2, F)) - op(H2, op(H1, F))) - (s1 * op(H1, F) - s2 * op(H2, F)))
    lhs = one4(sp.expand(s1 * op(H1, F) - s2 * op(H2, F)))
    rhs = sp.expand(q(H1, sq2(H2, s2, F)) - q(H2, sq2(H1, s1, F)))
    print(name, '[u,v]-(u-v) =', comm, '; adjoint identity residual =', sp.expand(lhs - rhs))
# (X+s)(X'+s) = Es^2 - H_x^2
X = lambda f: sp.expand(op(a, f) + E(f) / 2); X1 = lambda f: sp.expand(E(f) / 2 - op(a, f))
print('(X+s)(X1+s) - (Es^2-H_x^2) =', sp.expand((X(X1(F) + s * F) + s * (X1(F) + s * F)) - (Es(Es(F)) - op(a, op(a, F)))))
