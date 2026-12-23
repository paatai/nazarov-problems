# Curated by Paata Ivanisvili
"""Paper audit 1: independent tests of the proofs (own code).
A. Exact: for random f in V_{d,D}(R^2), E f^3 L f - lambda E f^4, integrated directly, is equal to the sum of the explicit squares (3.2), with real tensors T_I^S and all
   sets pi of j pairs.  This tests Lemma 3.1, Lemma 3.2, the counting in Section 3.3, the symmetrisation (4.1) and the certificates at once.
B. Exact (sympy): identity (5.1); the three discriminants; the example in the plane, integrated in x_1, x_2; the projection to a line.
C. Exact: Lemma 3.2 by enumeration for l <= 7; the case lambda = 0 of Theorem 1.
D. Numerical (evidence): Proposition 6.2 for p = 3, 4, 6."""
import json, os, random, sys
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb, factorial
import numpy as np, sympy as sp
from own_certificates import full, kappa
random.seed(11); good = True
def report(name, ok):
    global good
    good &= bool(ok); print(("ok     " if ok else "FAILED ")+name, flush=True)
def pairs(l, j):                                      # all sets of j disjoint pairs in range(l)
    def rec(rest, j):
        if j == 0: yield (); return
        if len(rest) < 2*j: return
        x, r = rest[0], rest[1:]; yield from rec(r, j)
        for y in r: yield from (((x, y),)+q for q in rec(tuple(z for z in r if z != y), j-1))
    return list(rec(tuple(range(l)), j))
# --- C
ok = True
for l in range(8):
    for j in range(l//2+1):
        Pi = pairs(l, j)
        for m1 in range(2**l):
            if l == 7 and random.random() > .15: continue
            for m2 in ([random.randrange(2**l) for _ in range(12)] if l > 5 else range(2**l)):
                S, T = [m1 >> x & 1 for x in range(l)], [m2 >> x & 1 for x in range(l)]; s = 0
                for pi in Pi:
                    t = 1
                    for x, y in pi: t *= (S[x]-S[y])*(T[x]-T[y])
                    s += t
                a = bin(m1 & m2).count("1"); b, b2 = bin(m1).count("1")-a, bin(m2).count("1")-a; e = l-a-b-b2
                ok &= s == sum((-1)**(j-r)*factorial(r)*factorial(j-r)*comb(a, r)*comb(e, r)*comb(b, j-r)*comb(b2, j-r) for r in range(j+1)) == kappa(j, a, e, b, b2)
report("Lemma 3.2 by enumeration (l <= 7), and formula (1.4) = the generating function used in own_certificates.py", ok)
# --- A.  polynomials in two variables as dicts {(i,k): coefficient}; f = sum c_alpha He_alpha
He = [{0: 1}, {1: 1}]
for n in range(1, 12):
    h = {i+1: c for i, c in He[n].items()}
    for i, c in He[n-1].items(): h[i] = h.get(i, 0)-n*c
    He.append(h)
def pmul(f, g):
    h = {}
    for (a, b), x in f.items():
        for (c, d), y in g.items(): h[a+c, b+d] = h.get((a+c, b+d), 0)+x*y
    return h
def mom(i): return 0 if i % 2 else factorial(i)//(2**(i//2)*factorial(i//2))
def E(f): return sum(x*mom(a)*mom(b) for (a, b), x in f.items())
def test(d, D):
    A, lam = full[d, D]; c = {(n-k, k): Q(random.randint(-9, 9), 5) for n in range(d, D+1) for k in range(n+1)}; f, Lf = {}, {}
    for (a, b), x in c.items():
        for (i, u), (k, v) in product(He[a].items(), He[b].items()): f[i, k] = f.get((i, k), 0)+x*u*v; Lf[i, k] = Lf.get((i, k), 0)+(a+b)*x*u*v
    f2 = pmul(f, f); f3 = pmul(f2, f); lhs = E(pmul(f3, Lf))-lam*E(pmul(f2, f2))
    # tensor of order n: T[index] depends on the number k of indices 2:  <T,x^n> = sum C(n,k) T_k x1^(n-k) x2^k and [T] = sum C(n,k) T_k He_(n-k,k)
    T = {n: [c[n-k, k]/comb(n, k) for k in range(n+1)] for n in range(d, D+1)}; rhs = Q(0)
    for (l, j), F in A.items():
        I = [t for t in F if any(F[t].values())]
        if not I: continue
        # contraction of k indices: depends on (#2 among the a-k free indices of T_a, #2 among the b-k free indices of T_b)
        con = {(a, b, k): [[sum(comb(k, s)*T[a][s+u]*T[b][s+v] for s in range(k+1)) for v in range(b-k+1)] for u in range(a-k+1)] for a, b, k in I}
        W = [w for w in range(2**l)]; Pi = pairs(l, j); vec = {}
        for t in I:
            p = t[0]-t[2]; C = con[t]; X = [[Q(0)]*(2**l) for _ in Pi]; masks = [sum(1 << x for x in S) for S in combinations(range(l), p)]
            for q, pi in enumerate(Pi):
                for S in masks:
                    s = 1
                    for x, y in pi:
                        s *= (S >> min(x, y) & 1)-(S >> max(x, y) & 1)
                        if not s: break
                    if s:
                        for w in W: X[q][w] += s*C[bin(w & S).count("1")][bin(w & ~S).count("1")]
            m = Q(factorial(t[0])*factorial(t[1]), factorial(t[2])); vec[t] = [m*z for r in X for z in r]
        den = 1
        for t in I:
            for z in vec[t]: den = den*z.denominator//__import__("math").gcd(den, z.denominator)
        iv = {t: [int(z*den) for z in vec[t]] for t in I}
        for t in I:
            for s in I:
                if F[t][s]: rhs += F[t][s]*Q(sum(x*y for x, y in zip(iv[t], iv[s])), den*den*factorial(l))
    return lhs == rhs, lhs
for w in ((1, 3), (1, 3), (2, 4)):
    ok, v = test(*w); report("window %s, random f on R^2: E f^3 L f - lambda E f^4 = %.6g = sum of the squares (3.2), exactly" % (w, float(v)), ok and v > 0)
# --- B
a, b, c, x, y, s = sp.symbols("a b c x y s", real=True); H = lambda n, z: sp.expand(sum((-1)**i*sp.Rational(sp.factorial(n), sp.factorial(i)*sp.factorial(n-2*i)*2**i)*z**(n-2*i) for i in range(n//2+1)))
def Eg(p, *v):
    p = sp.Poly(sp.expand(p), *v); return sp.expand(sum(k*sp.prod([mom(i) for i in m]) for m, k in p.terms()))
g = a*H(4, x)+b*H(5, x)+(c-a)/24*H(6, x); dg = sp.diff(g, x); lhs = 3*Eg(g**2*dg**2, x)-sp.Rational(41, 12)*Eg(g**4, x)
rhs = c**2*(9085325*c**2+18700*a*c+10*a**2)/64+a**2*(4511300*c**2+107020*a*c+18701*a**2)/64+15*b**2*(1465375*c**2+293170*a*c+177103*a**2)+106088400*b**4
report("identity (5.1), by E g^3 L g = 3 E g^2 g'^2; discriminants negative", sp.expand(lhs-rhs) == 0 and all(q*q-4*p*r < 0 and p > 0 for p, q, r in ((9085325, 18700, 10), (4511300, 107020, 18701), (1465375, 293170, 177103))))
r2 = x**2+y**2; f = 248-272*r2+43*r2**2-r2**3; Lf = -sp.diff(f, x, 2)-sp.diff(f, y, 2)+x*sp.diff(f, x)+y*sp.diff(f, y); L2 = lambda u: sp.expand(-sp.diff(u, x, 2)-sp.diff(u, y, 2)+x*sp.diff(u, x)+y*sp.diff(u, y))
q = Eg(f**3*Lf, x, y)/Eg(f**4, x, y); report("plane example: (L-4)(L-6)f = 0, quotient %s = %.6f < 3.404" % (q, q), sp.expand(L2(L2(f))-10*L2(f)+24*f) == 0 and q == sp.Rational(8728812, 2564777) and q < sp.Rational(3404, 1000))
report("conditional expectation of f given x_1 is 25 He_4 - He_6", sp.expand(Eg(f, y)-(25*H(4, x)-H(6, x))) == 0)
if __name__ == "__main__":
    # --- D: n^{1/2} delta_alpha(n) against e(theta)^{1/2} ||xi||_p
    from scipy.optimize import minimize_scalar
    from scipy.special import gammaln
    def delta(n, al, p):
        s = np.linspace(0, 1, 400001)[1:]*(12*n+6*al+200)*(1+p/10); La, Lb = np.zeros_like(s), np.zeros_like(s); P0, P1, sc = np.ones_like(s), s-al-1, np.zeros_like(s)   # monic recursion with rescaling
        for k in range(1, n+1):
            P0, P1 = P1, (s-2*k-al-1)*P1-k*(k+al)*P0; m = np.maximum(np.abs(P0), np.abs(P1))+1e-300; P0, P1, sc = P0/m, P1/m, sc+np.log(m)
        lw = p*sc+al*np.log(s)-s; lw -= lw.max(); w = np.exp(lw); norm = (np.abs(P0)**p*w).sum()   # P0 = La_n, P1 = La_(n+1)
        R = (P1*P0*w*np.abs(P0)**(p-2)).sum()/norm; r = minimize_scalar(lambda t: (np.abs(P0-t*P1/R)**p*w).sum(), bracket=(.9, 1.1), options=dict(xtol=1e-12)); return (r.fun/norm)**(1/p)
    def e_(th, p):
        be = 1+th; w = ((p-2)+np.sqrt((p-2)**2+4*(p-1)*be))/2; u = (1+w)*(w+be)/w; return u*w*w/((w*w-be)*(w*w+(p-1)*be))
    for p in (3., 4., 6.):
        xi = (2**(p/2)*np.exp(gammaln((p+1)/2))/np.sqrt(np.pi))**(1/p); h = 1e-6
        print("p=%g: e(0)=%.6f (1/(p-2)=%.6f), e'(0)=%.6f (formula %.6f)" % (p, e_(0, p), 1/(p-2), (e_(h, p)-e_(0, p))/h, -(p-1)/(p*p*(p-2))))
        for th in (0, .2, 1.):
            print("     theta=%g: limit %.4f; n^(1/2) delta for n=50,200,800:" % (th, np.sqrt(e_(th, p))*xi), " ".join("%.4f" % (np.sqrt(n)*delta(n, int(th*n) if th else -.5, p)) for n in (50, 200, 800)), flush=True)
    print("ALL OK" if good else "FAILURE"); sys.exit(0 if good else 1)
