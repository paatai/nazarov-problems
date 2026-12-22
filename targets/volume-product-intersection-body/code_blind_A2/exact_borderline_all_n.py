"""Curated by Paata Ivanisvili
The computation of exact_borderline.py with the dimension n as a symbol (arithmetic in the field Q(n)).  It proves, for every n >= 3:
max over t6 of the coefficient of eps^4 in D(IK) - (3/(n+1))^2 D(K) is positive (all coefficients of the numerator in n = m+3 are positive)."""
from math import comb, factorial
from sympy import QQ, field, Poly, symbols, factor, sympify
import exact_borderline as eb
K, N = field("n", QQ)
cv = lambda v: K(QQ(v.numerator, v.denominator)) if hasattr(v, "numerator") and not hasattr(v, "field") else v
ORD = 4
one = [{0: K(1)}]+[{} for _ in range(ORD)]
def series(coef, y):
    r, p = eb.sscal(cv(coef[0]), one), one
    for k in range(1, ORD+1): p = eb.smul(p, y); r = eb.sadd(r, eb.sscal(cv(coef[k]), p))
    return r
X1, X2 = {1: K(1)}, {0: K(1), 2: K(-1)}
def prod(k, s):
    r = K(1)
    for i in range(k): r = r*K(2*i+1)/(s+2*i)
    return r
def mean(s): return [sum((v*prod(k//2, N) for k, v in q.items()), K(0)) for q in s]
def G(l):
    c = {l: K(1)}
    for j in range(l-2, -1, -2): c[j] = -c[j+2]*((j+2)*(j+1))/(l*(l+N-2)-j*(j+N-2))
    s = sum(c.values(), K(0)); return {j: v/s for j, v in c.items()}
def slog(c): return [q.get(0, K(0)) for q in series(eb.log_c, [{}]+[{0: v} if v else {} for v in c[1:]])]
def binom(k):
    r = K(1)
    for i in range(k): r = r*(N-2-i)/(i+1)
    return r
def DD(a):
    ax = [eb.der(q) for q in a]; axx = [eb.der(q) for q in ax]; xax = [eb.pmul(X1, q) for q in ax]
    first = slog(mean(series(eb.exp_c, eb.sscal(N, a))))
    fac = eb.sadd(one, xax, [eb.pscal(K(-1), eb.pmul(X2, q)) for q in axx], [eb.pmul(X2, q) for q in eb.smul(ax, ax)])
    second = slog(mean(eb.smul(eb.smul(series(eb.exp_c, eb.sscal(-N, a)), series([binom(k) for k in range(ORD+1)], xax)), fac)))
    return [-first[i]-second[i] for i in range(ORD+1)]
def radon(q):
    r = {}
    for k, v in q.items():
        c = v*prod(k//2, N-1)
        for j in range(k//2+1): r[2*j] = r.get(2*j, K(0))+c*(comb(k//2, j)*(-1)**j)
    return {k: v for k, v in r.items() if v}
G4, G6 = G(4), G(6); mu2 = K(9)/(N+1)**2
def diff(t6):
    a = [{}, G4, eb.pscal(K(t6), G6), {}, {}]; dk = DD(a)
    F = [radon(q) for q in series(eb.exp_c, eb.sscal(N-1, a))]; di = DD(series(eb.log_c, [{}]+F[1:]))
    d = [di[i]-mu2*dk[i] for i in range(ORD+1)]; assert not any(d[:4]); return d[4], dk[2]
if __name__ == "__main__":
    q0, w = diff(0); p, m = diff(1)[0], diff(-1)[0]; B6, A6 = (p-m)/2, q0-(p+m)/2
    best = (q0+B6**2/(4*A6))/(mu2*w); n, mm = symbols("n m")
    show = lambda f: factor(f.as_expr())
    print("orders 2 and 3 of D(IK)-mu^2 D(K) vanish identically in n")
    print("order 2 of D(K):", show(w)); print("Q0:", show(q0)); print("B6:", show(B6)); print("A6:", show(A6))
    print("maximum over t6, divided by mu^2*(order 2 of D(K)):", show(best))
    num, den = best.as_expr().as_numer_denom(); P, Q = Poly(num.subs(n, mm+3), mm), Poly(den.subs(n, mm+3), mm)
    print("numerator in m = n-3, coefficients:", P.all_coeffs()); print("all positive:", all(c > 0 for c in P.all_coeffs()), "| denominator:", all(c > 0 for c in Q.all_coeffs()))
    print("check with exact_borderline.py:", all(best.as_expr().subs(n, k) == sympify(str((lambda d: (d['Q0']+d['B6']**2/(4*d['A6']))/(d['mu2']*d['w']))(eb.data(k)))) for k in (3, 4, 5, 9)))
