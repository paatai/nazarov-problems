# Curated by Paata Ivanisvili
# Test 9 (symbolic): (a) Remark 2 in II.8: Jacobian of (a,c)->(V(0),V'(0)) for V=-2(log((x+a)^3+c))'';
# (b) Theorem III.9, Step 2: the cubic form of H_A for A=(2-y)^4 near (0,0,pi) from t(w) directly:
#     the coefficient B_1 vanishes to second order; its leading part; and the slow symbols H_3,H_4,H_5 at (0,..,0).
import sympy as sp
x, a, c = sp.symbols('x a c')
V = -2 * sp.diff(sp.log((x + a) ** 3 + c), x, 2)
V0 = sp.simplify(V.subs(x, 0)); V1 = sp.simplify(sp.diff(V, x).subs(x, 0))
J = sp.factor(sp.simplify(sp.Matrix([[sp.diff(V0, a), sp.diff(V0, c)], [sp.diff(V1, a), sp.diff(V1, c)]]).det()))
print('(a) Jacobian:', J, ' claimed: -144(4a^3+c)/(a^3+c)^4 ; difference', sp.simplify(J + 144 * (4 * a ** 3 + c) / (a ** 3 + c) ** 4))

# (b) window functional t(w) for A=(2-y)^4, k=2: variables q0,p1,q1,p2,q2,p3 ; expand to third order.
def t_series(zeros, order):
    k = len(zeros) // 2; d = 2 * k
    y = sp.symbols('y')
    A = sp.expand(sp.prod([(y - z) for z in zeros]))
    Ac = [A.coeff(y, i) for i in range(d + 1)]
    cat = lambda j: sp.catalan(j)
    mom = lambda n: cat(n // 2) if n % 2 == 0 else 0
    nubar = sum(Ac[i] * mom(i) for i in range(d + 1))
    s = lambda e: 1 if e == 1 else (-2 * cat((-e - 1) // 2) if (e < 0 and (-e) % 2 == 1) else 0)
    dPhi = [sum(Ac[i] * s(m - i) for i in range(d + 1)) for m in range(d + 2)]
    qs = sp.symbols('u0:%d' % (k + 1)); hs = sp.symbols('v1:%d' % (k + 2))     # q_i=u_i ; p_i=1+v_i/2
    eps = sp.symbols('eps')
    N = k + 3
    def trunc(e):
        e = sp.expand(e)
        return sum(e.coeff(eps, i) * eps ** i for i in range(order + 1))
    q = [eps * u for u in qs] + [0] * 2; p = [1 + eps * h / 2 for h in hs] + [1] * 2
    vecs = [[1] + [0] * (N - 1)]
    for _ in range(k + 1):
        v = vecs[-1]; w = []
        for n in range(N):
            e = q[n] * v[n] if n < len(q) else 0
            if n > 0: e += p[n - 1] * v[n - 1]
            if n + 1 < N: e += p[n] * v[n + 1]
            w.append(trunc(e))
        vecs.append(w)
    cm = []
    for i in range(d + 3):
        r = i // 2; l = i - r
        cm.append(trunc(sum(vecs[r][n] * vecs[l][n] for n in range(N))))
    L = [0] * (d + 3)
    for m in range(1, d + 3):
        L[m] = trunc(cm[m] - sum(j * L[j] * cm[m - j] for j in range(1, m)) / sp.Integer(m))
    chi = L[1:]
    chi0 = [ch.subs(eps, 0) if hasattr(ch, 'subs') else ch for ch in chi]
    lg = sum((-1) ** (i + 1) * (eps * hs[0] / 2) ** i / sp.Integer(i) for i in range(1, order + 1))
    t = -2 * nubar * lg - sum(dPhi[j] * (chi0[j] - chi[j]) for j in range(d + 2))
    return trunc(t), qs, hs, eps

t, qs, hs, eps = t_series([2, 2, 2, 2], 5)
# slow insertion: x_j = T^2 U(T j), window at site 0: q_i=x_{2i+1}, 2(p_i-1)=x_{2i}
T = sp.symbols('T')
def insert_slow(form, nder):
    U = sp.symbols('U0:%d' % (nder + 1))
    tay = lambda j: sum(U[i] * (T * j) ** i / sp.factorial(i) for i in range(nder + 1))
    sub = {qs[i]: tay(2 * i + 1) for i in range(len(qs))}
    sub.update({hs[i]: tay(2 * (i + 1)) for i in range(len(hs))})
    return sp.expand(form.subs(sub, simultaneous=True)), U
def total_derivative_reduce(expr, U, deg_der):
    """is the differential polynomial (homogeneous in number of derivatives) a total derivative? Euler operator"""
    X = sp.symbols('X'); f = [sp.Function('f')(X)]
    e = expr.subs({U[i]: sp.diff(f[0], X, i) for i in range(len(U))}, simultaneous=True)
    res = 0
    F = sp.symbols('F0:%d' % len(U))
    for i in range(len(U)):
        d1 = sp.diff(expr, U[i]).subs({U[j]: sp.diff(f[0], X, j) for j in range(len(U))}, simultaneous=True)
        res += (-1) ** i * sp.diff(d1, X, i)
    return sp.simplify(sp.expand(res)) == 0
for s, claimed in ((2, 8), (3, 6), (4, 4), (5, 2)):
    form = t.coeff(eps, s)
    e, U = insert_slow(form, claimed)
    ok = []
    for dd in range(claimed + 1):
        part = e.coeff(T, dd)
        ok.append(total_derivative_reduce(part, U, dd) if part != 0 else True)
    print(f'(b) degree {s}: order-of-derivative parts that are total derivatives (0..{claimed}):', ok, f' -> symbol vanishes at (0,..,0) to order {ok.index(False) if False in ok else ">"+str(claimed)} (claimed >= {claimed})')

# (c) Step 2: insert x_j = v(Tj) + (-1)^j r(Tj) in the cubic form; the part linear in r is int r*(c0 v^2 + c1 T (v^2)' + T^2(...)).
def insert_two(form, nder):
    V = sp.symbols('V0:%d' % (nder + 1)); R = sp.symbols('R0:%d' % (nder + 1)); lam = sp.symbols('lam')
    tv = lambda j: sum(V[i] * (T * j) ** i / sp.factorial(i) for i in range(nder + 1))
    tr = lambda j: sum(R[i] * (T * j) ** i / sp.factorial(i) for i in range(nder + 1))
    sub = {qs[i]: tv(2 * i + 1) - lam * tr(2 * i + 1) for i in range(len(qs))}
    sub.update({hs[i]: tv(2 * (i + 1)) + lam * tr(2 * (i + 1)) for i in range(len(hs))})
    return sp.expand(form.subs(sub, simultaneous=True)).coeff(lam, 1), V, R
form = t.coeff(eps, 3)
e, Vs, Rs = insert_two(form, 2)
X = sp.symbols('X'); fv = sp.Function('v')(X); fr = sp.Function('r')(X)
def to_fun(expr):
    m = {Vs[i]: sp.diff(fv, X, i) for i in range(3)}; m.update({Rs[i]: sp.diff(fr, X, i) for i in range(3)})
    return expr.subs(m, simultaneous=True)
for dd in range(3):
    part = e.coeff(T, dd)
    # variational derivative with respect to r (r occurs linearly): sum (-d)^i dF/dr^(i)
    res = sum((-1) ** i * sp.diff(to_fun(sp.diff(part, Rs[i])), X, i) for i in range(3))
    print(f'(c) coefficient of r at order T^{dd}:', sp.factor(sp.simplify(sp.expand(res))))
e2, V2, R2 = insert_two(t.coeff(eps, 2), 0)
print('(c) quadratic part in r (symbol at pi):', sp.simplify(sp.expand(t.coeff(eps, 2).subs({**{qs[i]: -sp.Symbol('R') for i in range(len(qs))}, **{hs[i]: sp.Symbol('R') for i in range(len(hs))}}, simultaneous=True))), ' = 1/2 A(-2) R^2 * 2 entries per site expected: 256 R^2')
