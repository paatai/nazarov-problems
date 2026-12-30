# Curated by Paata Ivanisvili
# Symbolic checks for Section 7 of the paper on N058: fields, brackets, area, coordinates, (7.5), Lemma 7.2.
import sympy as sp

P, Q, R, s = sp.symbols('P Q R s', positive=True)
V = (P, Q, R)


def fld(c):
    return lambda G: sum(ci * sp.diff(G, v) for ci, v in zip(c, V))


X = (2 * P, 0, P - Q + R); Y = (2 * P, P + Q - R, 0); Z = (P + Q - R, 2 * Q, 0)
ED = (2 * P, 2 * Q, 2 * R)
sub = lambda a, b, c=1: tuple(sp.expand(x - c * y) for x, y in zip(a, b))
half = sp.Rational(1, 2)
Hx, Hy, Hz = (sub(F, ED, half) for F in (X, Y, Z))
print('H_x', Hx, 'H_y', Hy, 'H_z', Hz)
print('divergences', [sp.simplify(sum(sp.diff(c, v) for c, v in zip(H, V))) for H in (Hx, Hy, Hz)])
ar = 2 * P * Q + 2 * Q * R + 2 * R * P - P ** 2 - Q ** 2 - R ** 2
print('H(16 area^2)', [sp.expand(fld(H)(ar)) for H in (Hx, Hy, Hz)])


def br(A, B):
    return tuple(sp.expand(fld(A)(b) - fld(B)(a)) for a, b in zip(A, B))


add = lambda *t: tuple(sp.expand(sum(c * x for c, x in zip([q[0] for q in t], col))) for col in zip(*[q[1] for q in t]))
print('[Hx,Hy]=Hy-Hx', br(Hx, Hy) == add((1, Hy), (-1, Hx)), '[Hx,Hz]=-Hx-Hz', br(Hx, Hz) == add((-1, Hx), (-1, Hz)),
      '[Hy,Hz]=Hy-Hz', br(Hy, Hz) == add((1, Hy), (-1, Hz)))
# coordinates
rho, t, g = sp.symbols('rho t gamma', real=True)
Pc = sp.exp(2 * rho + t); Qc = sp.exp(2 * rho - t); Rc = Pc + Qc - 2 * sp.exp(2 * rho) * g
J = sp.Matrix([Pc, Qc, Rc]).jacobian([rho, t, g])
print('Jacobian/8e^{6rho}:', sp.simplify(J.det() / (8 * sp.exp(6 * rho))))
S = {P: Pc, Q: Qc, R: Rc}
want = {'Hx': (0, 1, 0), 'Hy': (sp.exp(t) * g / 2, 1 - sp.exp(t) * g, sp.exp(t) * (1 - g ** 2)),
        'Hz': (sp.exp(-t) * g / 2, -(1 - sp.exp(-t) * g), sp.exp(-t) * (1 - g ** 2)), 'E': (1, 0, 0)}
for nm, H in (('Hx', Hx), ('Hy', Hy), ('Hz', Hz), ('E', ED)):
    c = sp.Matrix([sp.sympify(h).subs(S) for h in H]) - J * sp.Matrix(want[nm])
    print(nm, 'in coordinates (rho,t,gamma):', [sp.simplify(e) for e in c])


# normal ordering in the algebra u v = v u + u - v : words -> sum c v^a u^b
def nf(poly):
    out = {}
    todo = dict(poly)
    while todo:
        w, c = todo.popitem()
        i = w.find('uv')
        if i < 0:
            out[w] = sp.expand(out.get(w, 0) + c); continue
        for m, r in ((1, 'vu'), (1, 'u'), (-1, 'v')):
            nw = w[:i] + r + w[i + 2:]
            todo[nw] = todo.get(nw, 0) + c * m
    return {w: c for w, c in out.items() if sp.expand(c) != 0}


def mul(a, b):
    r = {}
    for x, c in a.items():
        for y, d in b.items():
            r[x + y] = r.get(x + y, 0) + c * d
    return r


def lin(*t):
    r = {}
    for c, a in t:
        for w, d in a.items():
            r[w] = r.get(w, 0) + c * d
    return r


lam = sp.symbols('lambda')
one, u, v = {'': 1}, {'u': 1}, {'v': 1}
sq = lambda a: mul(a, a)
lhs = lin((1, mul(lin((1, sq(u)), (lam, one)), lin((1, sq(lin((1, v), (-2, one)))), (lam, one)))),
          (-1, mul(lin((1, sq(v)), (lam, one)), lin((1, sq(lin((1, u), (-2, one)))), (lam, one)))))
print('Lemma 7.2: lhs - (4 lambda+1)(u-v) =', nf(lin((1, lhs), (-(4 * lam + 1), u), (4 * lam + 1, v))))
# (7.5) on a test function
G = sp.Function('G')(P, Q, R)
half_E = lambda F: fld(ED)(F) / 2 + s * F
lhs = half_E(half_E(G)) - fld(Hx)(fld(Hx)(G))
r1 = lambda F: fld(X)(F) + s * F
EX = sub(ED, X)
rhs = r1(fld(EX)(G) + s * G)
print('(7.5) first equality:', sp.simplify(sp.expand(lhs - rhs)))
