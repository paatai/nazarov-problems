# Curated by Paata Ivanisvili
"""Scalar inequalities behind Proposition 2.2 of arXiv:2612.41857v1 (Gaussian transport).

(a) derivative bound  V <= 3.2 D          (position E tau = I)
(b) curvature bound   J(xi) >= 5 A(xi)    (position E H(tau) = 0)
(c) entropy bound     A(xi) <= .18933 d   (position E H(tau) = 0, another weight)
Exact rationals (sympy / fractions) for polynomials, Arb balls for the rest.
Run: OMP_NUM_THREADS=1 nice -n 10 python3 prop22.py
"""
from fractions import Fraction as Fr
from flint import arb, ctx, fmpq, fmpq_poly
import sympy as sp

ctx.prec = 160
def q(x): x = Fr(x); return fmpq(x.numerator, x.denominator)
def A(x): return arb(q(x)) if not isinstance(x, arb) else x
def ball(lo, hi):
    lo, hi = A(lo), A(hi)
    return lo.union(hi)
def pos(x): return bool(x > 0)
def neg(x): return bool(x < 0)

# ---------------------------------------------------------------- (a)
def part_a():
    t = sp.symbols('t')
    l = (sp.Rational(4,15)*t**3 + t**2/2)/(sp.Rational(3,10)*t**2 + sp.Rational(6,5)*t + 1)
    d = sp.simplify(sp.diff(t - sp.log(1+t) - l, t) - t**5/((1+t)*(3*t**2+12*t+10)**2))
    assert d == 0
    # t>=0, l replaced by its lower bound (the left side increases with l)
    G = t**3/(3*(1+t)); H = l
    e = sp.Rational(16,5)*l + 6*(H**2 - (H - sp.Rational(7,25)*t)**2/(1+sp.Rational(3,4)*t) - G/2) - t**2
    num, den = sp.fraction(sp.together(sp.cancel(e/t**2)))
    num = sp.Poly(num, t); den = sp.Poly(den, t)
    if den.LC() < 0: num, den = -num, -den
    assert all(c > 0 for c in den.all_coeffs())
    # positivity of num on [0,inf): Bernstein on [0,1], shift on [1,inf)
    c = [Fr(int(x.p), int(x.q)) for x in num.all_coeffs()[::-1]]
    n = len(c) - 1
    from math import comb
    bern = [sum(Fr(comb(n-i, j-i))*c[i] for i in range(j+1)) for j in range(n+1)]
    assert all(b > 0 for b in bern)
    sh = sp.Poly(num.as_expr().subs(t, t+1), t).all_coeffs()
    assert all(x > 0 for x in sh)
    # t in (-1,0]: H = G = 0 and l(1+t) >= t^2/(2(1+2t/3))
    e2 = sp.Rational(8,5)/(1+2*t/3) - 6*sp.Rational(49,625)/(1+3*t/4) - 1
    r = sp.Poly(sp.expand(sp.simplify(e2*(1+2*t/3)*(1+3*t/4))*7500), t)
    assert r.all_coeffs() == [-3750, -3977, 972]
    assert r.eval(-1) > 0 and r.eval(0) > 0          # concave, so positive on [-1,0]
    ratio = [sp.Rational(x)/num.all_coeffs()[-1]*97200 for x in num.all_coeffs()[::-1]]
    print("(a) proved; coefficients (increasing order), scaled:", ratio)

# ---------------------------------------------------------------- (b)
def part_b():
    N = (Fr('2.68')**2*Fr('.45') + Fr('2.68')*Fr('5.03')*Fr('.45')**2 + Fr('5.03')**2*Fr('.45')**3/3
         + Fr('3.2335')**2*Fr('.55') + Fr('3.2335')*Fr('3.8')*(1-Fr('.45')**2) + Fr('3.8')**2*(1-Fr('.45')**3)/3)
    assert N == Fr(3198570379, 120000000)
    assert Fr('2.68')+Fr('5.03')*Fr('.45') == Fr('3.2335')+Fr('3.8')*Fr('.45')
    sN = A(N).sqrt(); c = Fr('.45')
    def pieces(x, low):                    # x ball inside one piece
        if low: a, b = Fr('2.68'), Fr('5.03')
        else:   a, b = Fr('3.2335'), Fr('3.8')
        w = A(a) + A(b)*x
        if low:
            V = A(a*a)*x + A(a*b)*x**2 + A(b*b/3)*x**3
            H = (A(Fr('3.2335'))*A(c).log() + A(Fr('3.8'))*A(c-1) + A(a)*(x/A(c)).log() + A(b)*(x-A(c)))/sN
        else:
            V = A(N) - (A(a*a)*(1-x) + A(a*b)*(1-x**2) + A(b*b/3)*(1-x**3))
            H = (A(a)*x.log() + A(b)*(x-1))/sN
        return w/sN, V/(A(N)*x), H
    def B0(x): return (x**2-1)/6 + 2*(x-1)/3 - x.log()
    def D(x, low):
        w, G, H = pieces(x, low); return 2*H**2 - G + 1 + G.log() - 5*B0(x)
    def xDp(x, low):
        w, G, H = pieces(x, low)
        return 4*H*w - (w**2-G) + (w**2-G)/G - 5*(x**2/3+2*x/3-1)
    # below 1e-5: x D' <= 4 (2.68) sqrt(N) H(1e-5)/N + w0(1e-5)^2/2.68^2 + 5 < 0
    e = Fr(1, 100000)
    w, G, H = pieces(A(e), True)
    s = 4*A(Fr('2.68'))*sN*H/A(N) + (A(Fr('2.68'))+A(Fr('5.03')*e))**2/A(Fr('2.68'))**2 + 5
    assert neg(s) and pos(D(A(e), True))
    cnt = 0
    def sub(lo, hi, low, depth=0):
        nonlocal cnt
        m = (lo+hi)/2; X = ball(lo, hi)
        slope = xDp(X, low); val = D(A(m), low) - abs(slope).upper()*A(hi-lo)/(2*A(lo))
        if pos(val): cnt += 1; return
        assert depth < 40, (float(lo), float(hi))
        # split geometrically
        sub(lo, m, low, depth+1); sub(m, hi, low, depth+1)
    # logarithmic start grid
    g = [e]
    while g[-1] < c: g.append(min(c, g[-1]*Fr(3,2)))
    for lo, hi in zip(g, g[1:]): sub(lo, hi, True)
    k = 20
    for i in range(k): sub(c+(Fr('.9')-c)*Fr(i,k), c+(Fr('.9')-c)*Fr(i+1,k), False)
    # x >= .9: sign of the derivative of xD'/w0 through positive polynomial coefficients
    x = sp.symbols('x'); R = lambda f: sp.Rational(f.numerator, f.denominator)
    a, b = R(Fr('3.2335')), R(Fr('3.8')); NN = R(N)
    w0 = a+b*x; V = sp.expand(NN - (a*a*(1-x)+a*b*(1-x**2)+b*b*(1-x**3)/3))
    Vp = sp.expand(w0**2); assert sp.expand(sp.diff(V, x) - Vp) == 0
    W = sp.expand(3*NN*x*V*w0)
    F = sp.expand(3*(x*Vp-V)*(NN*x-V) - 5*(x**2+2*x-3)*NN*x*V)
    P = sp.expand(4*w0*W**2/NN + x*(sp.diff(F,x)*W - F*sp.diff(W,x)))
    y = sp.symbols('y')
    co = sp.Poly(sp.expand(P.subs(x, y+sp.Rational(9,10))), y).all_coeffs()
    assert all(cc > 0 for cc in co)
    assert F.subs(x, 1) == 0                       # xD'/w0 vanishes at 1 (H(1)=0)
    print("(b) proved: J >= 5 A; subintervals used on [1e-5,.9]:", cnt, "; polynomial degree", len(co)-1)

# ---------------------------------------------------------------- (c)
def part_c():
    xs = [Fr(s) for s in "0 .08 .25 .5 .8 1 1.5 2 3 4".split()]
    ws = [Fr(s) for s in ".254248 .365123 .476913 .600668 .729678 .811045 1.009007 1.199330 1.745 2.205".split()]
    C, d0, eta = Fr('.1389'), Fr('.5848'), Fr('.012247')
    n = len(xs)-1
    ab = []
    for i in range(n):
        b = (ws[i+1]-ws[i])/(xs[i+1]-xs[i]); a = ws[i]-b*xs[i]; ab.append((a, b))
    assert all(a > 0 and b > 0 for a, b in ab)      # w increasing, w/x decreasing => H concave
    pcs = [(xs[i], xs[i+1]) for i in range(n)]; pcs[-1] = (xs[n-1], None)
    # k_i: G = a^2 + a b x + b^2 x^2/3 + k/x  on piece i, k_0 = 0
    prim = lambda a, b, x: a*a*x + a*b*x*x + b*b*x**3/3
    ks = [Fr(0)]
    for i in range(1, n): ks.append(ks[-1] + prim(*ab[i-1], xs[i]) - prim(*ab[i], xs[i]))
    # g_i: H = g + a log x + b x, H(1) = 0; x=1 is the knot number 5
    j1 = xs.index(Fr(1)); gs = [None]*n
    gs[j1] = A(-ab[j1][1]); gs[j1-1] = A(-ab[j1-1][1])
    for i in range(j1+1, n):
        x = A(xs[i]); gs[i] = gs[i-1] + A(ab[i-1][0]-ab[i][0])*x.log() + A(ab[i-1][1]-ab[i][1])*x
    for i in range(j1-2, -1, -1):
        x = A(xs[i+1]); gs[i] = gs[i+1] + A(ab[i+1][0]-ab[i][0])*x.log() + A(ab[i+1][1]-ab[i][1])*x
    def fn(i, X):
        a, b = ab[i]; w = A(a)+A(b)*X
        G = A(a*a)+A(a*b)*X+A(b*b/3)*X**2+A(ks[i])/X
        H = gs[i]+A(a)*X.log()+A(b)*X
        J = A(C)*(X**2-1)+A(d0)*(X-1)-X.log()-H**2+G/2-A(eta)*H
        xJp = 2*A(C)*X**2+A(d0)*X-1-(2*H+A(eta))*w+(w**2-G)/2
        return J, xJp
    top = A(Fr('.1815')); mx = [arb(-10)]; cnt = 0
    # below 1e-6 xJ' > 0 : -(2H+eta) w - 1 is large
    e = Fr(1, 10**6)
    a, b = ab[0]; H = gs[0]+A(a)*A(e).log()+A(b*e)
    # on (0,e]: H <= H(e) < 0, w >= a, w^2-G >= 0 (w increasing) so xJ' >= -1 -(2H(e)+eta) a
    assert neg(2*H+A(eta)) and pos(-1-(2*H+A(eta))*A(a))
    def sub(i, lo, hi, depth=0):
        nonlocal cnt
        X = ball(lo, hi); m = (lo+hi)/2
        J, _ = fn(i, A(m)); _, s = fn(i, X)
        up = J + abs(s).upper()*A(hi-lo)/(2*A(lo))
        if bool(up < top):
            cnt += 1; mx[0] = max(mx[0], J.upper()); return
        assert depth < 45, (i, float(lo), float(hi), J)
        sub(i, lo, m, depth+1); sub(i, m, hi, depth+1)
    for i in range(n):
        lo = xs[i] if i > 0 else e
        hi = xs[i+1] if i < n-1 else Fr(100)
        g = [lo]
        while g[-1] < hi: g.append(min(hi, g[-1]*Fr(5,4)))
        for u, v in zip(g, g[1:]): sub(i, u, v)
    a, b = ab[-1]; g = gs[-1]
    assert pos(2*g+A(eta)+2*A(a)*A(100).log())
    s = 2*A(C)-A(5*b*b/3)+A(d0+a*b/2)/100+A(abs(ks[-1]))/(2*A(100)**3)
    assert neg(s)
    # check the displayed bound of J'/x for x>=100 in detail:
    # J' = 2Cx + d0 - 1/x - (2H+eta) w/x + (w^2-G)/(2x), H = g+a log x+b x,
    # w^2-G = a b x + 2 b^2 x^2/3 - k/x ;  -(2H+eta)w/x <= -2 b x (a+b x)/x <= -2 b^2 x
    # so J'/x <= 2C + d0/x - 2 b^2 + a b/(2x) + b^2/3 + |k|/(2 x^3)
    # ---- the log-variance inequality
    m0s = [A(1), ((A(d0)**2+8*A(C)).sqrt()-A(d0))/(4*A(C))]
    m1 = 1/(6*A(C)).sqrt()
    def diff(m):      # max over v>=0
        v = 3*(1/(6*A(C)) - m**2)
        if bool(v > 0): vv = v
        elif bool(v <= 0): vv = A(0)
        else: vv = A(0).union(v.upper() if v.upper() > 0 else A(0))
        return (m**2+vv/3).log()/2 - A(C)*(m**2+vv-1) - A(d0)*(m-1)
    vals = [diff(m) for m in m0s]
    assert all(bool(v < A(Fr('.00783'))) for v in vals)
    assert bool(m0s[1] > m1)          # subsequent maximum lies beyond (6C)^(-1/2)
    print("(c) proved: A(xi) <= (.1815+.00783) d; subintervals", cnt, "; max of J at sampled midpoints", mx[0].str(8, radius=False),
          "; log-variance maxima", [v.str(8, radius=False) for v in vals])

if __name__ == "__main__":
    part_a(); part_b(); part_c()
    v = (2*arb.pi()*arb(1).exp()).log()/2
    assert bool(v - A(Fr('.18933')) > A(Fr('1.2296')))
    assert bool((2*v) - 2*A(Fr('1.2296')) < A(Fr('.37868')))
    print("entropy per coordinate of isotropic projections >", (v-A(Fr('.18933'))).str(10, radius=False), ">= 1.2296; log(2 pi e)-2(1.2296) <", ".37868")
