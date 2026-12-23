# Curated by Paata Ivanisvili
# Comparison for test_rounding6.cpp: exact rational values for the functions of (P); P_l(t) and B_l from ball arithmetic with 2000 bits (own formulas, verify_certs6.py).
import sys, os, random
sys.path[:0] = [os.path.dirname(os.path.abspath(__file__)), os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'code_audit_A4')]
import verify_certs6 as VC
from flint import fmpq, arb, ctx
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'code_audit_A4', 'test_rounding.py')).read(); a = src.index('class T:'); b = src.index('cnt = dict'); W = VC.W; exec(src[a:b])   # exact jets and the function exact(...)
ctx.prec = 200; h = lambda s: W.q(float.fromhex(s)); certs = VC.read6(sys.argv[1]); random.seed(1); bad = []; cnt = dict(L=0, B=0, pts=0); G = {}; tight = 9.; wmax = 0.
def new(C, x):                                 # the new terms and their derivative with respect to rho, exact
    n = C.n; pm = 1-C.r**(n-1); v = C.k0-C.m3*x**n-C.m5*x**(n+2); d = -n*C.m3*x**(n-1)-(n+2)*C.m5*x**(n+1)
    for i, t, w in C.tr: e = C.a[i]; v += w*pm*(x**e-C.r**e); d += w*pm*e*x**(e-1)
    return v, d
def inside(lo, v, hi, what):
    if not (h(lo) <= v <= h(hi)): bad.append(what)
for line in sys.stdin:
    s = line.split()
    if s[0] == 'L':
        n, l, t = int(s[1]), int(s[2]), h(s[3]); cnt['L'] += 1; key = (n, s[3])
        if key not in G: G[key] = VC.gegenbauer(n, t, 2048)
        p = G[key][l]; lo, hi, bd = arb(h(s[5])), arb(h(s[6])), arb(h(s[4]))
        if not (lo <= p and p <= hi): bad.append(line)
        if any(not abs(G[key][j]) <= bd for j in range(l, 2049, 2)): bad.append('B '+line)
        if float.fromhex(s[4]) < 1 and not VC.laplace_bound(n, t, l) <= bd*(1+arb(2)**-40): bad.append('B2 '+line)
        wmax = max(wmax, float.fromhex(s[6])-float.fromhex(s[5]))
    else:
        C = certs[int(s[1])]; seg = int(s[2]); z = [h(x) for x in s[3:14]]; cnt['B'] += 1
        for m in range(1 if z[0] == z[1] else 4):
            f = lambda a, b: a if a == b else (a if m == 0 else b if m == 1 else a+(b-a)*fmpq(random.randrange(1025), 1024)); x, D, c = f(z[0], z[1]), f(z[2], z[3]), f(z[4], z[5])
            e1, e2 = exact(C, x, D, c, seg, z[6], z[7]); v, d = new(C, x); e1.v += v; e2.v += v; e1.d[0] += d; e2.d[0] += d; cnt['pts'] += 1
            if e1.v > z[9] or e2.v > z[10]: bad.append('bound '+line)
            inside(s[14], e1.v, s[15], line); inside(s[16], e2.v, s[17], line)
            for i in range(3): inside(s[18+2*i], e1.d[i], s[19+2*i], line); inside(s[24+2*i], e2.d[i], s[25+2*i], line)
print("n=%d: P_l(t) and B(l): %d values (l<=1024, comparison of |P_j| with B(l) for all even j from l to 2048), largest width of the enclosures %.1e; (P) with the new terms: %d boxes, %d exact evaluations with gradients; violations: %d" % (certs[0].n, cnt['L'], wmax, cnt['B'], cnt['pts'], len(bad)))
for b in bad[:3]: print("   ", b[:260])
