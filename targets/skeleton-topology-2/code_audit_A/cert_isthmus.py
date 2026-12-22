"""Hostile audit A, check 3c: a rigorous certificate, in ball arithmetic, for a loop saddle with zeros in its bulb,
independent of the asymptotic argument of Section 7(b).

For ANY finite set {b_j}, j<=n, in the unit disc, symmetric under conjugation, and R^2 = n+1/2, the circle |z|=1 is
invariant for u = log|(z-1) prod (z-b_j)(1-conj(b_j)z)| - R^2|z|^2/2 (exact identity).  With x = cos(theta),
   d_theta u(e^{i theta}) = sin(theta) G(x),
   G(x) = 1/(2(1-x)) + sum_{pairs b, conj b} 4(A a - 2 s x)/(A^2 - 4 A a x + 4 s x^2 + 4 a^2 - 4 s),
   a = Re b, s = |b|^2, A = 1+s,
and d_rr u(-1) = G(-1) - (2n+1).  So:  G > 0 on [-1,1)  and  G(-1) > 2n+1  imply that -1 is a nondegenerate loop
saddle at the simple zero 1 whose bulb is the unit disc and contains exactly the n zeros b_j.
The b_j below are explicit dyadic numbers (double precision roundings of the quantiles used in the note)."""
import sys, time
import numpy as np
from flint import arb, ctx
from isthmus_poly import build
ctx.prec = 80
n, r, rho = int(sys.argv[1]), float(sys.argv[2]), float(sys.argv[3])
p, Q = build(n, r, rho)
assert n % 2 == 0
z = (rho*np.exp(1j*p))[:n//2]                       # one of each pair, 0 < arg < pi
re = [float(v) for v in z.real]; im = [float(v) for v in z.imag]
assert all(v > 0 for v in im)
AA = []
for x, y in zip(re, im):
    a = arb(x); s = a*a+arb(y)*arb(y); assert s < 1
    A = 1+s; AA.append((A*a*4, 8*s, A*A+4*a*a-4*s, 4*A*a, 4*s))
def G(x):
    """encloses G on the ball x (x < 1)"""
    t = 1/(2*(1-x))
    x2 = x*x
    for (c0, c1, d0, d1, d2) in AA: t += (c0-c1*x)/(d0-d1*x+d2*x2)
    return t
def dG(x):
    t = 1/(2*(1-x)**2); x2 = x*x
    for (c0, c1, d0, d1, d2) in AA:
        D = d0-d1*x+d2*x2; t += (-c1*D-(c0-c1*x)*(2*d2*x-d1))/(D*D)
    return t
t0 = time.time()
top = G(arb(-1))
print("n =", n, " r =", r, " rho =", rho, " G(-1) =", top.str(12), "  2n+1 =", 2*n+1, "  G(-1) > 2n+1 :", bool(top > 2*n+1))
# x in [-1, 1): use x = -1 + e; adaptive subdivision; near x = 1 all terms are bounded and 1/(2(1-x)) is large
stack = []
grid = [-1.0]+[-1+10**k for k in np.linspace(-5, 0, 60)]+list(np.linspace(0, 0.999, 60)[1:])
grid = [float(g) for g in grid]
stack = [(grid[i], grid[i+1]) for i in range(len(grid)-1)]
cnt = 0; mn = None; ok = True
while stack:
    lo, hi = stack.pop(); cnt += 1
    a, b = arb(lo), arb(hi); m = (a+b)/2; X = m.union(a).union(b)
    g = G(m)+dG(X)*(X-m)
    if not (g > 0):
        if hi-lo < 1e-9: ok = False; print("FAILED near", lo, hi, g); break
        c = float((lo+hi)/2); stack += [(lo, c), (c, hi)]
    else:
        v = float(g.lower()); mn = v if mn is None else min(mn, v)
print("G > 0 on [-1, 0.999]:", ok, " intervals used", cnt, " smallest lower bound %.4f" % mn)
# the last piece [0.999,1): G(x) >= 1/(2(1-x)) + sum of the pair terms, enclosed on [0.999,1]
X = arb(0.999).union(arb(1)); t = arb(0)
for (c0, c1, d0, d1, d2) in AA: t += (c0-c1*X)/(d0-d1*X+d2*X*X)
print("sum of the pair terms on [0.999,1]:", t.str(8), "; 1/(2(1-x)) >= 500; positive:", bool(t+500 > 0))
print("CERTIFIED" if ok and bool(top > 2*n+1) and bool(t+500 > 0) else "NOT CERTIFIED", " [%.0f s]" % (time.time()-t0))
