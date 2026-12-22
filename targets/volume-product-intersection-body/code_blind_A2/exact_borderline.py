"""Curated by Paata Ivanisvili
Exact fourth order expansion for zonal functions, with a symbolic dimension n (report, Section 10).
K_eps: log rho = eps*p, p = G4 + eps*(t6*G6 + t8*G8), as polynomials in x = <u,e>; G_l harmonic of degree l with G_l(1) = 1.
Formulas used (exact for smooth bodies of revolution, for small eps):
  <e^{n a}>  is the mean over the sphere, <x^{2k}> = 1*3*...*(2k-1)/(n(n+2)...(n+2k-2));
  <h^{-n}> = < e^{-n a} (1+x a_x)^{n-2} (1 + x a_x - (1-x^2) a_xx + (1-x^2) a_x^2) >,   a_x = da/dx   (substitution of the normal angle);
  R(x^{2k}) = (1-x^2)^k * 1*3*...*(2k-1)/((n-1)(n+1)...(n+2k-3)).
Output: D(IK) - mu^2 D(K) = eps^4 * q(t6,t8) + O(eps^5) with mu = 3/(n+1);  the orders 2 and 3 vanish identically."""
import sympy as sp
n, x, t6, t8 = sp.symbols('n x t6 t8')
ORD = 4
def moment(k):
    r = sp.Integer(1)
    for i in range(k): r *= sp.Rational(2*i+1)/(n+2*i)
    return r
def rmom(k):
    r = sp.Integer(1)
    for i in range(k): r *= sp.Rational(2*i+1)/(n-1+2*i)
    return r
def G(l):
    """harmonic of degree l in x, normalized at 1: solves (1-x^2)f''-(n-1)x f'+l(l+n-2) f = 0."""
    c = {l: sp.Integer(1)}
    for j in range(l-2, -1, -2): c[j] = sp.cancel(-c[j+2]*(j+2)*(j+1)/(sp.Integer(l*(l-0))+l*(n-2)-j*(j-1)-(n-1)*j))
    s = sp.cancel(sum(c.values())); return {j: sp.cancel(v/s) for j, v in c.items()}
# polynomials in x: dict power -> coefficient (rational function of n, polynomial in t6, t8)
clean = lambda d: {k: w for k, v in d.items() if (w := sp.cancel(sp.together(v))) != 0}
def add(*ds):
    r = {}
    for d in ds:
        for k, v in d.items(): r[k] = r.get(k, 0)+v
    return clean(r)
def mul(a, b):
    r = {}
    for i, u in a.items():
        for j, v in b.items(): r[i+j] = r.get(i+j, 0)+u*v
    return clean(r)
def scal(c, a): return clean({k: c*v for k, v in a.items()})
def der(a): return clean({k-1: k*v for k, v in a.items() if k})
# power series in eps: list of polynomials
zero = lambda: [dict() for _ in range(ORD+1)]
def sadd(*s): return [add(*[q[i] for q in s]) for i in range(ORD+1)]
def smul(a, b):
    r = zero()
    for i in range(ORD+1):
        r[i] = add(*[mul(a[j], b[i-j]) for j in range(i+1) if a[j] and b[i-j]]) if any(a[j] and b[i-j] for j in range(i+1)) else {}
    return r
def sscal(c, a): return [scal(c, q) for q in a]
one = [{0: sp.Integer(1)}]+[dict() for _ in range(ORD)]
def series(coef, y):
    """sum coef[k] y^k, y without constant term."""
    r, p = sscal(coef[0], one), one
    for k in range(1, ORD+1): p = smul(p, y); r = sadd(r, sscal(coef[k], p))
    return r
exp_c = [sp.Rational(1, sp.factorial(k)) for k in range(ORD+1)]
log_c = [0]+[sp.Rational((-1)**(k+1), k) for k in range(1, ORD+1)]
def binom_c(m): return [sp.expand(sp.prod([m-i for i in range(k)]))/sp.factorial(k) for k in range(ORD+1)]
X1, X2 = {1: sp.Integer(1)}, {0: sp.Integer(1), 2: -sp.Integer(1)}
mean = lambda s: [sp.cancel(sp.together(sum(v*moment(k//2) for k, v in q.items()))) for q in s]
def slog(c):
    """log of 1+c1 eps+..., scalar series."""
    y = [0]+c[1:]; r = [0]*(ORD+1); p = [1]+[0]*ORD
    for k in range(1, ORD+1):
        p = [sum(p[j]*y[i-j] for j in range(i+1)) for i in range(ORD+1)]; r = [r[i]+log_c[k]*p[i] for i in range(ORD+1)]
    return [sp.cancel(sp.together(v)) for v in r]
def DD(a):
    ax = [der(q) for q in a]; axx = [der(q) for q in ax]
    first = slog(mean(series(exp_c, sscal(n, a))))
    xax = [mul(X1, q) for q in ax]
    fac = sadd(one, xax, [scal(-1, mul(X2, q)) for q in axx], [mul(X2, q) for q in smul(ax, ax)])
    second = slog(mean(smul(smul(series(exp_c, sscal(-n, a)), series(binom_c(n-2), xax)), fac)))
    return [sp.cancel(sp.together(-first[i]-second[i])) for i in range(ORD+1)]
def radon(q):
    r = {}
    for k, v in q.items():
        c = v*rmom(k//2)
        for j in range(k//2+1): r[2*j] = r.get(2*j, 0)+c*sp.binomial(k//2, j)*(-1)**j
    return clean(r)
if __name__ == "__main__":
    import time; T0 = time.time()
    G4, G6, G8 = G(4), G(6), G(8)
    a = zero(); a[1] = clean(G4); a[2] = add(scal(t6, G6), scal(t8, G8))
    dk = DD(a); print("D(K) done", round(time.time()-T0), "s", flush=True)
    F = [radon(q) for q in series(exp_c, sscal(n-1, a))]; b = series(log_c, [dict()]+F[1:])
    di = DD(b); print("D(IK) done", round(time.time()-T0), "s", flush=True)
    mu = 3/(n+1); diff = [sp.factor(sp.together(di[i]-mu**2*dk[i])) for i in range(ORD+1)]
    print("order 2 of D(K):", sp.factor(dk[2])); print("orders 0..3 of D(IK)-mu^2 D(K):", diff[:4])
    q = sp.Poly(sp.together(diff[4]*1).as_numer_denom()[0], t6, t8); den = sp.together(diff[4]).as_numer_denom()[1]
    co = {m: sp.factor(c/den) for m, c in q.terms()}
    for m, c in co.items(): print("coefficient of t6^%d t8^%d:" % m, c)
    A6, B6, A8, B8, Q0 = -co[(2, 0)], co.get((1, 0), 0), -co[(0, 2)], co.get((0, 1), 0), co[(0, 0)]
    best6 = sp.factor(sp.together(Q0+B6**2/(4*A6))); best = sp.factor(sp.together(best6+B8**2/(4*A8)))
    print("max over t6 (t8=0):", best6); print("max over t6, t8:", best)
    nn = sp.factor(sp.together(best6/(mu**2*dk[2])))
    print("max over t6, divided by mu^2 * (order 2 of D(K)):", nn)
    print("values n=3..12:", [round(float(nn.subs(n, k)), 4) for k in range(3, 13)])
