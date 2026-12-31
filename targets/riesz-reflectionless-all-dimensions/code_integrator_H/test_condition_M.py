# Curated by Paata Ivanisvili
# Numerical test (evidence, not a proof) of condition (M) in theorem_R_prime_all_d.md, Section 3: |Phi(x,y;z)| <= C MM(x,y,z) with the exponents tau, e_0, theta, eta named there,
# for random triples in R^d, d = 3, 4, 7, with moduli and distances between 1 and 10^-SCALE.  Printed: the largest quotient |Phi|/MM for each range of scales; it has to stay bounded.
# At the end four controls: with one exponent changed by 0.1 the quotient has to grow with the scale.
# Usage: python3 test_condition_M.py <certificate file> <number of triples per case> <seed>          (needs mpmath)
import random, sys
from mpmath import mp, mpf, sqrt
mp.dps = 60
L = [l for l in open(sys.argv[1]).read().split('\n') if l.strip() and not l.startswith('#')]; N = int(sys.argv[2]); random.seed(int(sys.argv[3]))
rows = [l.split() for l in L]; nH = int(rows[2][0]); H = [[mpf(v) for v in rows[3+i]] for i in range(nH)]       # C, a, tau
norm = lambda v: sqrt(sum(a*a for a in v)); sub = lambda v, w: [a-b for a, b in zip(v, w)]
def unit(d):
    v = [mpf(random.gauss(0, 1)) for _ in range(d)]; n = norm(v); return [a/n for a in v]
def test(d, s, dl, scale, ch=(0, 0, 0, 0)):
    s1 = 4-s-dl; e = (3*s-4)/2+dl; n0 = 1-(s1-s)/2; q = (s1-1)/2; sg = (s+s1)/2; A = s+s1+2*e; b = 2*e
    assert 2 < s1 < 4-s and e > 0 and 2*s < s1+2*e < 2+s
    tau = max(e, s+2-s1); e0 = max(s, s1-1); th = [e+s1-1, s+1, e+2*s1-2]; eta = min(sg-s, n0); assert tau < s1+2*e-s and min(th) > s and e0 < sg
    tau += ch[0]; e0 += ch[1]; th = [t+ch[2] for t in th]; eta += ch[3]
    phi = lambda r: r**(1-s1)/(s1-1)
    def a(x, y):                                             # a(x,y) = h_1(x;y)|y|^(-e)
        X, Y = norm(x), norm(y); h = n0*norm(sub(x, y))**(-s-1)
        for C, c, t in H: h += X**(-s-1)*C*(norm([u/X-c*v/X for u, v in zip(y, x)])**2+t)**(-q)
        return h*Y**(-e)
    def MM(P):
        P = sorted(P, key=norm); m = [norm(p) for p in P]; R = m[2]; D = sorted([norm(sub(P[0], P[1])), norm(sub(P[0], P[2])), norm(sub(P[1], P[2]))])
        if m[1] >= R/8 and m[0] >= R/16: return R**(-b)*(D[0]*D[1])**(-sg)*(D[0]/D[1])**eta
        if m[1] >= R/8: return R**(-A)*(R/m[0])**tau*(R/norm(sub(P[1], P[2])))**e0
        f = (m[1]/norm(sub(P[0], P[1])))**e0 if m[0] >= m[1]/8 else (m[1]/m[0])**tau
        return sum(R**(-t)*m[1]**(t-A) for t in th)*f
    worst = mpf(0)
    for _ in range(N):
        l = lambda: mpf(10)**(-random.uniform(scale-3, scale)) if random.random() < .5 else mpf(10)**(-random.uniform(0, 1))
        p = unit(d); k = random.randint(0, 3)
        if k == 0: r = l(); v = [a_+r*b_ for a_, b_ in zip(p, unit(d))]; w = [a_+l()*b_ for a_, b_ in zip(p, unit(d))]            # two or three close points far from 0
        elif k == 1: r = l(); v = [r*b_ for b_ in unit(d)]; w = [a_+l()*b_ for a_, b_ in zip(p, unit(d))]                          # one small point
        elif k == 2: r = l(); v = [r*b_ for b_ in unit(d)]; t = l(); w = [a_+r*t*b_ for a_, b_ in zip(v, unit(d))]                 # two small close points
        else: r = l(); v = [r*b_ for b_ in unit(d)]; w = [r*l()*b_ for b_ in unit(d)]                                              # two small points of different size
        P = [p, v, w]; random.shuffle(P); x, y, z = P
        if min(norm(x), norm(y), norm(z), norm(sub(x, y)), norm(sub(x, z)), norm(sub(y, z))) == 0: continue
        Phi = norm(z)**(-e)*(a(x, y)*phi(norm(sub(y, z)))-a(y, x)*phi(norm(sub(x, z)))); worst = max(worst, abs(Phi)/MM(P))
    return worst
for d in (3, 4, 7):
    for s in (mpf('1.3335'), mpf('1.36'), mpf('1.3712')):
        print('d = %d, s = %s, largest |Phi|/MM for scales 10^-3, 10^-6, 10^-10, 10^-15:' % (d, mp.nstr(s, 5)), '  '.join(mp.nstr(test(d, s, mpf('0.001'), k), 4) for k in (3, 6, 10, 15)), flush=True)
for name, ch in (('tau smaller', (-.1, 0, 0, 0)), ('e_0 smaller', (0, -.1, 0, 0)), ('theta larger', (0, 0, .1, 0)), ('eta larger', (0, 0, 0, .1))):
    print('control, %s by 0.1 (d = 4, s = 1.36):' % name, '  '.join(mp.nstr(test(4, mpf('1.36'), mpf('0.001'), k, tuple(mpf(str(c)) for c in ch)), 4) for k in (3, 6, 10, 15, 25)), flush=True)
