# Curated by Paata Ivanisvili
# Exact comparison for test_rounding.cpp (rational arithmetic; all functions are rational functions of the input numbers).
import sys, os, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'code_audit_A3'))
from flint import fmpq, arb, ctx
import verify_certs3 as W
ctx.prec = 200; h = lambda s: W.q(float.fromhex(s)); certs = W.read3(sys.argv[1]); random.seed(1)
class T:                                                    # exact value and gradient with respect to (rho,D,c)
    __slots__ = ('v', 'd')
    def __init__(s, v, d=None): s.v = v; s.d = d or [fmpq(0)]*3
    def __add__(s, o): o = o if isinstance(o, T) else T(fmpq(o)); return T(s.v+o.v, [a+b for a, b in zip(s.d, o.d)])
    __radd__ = __add__
    def __neg__(s): return T(-s.v, [-a for a in s.d])
    def __sub__(s, o): return s+(-o if isinstance(o, T) else T(-fmpq(o)))
    def __rsub__(s, o): return (-s)+o
    def __mul__(s, o): o = o if isinstance(o, T) else T(fmpq(o)); return T(s.v*o.v, [a*o.v+s.v*b for a, b in zip(s.d, o.d)])
    __rmul__ = __mul__
    def inv(s): i = 1/s.v; return T(i, [-a*i*i for a in s.d])
    def pw(s, k): p = s.v**k; return T(p, [k*s.v**(k-1)*a for a in s.d])
def exact(C, x, D, c, seg, th, t2):
    """Phi - theta D + theta_2 B^2 and the second function of (P), straight from the text of constructor_A3.md"""
    x, D, c = T(x, [fmpq(1), fmpq(0), fmpq(0)]), T(D, [fmpq(0), fmpq(1), fmpq(0)]), T(c, [fmpq(0), fmpq(0), fmpq(1)]); ix = x.inv(); b = c*(1-D)*ix; k = C.k; g = [x.pw(a)-1 for a in C.a]; gd = [a*x.pw(a) for a in C.a]; b1 = b-1
    P = C.eta*b1*b1-(C.m1+C.m1p*(c-1))*g[0]-(C.m2+C.m2p*(c-1))*b1; Ky = T(fmpq(0)); Ks = T(fmpq(0))
    for i in range(k):
        P = P+2*C.sig[i]*b1*g[i]; Ks = Ks-2*C.tau[i]*b*gd[i]
        for j in range(k): P = P+C.T0[i][j]*g[i]*g[j]; Ky = Ky+C.T1[i][j]*gd[i]*gd[j]
    for a, ka, o in C.om: u = g[0]-a*g[1]+ka; P = P+o*u*u
    for t, w in C.hat[seg:]: P = P+(C.n-1)*w*(t-x)*ix; Ky = Ky-w
    for a, m, w in C.F:
        u = w*x.pw(a-1); d1 = D.pw(m-1) if m > 1 else T(fmpq(1)); dk = d1*D; P = P+(C.n-1)*u*dk; Ky = Ky+a*u*dk-m*u*d1*(1-D); Ks = Ks+m*u*d1*(1-D)
    V2 = P-th*D
    if t2 > 0: y = C.R*(1-D)*ix; V2 = V2+t2*(y*y-1)
    A2 = x*x*(1/(C.r*C.r))-1; e = Ks+th; return V2+A2*(Ky+e*e*(4*(C.Z*b*b+t2)).inv()), V2
cnt = dict(P=0, N=0, B=0, pts=0); bad = []; tight = 9.; wd = 0.
def inside(lo, v, hi, what):
    global bad
    if not (h(lo) <= v <= h(hi)): bad.append(what)
nuc = {}
for line in sys.stdin:
    s = line.split()
    if s[0] == 'P':
        a = int(s[1]); cnt['P'] += 1
        for x in (h(s[2]), h(s[3])):
            v = x**a; inside(s[4], v, s[5], line); inside(s[6], v, s[7], line); inside(s[8], a*x**(a-1), s[9], line)
        if s[2] == s[3]: wd = max(wd, float((h(s[5])-h(s[4]))/abs(h(s[2])**a)))
    elif s[0] == 'N':
        n, l = int(s[1]), int(s[2]); cnt['N'] += 1
        if l <= 4096:                                       # exact
            if l not in nuc:
                v = fmpq(1)
                for j in range(2, 4097, 2): v = -v*(j-1)/(n-3+j); nuc[j] = v
            inside(s[3], nuc[l], s[4], line)
        else:                                               # ball arithmetic, 200 bits
            v = W.nu_abs(n, l)*(1 if l % 4 == 0 else -1); lo, hi = arb(h(s[3])), arb(h(s[4]))
            if not (lo <= v and v <= hi): bad.append(line)
    elif s[0] == 'B':
        C = certs[int(s[1])]; seg = int(s[2]); z = [h(x) for x in s[3:14]]; cnt['B'] += 1
        for m in range(1 if z[0] == z[1] else 4):
            f = lambda a, b: a if a == b else (a if m == 0 else b if m == 1 else a+(b-a)*fmpq(random.randrange(1025), 1024)); x, D, c = f(z[0], z[1]), f(z[2], z[3]), f(z[4], z[5])
            e1, e2 = exact(C, x, D, c, seg, z[6], z[7]); cnt['pts'] += 1
            if e1.v > z[9] or e2.v > z[10]: bad.append('bound '+line)
            tight = min(tight, float(z[9]-e1.v) if z[0] == z[1] else 9.)
            inside(s[14], e1.v, s[15], line); inside(s[16], e2.v, s[17], line)
            for i in range(3): inside(s[18+2*i], e1.d[i], s[19+2*i], line); inside(s[24+2*i], e2.d[i], s[25+2*i], line)
print("n=%d: powers -24..46: %d intervals, largest relative width at points %.1e; nu_l: %d values up to l=70000; (P): %d boxes, %d exact evaluations with gradients; smallest (bound - exact value) at points %.1e; violations: %d" % (certs[0].n, cnt['P'], wd, cnt['N'], cnt['B'], cnt['pts'], tight, len(bad)))
for b in bad[:3]: print("   ", b[:300])
