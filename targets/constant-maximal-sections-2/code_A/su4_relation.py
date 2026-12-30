# Curated by Paata Ivanisvili
# SU(4): (1) coefficients of the local relation pi(d)[pi |u| W](q) = 0 for W = W00+W20 S^2+W02 Y^2+W40 S^4+W22 S^2Y^2+W04 Y^4+..., S = s/|u|, Y = y/|u|,
#        u = rho(1,0,0,-1)+s(1,-1,-1,1)+y(0,1,-1,0); (2) test of the relation with the exact functions f^(u)(N)-<grad f^(u)(x),N>, x, N rational points of one chamber;
#        (3) closed forms of f = f^(q) and of the Taylor coefficients of G^(u) used in constructor_A14.md.
import sympy as sp, itertools, random
r, s, y = sp.symbols('rho s y'); perms = list(itertools.permutations(range(4))); sg = lambda p: (-1)**sum(1 for i in range(4) for j in range(i) if p[j] > p[i])
pi = 4*r*y*((r+2*s)**2-y**2)*((r-2*s)**2-y**2)
def Dpi(H):
    h = sp.diff(H, r, y)
    for e in (1, -1): d = lambda f, e=e: sp.diff(f, r)+e*sp.diff(f, s); h = d(d(h))-sp.diff(h, y, 2)
    return h/16
def relation():
    # polynomial arithmetic: expand |u| (S^i Y^j) in powers of s, y up to order 5 around rho = 1 using homogeneity (|u| S^i Y^j is homogeneous of degree 1)
    out = {}
    for (i, j) in ((0, 0), (2, 0), (0, 2), (4, 0), (2, 2), (0, 4)):
        z = sp.symbols('z'); g = s**i*y**j*(2*r**2+z*(4*s**2+2*y**2))**sp.Rational(1-i-j, 2); T = sum(sp.diff(g, z, k).subs(z, 0)/sp.factorial(k) for k in range(4))
        out[(i, j)] = sp.nsimplify(sp.simplify(Dpi(sp.expand(pi*T)).subs({s: 0, y: 0}).subs(r, 1)/sp.sqrt(2)))
    return out
def taylor(x, p, fact):
    # Taylor polynomial in (s,y), rho = 1, of 12/fact sum_w sgn(w) eps_w <x,wu>^p/(pi(x) pi(u)), eps_w = sign <x,wq>
    u = [1+s, -s+y, -s-y, -1+s]; N = 0
    for w in perms:
        i, j = w.index(0), w.index(3); N += sg(w)*(1 if x[i] > x[j] else -1)*sum(x[a]*u[w[a]] for a in range(4))**p
    P = sp.Poly(sp.expand(N), s, y); N1 = sum(c*s**a*y**(b-1) for (a, b), c in P.terms()); den = 4*((1+2*s)**2-y**2)*((1-2*s)**2-y**2); t = sp.symbols('t')
    q = sp.series(1/den.subs({s: t*s, y: t*y}, simultaneous=True), t, 0, 6).removeO().subs(t, 1); px = sp.prod([x[i]-x[j] for i in range(4) for j in range(i+1, 4)])
    return sp.Poly(sp.expand(N1*sp.expand(q)*sp.Rational(12, fact)/px), s, y)
if __name__ == '__main__':
    R = relation(); print("relation coefficients / sqrt2:", R); assert [R[k] for k in ((0, 0), (2, 0), (0, 2), (4, 0), (2, 2), (0, 4))] == [sp.Rational(1425, 2), -51, -57, 3, -3, 15]
    random.seed(1)
    for _ in range(3):
        def pt(): v = sorted([sp.Rational(random.randint(-30, 30)) for _ in range(4)], reverse=True); m = sum(v)/4; return [a-m for a in v]
        x = pt()
        while len(set(x)) < 4: x = pt()
        N = pt()
        while len(set(N)) < 4: N = pt()
        e = sp.symbols('e'); f = lambda z: taylor(z, 7, 5040)
        # gradient in x along N by exact differentiation: f(x+e N) is rational in e; use a symmetric difference of the polynomial numerators via series
        xe = [a+e*b for a, b in zip(x, N)]; u = [1+s, -s+y, -s-y, -1+s]; Num = 0
        for w in perms: i, j = w.index(0), w.index(3); L0 = sum(x[a]*u[w[a]] for a in range(4)); L1 = sum(N[a]*u[w[a]] for a in range(4)); Num += sg(w)*(1 if x[i] > x[j] else -1)*7*L0**6*L1
        px = sp.prod([x[i]-x[j] for i in range(4) for j in range(i+1, 4)]); dpx = sum(px/(x[i]-x[j])*(N[i]-N[j]) for i in range(4) for j in range(i+1, 4)); fx = f(x)
        P = sp.Poly(sp.expand(Num), s, y); N1 = sum(c*s**a*y**(b-1) for (a, b), c in P.terms()); den = 4*((1+2*s)**2-y**2)*((1-2*s)**2-y**2); t = sp.symbols('t')
        q = sp.expand(sp.series(1/den.subs({s: t*s, y: t*y}, simultaneous=True), t, 0, 6).removeO().subs(t, 1)); g = sp.Poly(sp.expand(N1*q*sp.Rational(12, 5040)/px), s, y)-fx*(dpx/px)
        W = sp.expand((f(N)-g).as_expr())            # = f^(u)(N)-<grad f^(u)(x),N>, as a function of u = (1,s,y) (1-homogeneous in u)
        # apply pi(d) pi to its homogeneous extension
        H = sum(c*s**a*y**b*r**(1-a-b) for (a, b), c in sp.Poly(W, s, y).terms() if a+b <= 5); val = sp.simplify(Dpi(sp.expand(pi*H)).subs({s: 0, y: 0}).subs(r, 1)); print("x =", x, " N =", N, " value at q:", sp.Poly(W, s, y).coeff_monomial(1), "  relation:", val); assert val == 0
    # (3) closed forms (2.3), (2.4) of constructor_A14.md at random rational points: 60 sqrt2 f = 60 F00, G1/sqrt2 = g10, G_B/sqrt2 = 45 g10-12 g30+12 g12 (after the change s = S|u|, y = Y|u|)
    for _ in range(6):
        ga, gb, gc = [sp.Rational(random.randint(1, 40), random.randint(1, 9)) for _ in range(3)]; x = [ga+gb+gc, gb+gc, gc, sp.Integer(0)]; m = sum(x)/4; x = [v-m for v in x]; s0 = ga+gb+gc
        F00 = taylor(x, 7, 5040).coeff_monomial(1); T = taylor(x, 6, 720); g10, g30, g12 = [T.coeff_monomial(z) for z in (s, s**3, s*y**2)]; assert T.coeff_monomial(1) == 0
        lhs = [60*F00, g10, 45*g10-12*g30+12*g12]; dd = (ga+gb)*(gb+gc)
        rhs = [(15*ga**2+25*ga*gb+20*ga*gc+20*gb**2+25*gb*gc+15*gc**2-2*gb**4/dd)/s0, -(ga-gc)*(ga*gb+ga*gc+gb*gc)/(dd*s0), -3*(ga-gc)*(15*ga*gb-ga*gc+32*gb**2+15*gb*gc)/(dd*s0)]
        print("closed forms at gaps", (ga, gb, gc), [l == r for l, r in zip(lhs, rhs)]); assert lhs == rhs
