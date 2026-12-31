# Curated by Paata Ivanisvili
"""The formal equation of the local problem (Section 10, item 3 of constructor_A.md) for l = b-a as a function of (a,s), s = log(Q/g):
       Q (l l_as - l_a l_s)^2 = 4 l_s l_as (l_s + Q l).
Laplace invariants of the linearized equation along solutions with random Goursat data (power series, 60 digits):
h0 = f_p f_q + f_l - D_a f_p,  k0 = f_p f_q + f_l - D_s f_q  for l_as = f(l,p,q), p = l_a, q = l_s;  h_{i+1} = 2h_i - k_i - (log h_i)_as, k_{i+1} = h_i,
and in the other direction.  The equation is Darboux integrable only if both sequences reach 0.  As a test of the program the same is done
for the Liouville equation l_as = exp(l), where h1 = 0.      usage: python3 laplace_invariants.py order seed Q branch(+1/-1)"""
import sys, random
from mpmath import mp, mpf, sqrt, exp, nstr
mp.dps = 60; N = int(sys.argv[1]); random.seed(int(sys.argv[2])); Q = mpf(sys.argv[3]); br = int(sys.argv[4])
R = range(N+1)
def zero(): return [[mpf(0)]*(N+1-i) for i in R]
def add(a, b, s=1): return [[a[i][j]+s*b[i][j] for j in range(N+1-i)] for i in R]
def scal(a, s): return [[x*s for x in r] for r in a]
def mul(a, b): return [[sum((a[k][l]*b[i-k][j-l] for k in range(i+1) for l in range(j+1)), mpf(0)) for j in range(N+1-i)] for i in R]
def solve(a, c0, rule):  # coefficients in the order of the total degree
    c = zero(); c[0][0] = c0
    for n in range(1, N+1):
        for i in range(n+1): c[i][n-i] = rule(a, c, i, n-i)
    return c
def inv(a): return solve(a, 1/a[0][0], lambda a, c, i, j: -sum(a[k][l]*c[i-k][j-l] for k in range(i+1) for l in range(j+1) if k+l > 0)/a[0][0])
def root(a): return solve(a, sqrt(a[0][0]), lambda a, c, i, j: (a[i][j]-sum(c[k][l]*c[i-k][j-l] for k in range(i+1) for l in range(j+1) if 0 < k+l < i+j))/(2*c[0][0]))
def da(a): return [[(i+1)*a[i+1][j] if i+j < N else mpf(0) for j in range(N+1-i)] for i in R]
def ds(a): return [[(j+1)*a[i][j+1] if i+j < N else mpf(0) for j in range(N+1-i)] for i in R]
def dlog(h): return da(mul(ds(h), inv(h)))
def f_local(l, p, q):
    A = scal(mul(l, l), Q); B = add(scal(mul(l, mul(p, q)), 2*Q), scal(mul(q, add(q, scal(l, Q))), 4)); C = scal(mul(mul(p, p), mul(q, q)), Q)
    x = mul(add(B, root(add(mul(B, B), scal(mul(A, C), 4), -1)), br), inv(scal(A, 2))); den = inv(add(B, scal(mul(A, x), 2), -1)); xx = mul(x, x)
    der = lambda Av, Bv, Cv: mul(add(add(mul(Av, xx), mul(Bv, x), -1), Cv), den); O = zero()
    return x, der(scal(l, 2*Q), add(scal(mul(p, q), 2*Q), scal(q, 4*Q)), O), der(O, scal(mul(l, q), 2*Q), scal(mul(p, mul(q, q)), 2*Q)), \
        der(O, add(scal(mul(l, p), 2*Q), add(scal(q, 8), scal(l, 4*Q))), scal(mul(q, mul(p, p)), 2*Q))
def f_liouville(l, p, q):
    e = solve(l, exp(l[0][0]), lambda a, c, i, j: sum((k*a[k][m]*c[i-k][j-m] for k in range(1, i+1) for m in range(j+1)), mpf(0))/i if i else sum(m*a[0][m]*c[0][j-m] for m in range(1, j+1))/j)
    return e, e, zero(), zero()
def run(name, f, l00, p0, q0):
    l = zero(); l[0][0] = mpf(l00)
    for i in range(1, N+1): l[i][0] = mpf(random.uniform(-1, 1))/i; l[0][i] = mpf(random.uniform(-1, 1))/i
    l[1][0] = mpf(p0)+mpf(random.uniform(-.1, .1)); l[0][1] = mpf(q0)+mpf(random.uniform(-.1, .1))
    for it in range(N+1):
        x = f(l, da(l), ds(l))[0]
        for i in range(1, N+1):
            for j in range(1, N+1-i): l[i][j] = x[i-1][j-1]/(i*j)
    x, fl, fp, fq = f(l, da(l), ds(l)); c = add(mul(fp, fq), fl); h, k = add(c, da(fp), -1), add(c, ds(fq), -1)
    for lab, h, k in (("h", h, k), ("k", k, h)):
        out = []
        for r in range(4):
            out.append("%s%d(0,0) = %s" % (lab, r, nstr(h[0][0], 8)))
            if abs(h[0][0]) < mpf(10)**-40: break
            h, k = add(add(scal(h, 2), k, -1), dlog(h), -1), h
        print("  "+name+": "+",  ".join(out))
print("order %d, seed %s, Q = %s, branch %+d" % (N, sys.argv[2], sys.argv[3], br)); run("Liouville", f_liouville, 1, .3, .4); run("local problem", f_local, 2, -.4, .7)
