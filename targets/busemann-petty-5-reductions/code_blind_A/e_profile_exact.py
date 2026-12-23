"""Exact checks for Theorem E (fractions only), n = 3 and n = 2.

Profile a = b^(n-1) on [0,1], b concave, b(0)=1, nonincreasing, int a = kappa.
n = 3:  max of int s^2 a :  b = 1 - beta s,                kappa = 1-beta+beta^2/3
        min of int s^2 a :  b = min(1,(1-s)/t),            kappa = 1-2t/3,   t = beta(3-beta)/2
Claim:  1.69 * m_min - m_max > 0 for all beta in [0,1]  (so the ratio of the axes is < 1.3 for every kappa).
"""
from fractions import Fraction as Fr
from math import comb, sqrt
import random


def padd(p, q):
    r = [Fr(0)]*max(len(p), len(q))
    for i, c in enumerate(p): r[i] += c
    for i, c in enumerate(q): r[i] += c
    return r
def pmul(p, q):
    r = [Fr(0)]*(len(p)+len(q)-1)
    for i, c in enumerate(p):
        for j, d in enumerate(q): r[i+j] += c*d
    return r
def scal(c, p): return [Fr(c)*x for x in p]
def ev(p, x): return sum(c*x**i for i, c in enumerate(p))
def integ(p, a, b): return sum(c*(b**(i+1)-a**(i+1))/(i+1) for i, c in enumerate(p))


# polynomials in beta
t = [Fr(0), Fr(3, 2), Fr(-1, 2)]
t2, t3 = pmul(t, t), pmul(t, pmul(t, t))
mmin = padd(padd([Fr(1, 3)], scal(Fr(-2, 3), t)), padd(scal(Fr(1, 2), t2), scal(Fr(-2, 15), t3)))
mmax = [Fr(1, 3), Fr(-1, 2), Fr(1, 5)]
p = padd(scal(Fr(169, 100), mmin), scal(-1, mmax))

# the closed forms against direct integration
for k in range(0, 11):
    b = Fr(k, 10); T = ev(t, b); kap = 1-b+b*b/3
    lin = [Fr(1), -b]; a = pmul(lin, lin)
    assert integ(a, Fr(0), Fr(1)) == kap and integ([0, 0]+a, Fr(0), Fr(1)) == ev(mmax, b)
    if T:
        d = [Fr(1)/T, -Fr(1)/T]; a2 = pmul(d, d)
        assert (1-T)+integ(a2, 1-T, Fr(1)) == kap
        assert (1-T)**3/3+integ([0, 0]+a2, 1-T, Fr(1)) == ev(mmin, b)


def bern(p, a, b):
    """Bernstein coefficients of p on [a,b]"""
    n = len(p)-1; q = [Fr(0)]*(n+1)
    for i, c in enumerate(p):                      # p(a+(b-a)x)
        for j in range(i+1): q[j] += c*comb(i, j)*a**(i-j)*(b-a)**j
    return [sum(Fr(comb(i, j), comb(n, j))*q[j] for j in range(i+1)) for i in range(n+1)]


def positive(p, a, b, depth=0):
    B = bern(p, a, b)
    if min(B) > 0: return [(a, b, min(B))]
    assert depth < 40, "not certified"
    m = (a+b)/2
    return positive(p, a, m, depth+1)+positive(p, m, b, depth+1)


cert = positive(p, Fr(0), Fr(1))
print("n=3: 1.69*m_min - m_max > 0 on [0,1]: certified on", len(cert), "dyadic intervals; smallest Bernstein coefficient", float(min(c[2] for c in cert)))
best = max(((ev(mmax, Fr(k, 2000))/ev(mmin, Fr(k, 2000))), Fr(k, 2000)) for k in range(2001))
b = best[1]
print("n=3: largest ratio on a grid: %.6f, square root %.6f, at beta=%.4f, kappa=%.4f, C/|K|=%.4f" % (best[0], sqrt(best[0]), b, 1-b+b*b/3, 1/(2*float(1-b+b*b/3))))
for name, c in (("C=0.886|K|", Fr(886, 1000)), ("C=0.75|K|", Fr(3, 4))):
    kap = float(1/(2*c)); be = 1.5*(1-sqrt(1-4*(1-kap)/3))
    print("n=3: %s: kappa=%.5f, square root of the ratio %.5f" % (name, kap, sqrt(ev([float(x) for x in mmax], be)/ev([float(x) for x in mmin], be))))

# n = 2, regular hexagon (a Radon curve, so (1) holds): kappa = 3/4, a = b concave
kap = Fr(3, 4); be = 2*(1-kap); T = 2*(1-kap)
M = Fr(1, 3)-be/4
m = (1-T)**3/3+integ([0, 0, 1/T, -1/T], 1-T, Fr(1))
print("n=2, kappa=3/4: m_max/m_min =", M/m, " (regular hexagon: (circumradius/inradius)^2 = 4/3)")

# random concave profiles: the two bounds of section 3 (n=3) and the general bounds kappa^3/3 <= m <= 2 kappa^3
rnd = random.Random(7); worst = [9., 9., 9., 9.]; used = 0
for _ in range(20000):
    k = rnd.randint(1, 5); lines = [(1., 0.)]
    for _ in range(k):                              # b = min of lines through points of the graph region b >= 1-s
        s0 = rnd.random(); sl = rnd.random()**2*3; v = max(1-s0, rnd.random()); lines.append((v+sl*s0, -sl))
    f = lambda s: min([1.]+[c+d*s for c, d in lines])
    if f(0) < 1 or f(1) < 0: continue
    used += 1
    N = 400; S = [(i+.5)/N for i in range(N)]; A = [f(s)**2 for s in S]
    K = sum(A)/N; m2 = sum(s*s*x for s, x in zip(S, A))/N
    be = 1.5*(1-sqrt(max(0, 1-4*(1-K)/3)))
    lo, hi = ev([float(x) for x in mmin], be), ev([float(x) for x in mmax], be)
    for i, v in enumerate((m2-lo, hi-m2, m2-K**3/3, 2*K**3-m2)): worst[i] = min(worst[i], v)
print("random profiles tested:", used, " smallest slack of the four inequalities:", ["%.2e" % w for w in worst])
