# Curated by Paata Ivanisvili
"""Independent exact check of Lemma 3.5 and of the two bounds in Remark 3.6 (paper audit 1): Bernstein coefficients on subintervals, rational numbers only,
no table and no Sturm sequences.  Also the identity (3.3), checked at 20 rational points for polynomials of degree at most 10."""
from fractions import Fraction as F
from math import comb


def mul(p, q):
    r = [F(0)]*(len(p)+len(q)-1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            r[i+j] += a*b
    return r


def add(*ps):
    n = max(map(len, ps))
    return [sum((p[i] for p in ps if i < len(p)), F(0)) for i in range(n)]


sc = lambda c, p: [c*a for a in p]
q = [F(1)]*5
one, t = [F(1)], [F(0), F(1)]
A = add(one, sc(F(-1, 18), q))
G = add(one, t, sc(F(-1, 6), q))
S = mul(add(one, t), add(one, t))
psi = add([F(20), F(-2)], sc(F(-147, 10), mul(A, A)), sc(F(-45, 32), S), sc(F(-35, 32), mul(G, G)))
w = add([F(4), F(2)], sc(F(45, 32), S), sc(F(35, 32), mul(G, G)))


def positive(p, a, b, depth=0):
    """p > 0 on [a,b]: all Bernstein coefficients positive, or bisection"""
    n = len(p)-1
    s = [sum(p[k]*comb(k, i)*a**(k-i)*(b-a)**i for k in range(i, n+1)) for i in range(n+1)]      # p(a+(b-a)x)
    c = [sum(F(comb(i, k), comb(n, k))*s[k] for k in range(i+1)) for i in range(n+1)]
    if min(c) > 0:
        return True
    if depth > 30 or c[0] <= 0 or c[-1] <= 0:
        return False
    m = (a+b)/2
    return positive(p, a, m, depth+1) and positive(p, m, b, depth+1)


print("Curated by Paata Ivanisvili\nOutput of psi_bernstein.py (exact arithmetic)")
I = (F(1, 2), F(37, 20))
assert positive(add(psi, [F(-1, 3)]), *I)
print("psi > 1/3 on [1/2, 37/20]: proved")
a, b = F(5477, 10000), F(18258, 10000)
assert F(3, 10) > F(5477, 10000)**2 and b*b > F(10, 3)
assert positive(add(psi, [F(-2)]), a, b)
print("psi > 2 on [0.5477, 1.8258], which contains [1/Q, Q]: proved")
assert positive(add([F(21)], sc(F(-1), w)), *I)
print("w < 21 on [1/2, 37/20]: proved")
ev = lambda p, x: sum(c*x**k for k, c in enumerate(p))
for k in range(20):
    r = F(k+3, 7)
    x, qr = r-1, 1+r+r**2+r**3+r**4
    X = 8*x**2 - F(49, 10)*x**2*(1-qr/18)**2
    Y = 3*x**2 + x**3
    Z = F(45, 32)*(r*r-1)**2 + F(35, 32)*x**2*(1+r-qr/6)**2
    assert 3*X-2*Y-Z == x**2*ev(psi, r) and 2*Y+Z == x**2*ev(w, r)
print("3X-2Y-Z = x^2 psi and 2Y+Z = x^2 w: hold at 20 points, so they are identities (degree <= 10)")
