# Curated by Paata Ivanisvili
# Symbolic check of the vector fields on triangles used in blind_reconstruction_A2.md, Section 5.
import sympy as sp
P, Q, R = V = sp.symbols('P Q R', positive=True)
class VF:
    def __init__(s, c): s.c = [sp.expand(x) for x in c]
    def __call__(s, f): return sum(c * sp.diff(f, v) for c, v in zip(s.c, V))
    def __add__(s, o): return VF([a + b for a, b in zip(s.c, o.c)])
    def __sub__(s, o): return VF([a - b for a, b in zip(s.c, o.c)])
    def __rmul__(s, k): return VF([k * a for a in s.c])
def br(A, B): return VF([A(b) - B(a) for a, b in zip(A.c, B.c)])
E = VF([2*P, 2*Q, 2*R])
X, X1 = VF([2*P, 0, P - Q + R]), VF([0, 2*Q, Q - P + R])      # at x: move p (resp. q), angle at x fixed
Y, Y1 = VF([2*P, P - R + Q, 0]), VF([0, R - P + Q, 2*R])      # at y: move p (resp. r)
Z, Z1 = VF([Q - R + P, 2*Q, 0]), VF([R - Q + P, 0, 2*R])      # at z: move q (resp. r)
h = sp.Rational(1, 2)
a, b, c = X - h*E, Y - h*E, Z - h*E
print('X+X1=E etc:', (X + X1 - E).c, (Y + Y1 - E).c, (Z + Z1 - E).c)
A2 = 2*P*Q + 2*Q*R + 2*R*P - P**2 - Q**2 - R**2              # 16 Area^2
print('H_v(Area^2):', [sp.expand(f(A2)) for f in (a, b, c)], ' E(Area^2)/Area^2 =', sp.simplify(E(A2)/A2))
print('divergences of H_v:', [sum(sp.diff(k, v) for k, v in zip(f.c, V)) for f in (a, b, c)])
print('[a,b]-(a-b):', (br(a, b) - (a - b)).c, ' [a,b]+(a-b):', (br(a, b) + (a - b)).c)
print('[a,c]:', br(a, c).c, ' a=', a.c, ' c=', c.c)
print('[b,c]:', br(b, c).c, ' b=', b.c)
for name, U, W in (('ab', a, b), ('ac', a, c), ('bc', b, c)):
    for s1 in (1, -1):
        for s2 in (1, -1):
            if all(x == 0 for x in (br(U, W) - (s1*U + s2*W)).c): print('  [%s,%s] = %+d*%s %+d*%s' % (name[0], name[1], s1, name[0], s2, name[1]))
# coordinates at x: lam = log sqrt(pq), t = log(p/q), c
lam, t, C, s = sp.symbols('lam t C s', real=True)
p, q = sp.exp(lam + t/2), sp.exp(lam - t/2)
sub = {P: p**2, Q: q**2, R: p**2 + q**2 - 2*p*q*C}
f = sp.Function('f')
lamV, tV, CV = sp.log(P*Q)/4, sp.log(P/Q)/2, (P + Q - R)/(2*sp.sqrt(P*Q))
def coords(F): return [sp.simplify(F(w).subs(sub)) for w in (lamV, tV, CV)]
print('H_x in (lam,t,C):', coords(a)); print('H_y:', coords(b)); print('H_z:', coords(c))
J = sp.Matrix([[sp.diff(sub[v], w) for w in (lam, t, C)] for v in V]).det()
print('dP dQ dR / (dlam dt dC) =', sp.simplify(J), '; 16Area^2 =', sp.simplify(sp.expand(A2.subs(sub)) / (4*p**2*q**2)), '* 4 p^2 q^2')
