# Curated by Paata Ivanisvili
# Checks for constructor_A5.md: (1) the splitting (2.2) of the quadratic form, (2) the divergence formulas (2.4), (2.5)
# for the null forms, (3) the identity of [A4, Lemma 3] with Psi = h = 0, (4) Lemma 9 (positivity) on a grid.
# U(x,t) is a random polynomial; everything is exact rational arithmetic (sympy), n = 2, 3. About one minute.
import sympy as sp, random, math
random.seed(5)
R = sp.Rational
def rnd(): return R(random.randint(-5, 5), random.randint(1, 4))
for n in (2, 3):
    X = sp.symbols('x1:%d' % (n + 1)); t = sp.symbols('t'); s = t - R(1, 7)
    mons = [m for d in range(1, 5) for m in sp.itermonomials(list(X) + [t], d) if m != 1]
    U = sum(rnd() * m for m in random.sample(mons, 14))
    P = -sp.diff(U, t); V = [-sp.diff(U, x) for x in X]
    Q = sp.diff(U, t, 2) + sum(sp.diff(U, x, 2) for x in X)
    Pt = sp.diff(P, t); g = [sp.diff(P, x) for x in X]
    D = sp.Matrix(n, n, lambda i, j: sp.diff(V[i], X[j])); tr = D.trace(); D2 = D * D
    pt = {x: rnd() for x in X}; pt[t] = R(3, 5)
    ev = lambda e: sp.nsimplify(sp.expand(e).subs(pt))
    # a test function Phi(P,V) = polynomial in P and |V|^2
    p = sp.symbols('p'); v = sp.symbols('v1:%d' % (n + 1)); r2 = sum(a * a for a in v)
    Phi = p**3 + 2 * p * r2 - p**2 * r2 + r2**2 + 3 * p**4
    sub = dict(zip((p,) + tuple(v), [P] + V))
    F = lambda e: e.subs(sub, simultaneous=True)
    a = F(sp.diff(Phi, p, 2)); M = sp.Matrix(n, n, lambda i, j: F(sp.diff(Phi, v[i], v[j]))); w = [F(sp.diff(Phi, p, v[i])) for i in range(n)]
    PhiP = F(sp.diff(Phi, p)); PhiV = [F(sp.diff(Phi, v[i])) for i in range(n)]
    rn = range(n)
    Q0 = a * (sum(q * q for q in g) - Pt * tr) + sum(M[i, j] * (g[i] * g[j] - Pt * D[i, j]) for i in rn for j in rn) \
        + sum(w[i] * (sum(D[i, k] * g[k] for k in rn) - tr * g[i]) for i in rn)
    N = lambda i, j: tr * D[i, j] - D2[i, j]
    L = lambda i: sum(D[i, k] * g[k] for k in rn) - tr * g[i]
    Qp = a * (sum(q * q for q in g) + sum(D[i, j]**2 for i in rn for j in rn)) + sum(M[i, j] * (g[i] * g[j] + D2[i, j]) for i in rn for j in rn)
    NN = sum((a * (1 if i == j else 0) + M[i, j]) * N(i, j) for i in rn for j in rn) + sum(w[i] * L(i) for i in rn)
    e1 = Q0 - Qp - Q * (a * tr + sum(M[i, j] * D[i, j] for i in rn for j in rn)) - NN
    print('n', n, 'splitting', ev(e1))
    dN = [ev(sp.diff(N(i, j), t) - sum(sp.diff(g[k] * D[i, j] - D[i, k] * g[j], X[k]) for k in rn)
             - sp.diff(tr * g[j] - sum(g[k] * D[k, j] for k in rn), X[i])) for i in rn for j in rn]
    dL = [ev(sp.diff(L(i), t) - sum(sp.diff(-g[k] * g[i] + D[i, k] * Pt, X[k]) for k in rn)
             - sp.diff(sum(q * q for q in g) - tr * Pt, X[i])) for i in rn]
    print('n', n, 'null forms', dN, dL)
    X0 = sum(PhiV[i] * g[i] for i in rn) - PhiP * tr; Xv = [Pt * PhiV[i] - PhiP * g[i] for i in rn]
    lhs = PhiP * Q + s * Q0
    rhs = -sp.diff(F(Phi), t) + sp.diff(s * X0, t) - sum(sp.diff(s * Xv[i], X[i]) for i in rn)
    print('n', n, 'identity', ev(lhs - rhs))
for m in (2, 3, 4, 7, 30):
    q = 1.0 / m; lo = 9; loP = 9
    for k in range(1, 2001):
        th = math.pi / 2 * k / 2000; c = math.cos(th)
        B = 2 - (2 - q) * c * c + math.sin((1 - q) * th) / math.sin(th) - (1 - q) * math.cos((2 - q) * th)
        lo = min(lo, B - q); loP = min(loP, c + math.cos((1 - q) * th) - math.sin(q * math.pi / 2))
    print('m', m, 'min of B/q - q', round(lo, 6), 'min of Phi_P/q - sin(q pi/2)', round(loP, 6))
