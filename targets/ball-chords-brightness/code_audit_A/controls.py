# Curated by Paata Ivanisvili
# Hostile audit A: is verify_ineq.py meaningful?  (1) negative controls: with G enlarged the same program must fail; (2) floating-point minimum of f_p and of the
# expression in (5.2)-(5.3) computed directly from (a, t~) without the variable w; (3) D_p from other formulas; (4) the chain of inequalities in the case 1 < Q <= 9/4.
import math, numpy as np
from flint import arb, fmpq
import verify_ineq as V
if __name__ == '__main__': print('Curated by Paata Ivanisvili\n')
eta = lambda Q: 1-Q**-.5 if Q <= 9 else .5+Q/54
def m(Q):
    b = 4**-eta(Q)
    if Q > 9: q = Q**-.5; g = 1-3*q; l = 2*g*(1-q); b = max(b, (1+l*math.log(2)+l*l/(2-l))**(-1/g))
    return b
N = 4000; T = 1+(np.arange(N)+.5)/N
D = {1: lambda e: np.mean((1-T**(-2*e))**2+e/2*(1-T**(-4*e))), 2: lambda e: e/2*np.mean(np.log(2-T**(-4*e)))}
I = lambda k: (1-2**(1-k))/(k-1)
for e in (1/3, .7, 1.5): print('eta=%.3f: D_1 midpoint %.9f, closed form %.9f, Arb %s;  D_2 midpoint %.9f, Arb %s' % (e, D[1](e), 1-2*I(2*e)+I(4*e)+e/2*(1-I(4*e)), V.D1(arb(e)).str(9), D[2](e), V.D2(arb(e)).str(9)))
def direct(p, Q, na=700, nt=1500):       # minimum over a and t~ >= 1 of Q A^{2/p} + b^{2+2/p} t~^2/(4 W^2), only where A < 1 (as in the proof)
    q = Q**-.5; a = np.linspace(m(Q)**p, 1-1e-9, na)[:, None]; b = 2-a; kap = a/b; tt = 1+np.expm1(np.linspace(0, 9, nt))[None]; x = (tt-1)/kap**2
    A = 2-b*tt**(-p/2); W = 1+(1+p)/2*kap*x-q*a/2*(1+1.5*x); val = np.where(A < 1, Q*A**(2/p)+b**(2+2/p)*tt**2/(4*W**2), 9e9); return val.min()
def fmin(p, Q, na=900, nw=1500):
    q = Q**-.5; a = np.linspace(m(Q)**p, 1, na)[:, None]; b = 2-a; w = 1+np.expm1(np.linspace(0, 4.5, nw))[None]
    J = (2-3*q)*(1-a)-q*a*a/4 if p == 1 else 3*(1-q)-(2.5-3*q)*a-q*a*a/4; z = 1-q*a/2+(w-1)*np.maximum(J, 0)/b
    return (Q*a*a*((1+w)/2)**2+b**4/(4*z*z)).min() if p == 1 else (Q*a*w+b**3/(4*z*z)).min()
for p, cap, lo in ((1, 4, 1.02), (2, 2.62, 1.02)):
    worst = (9, 0)
    for Q in np.r_[np.linspace(lo, 9, 60), np.linspace(9.2, 80, 60)]:
        G = min(2+2*D[p](eta(Q)), cap); f = fmin(p, Q); r = (f-2)/(G-2); worst = min(worst, (r, Q)); d = direct(p, Q); assert d >= f-2e-3, (p, Q, d, f)
    print('p=%d: smallest (min f_p - 2)/(G - 2) on 120 values of Q in [%.2f,80]: %.4f at Q=%.2f;  direct expression >= min f_p in all cases' % (p, lo, *worst))
def control(p, factor):                 # G -> 2+(G-2)*factor
    d1, d2 = V.D1, V.D2; V.D1 = lambda e: d1(e)*arb(factor); V.D2 = lambda e: d2(e)*arb(factor); fail = None; Q = 2.25 if p == 1 else 1.25
    while Q < 80:
        Q1 = Q+2.0**-7; G = (2+2*(V.D1 if p == 1 else V.D2)(V.eta(arb(Q1)))).upper(); c = 2+(4-2)*factor if p == 1 else 2+.62*factor; G = G if G < arb(c) else arb(c)
        if not V.slab(p, arb(Q), arb(Q1), G, [0]): fail = Q; break
        Q += .5
    V.D1, V.D2 = d1, d2; return fail
for p, fs in ((1, (1.0, 1.3)), (2, (1.0, 1.8))):
    for f in fs: r = control(p, f); print('control p=%d, (G-2) times %.2f: %s' % (p, f, 'no failure' if r is None else 'fails at Q = %.2f' % r))
# (4) case 1 < Q <= 9/4 in ball arithmetic on eta in [1/50,1/3]; for smaller eta the hand computation (polynomials) is used
ok1 = ok2 = True; n = 4000
for i in range(n):
    e = arb(fmpq(1, 50)+fmpq(47*i, 150*n)).union(arb(fmpq(1, 50)+fmpq(47*(i+1), 150*n))); y = arb(fmpq(49, 25))*e*e
    A = (1-4*e*e/(25*(1-e)**2))**2/(1-y+y*y/2)-1; P = e*e*(arb(fmpq(16335, 10000))-arb(fmpq(14319, 10000))*e+arb(fmpq(10512, 10000))*e*e)
    ok1 = ok1 and bool(A > V.D1(e.upper()))
print('case 1 < Q <= 9/4: lower bound of f_1/2 - 1 exceeds D_1 on eta in [1/50,1/3]: %s' % ok1)
g = lambda e: ((1-4*e*e/(25*(1-e)**2))**2/(1-1.96*e*e+(1.96*e*e)**2/2)-1)/e**2
E = np.linspace(1e-3, 1/3, 2000); print('  smallest slack of the polynomial lower bound (divided by eta^2): %.2e;  of the polynomial upper bound of D_1: %.2e' % (min(g(E)-(1.6335-1.4319*E+1.0512*E**2)), min(1.526-1.562*e+1.074*e*e-D[1](e)/e**2 for e in np.linspace(.01, 1/3, 200))))
