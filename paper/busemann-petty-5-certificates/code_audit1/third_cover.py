# Curated by Paata Ivanisvili
# Paper audit 1: a third rigorous proof of Proposition 5.2, written from the printed text only (Sections 2.3, 5.4, 5.6), in ball arithmetic with 128 bits (python-flint).
# The boxes of (c,v,w) are divided adaptively.  No code of the programs of the paper is used.   Usage: python3 third_cover.py CERTIFICATE_FILE
import sys, time
from flint import arb, ctx
ctx.prec = 128
def read(fn):
    t = [w for l in open(fn) if not l.startswith('#') for w in l.split()]; p = 0; out = []
    while p < len(t): n, k, e, I, J, M = map(int, t[p:p+6]); out.append(tuple(float(x) for x in t[p+6:p+10])); p += 6 + 4 + 4 + 32 + 8 + 6 + 3*I + 2*J + 3*M
    return n, out
n, C = read(sys.argv[1]); t0 = time.time(); half = arb(1)/2
kap = lambda m: arb.pi()**(arb(m)/2)/(arb(m)/2 + 1).gamma(); Q = kap(n)/(2*kap(n - 1))                                   # I = Q v/c
def Vflat(I): a = (n*I - 1)/(n - 1); u = 1 - a; return (a**3/3 + u*(a*a/n + 2*a*u/(n*(n + 1)) + 2*u*u/(n*(n + 1)*(n + 2))))/I
def lin(s): q = 1 - arb(s); I = (1 - q**n)/(n*arb(s)); return I, ((1 - q**n)/n - 2*(1 - q**(n + 1))/(n + 1) + (1 - q**(n + 2))/(n + 2))/(arb(s)**3*I)      # I(g), V(g) for g = 1 - s t
table = []                                                    # V_sharp(I) <= V(g) for every g = 1 - s t with I(g) >= I; table of 4000 values of s
for k in range(1, 4001): I, V = lin(k/4000); table.append((float(I.lower()) - 1e-15, float(V.upper()) + 1e-15))          # 1e-15: more than the rounding error of float()
def Vsharp(I):                                                # upper bound for V_sharp on (0, I], I a float
    lo, hi = -1, 3999                                         # largest k with I(g_k) >= I; I(g) decreases in s
    if table[0][0] < I: return 1/3 + 1e-15
    lo = 0
    while hi - lo > 1:
        m = (lo + hi)//2
        if table[m][0] >= I: lo = m
        else: hi = m
    return table[hi][1] if table[hi][0] >= I else table[lo][1]
def moment(R1, v2):                                           # upper bound for E rho^(n+2), if E rho^(n-1) = 1, E rho^n <= v2, rho <= R1 (criterion (E2))
    a, b = 0., 1.
    for _ in range(40):
        x = (a + b)/2; p = (1 - x**(n - 1))/(R1**(n - 1) - x**(n - 1))
        if x**n + p*(R1**n - x**n) > v2: a = x
        else: b = x
    if not 0 < x < R1: return None
    x, R = arb(x), arb(R1); d = (R**(n - 1) - x**(n - 1))/(n - 1); c1 = (R**(n + 2) - x**(n + 2) - (n + 2)*x**3*d)/(R**n - x**n - n*x*d); b1 = ((n + 2)*x**3 - n*c1*x)/(n - 1); a1 = x**(n + 2) - b1*x**(n - 1) - c1*x**n
    return a1 + b1 + c1*arb(v2) if c1 > 0 else None
ends = sorted({x for c in C for x in c[:2]}); cm = float((arb((n + 1)*(n + 2))/6).sqrt().upper()) + 1e-12; vm = float((arb(n + 2)/3).sqrt().upper()) + 1e-12; wm = (n - 1)/3 + 1e-12; assert ends[0] == 1
grid = [e for e in ends if e < cm] + [cm]; st = [(a, b, 1., vm, 0., wm) for a, b in zip(grid, grid[1:])]; cnt = dict(boxes=0, covered=0, E1=0, E2=0); used = set(); bad = []; big = 1.
while st and not bad:
    B = st.pop(); c1, c2, v1, v2, w1, w2 = B; cnt['boxes'] += 1; I1, I2 = Q*v1/c2, Q*v2/c1
    if I1 > 1 or I2*n < 1 or arb(v1) > arb(c2)**n: cnt['E1'] += 1; continue
    i1 = I1.lower() if I1 > arb(1)/n else arb(1)/n; i2 = min(1., float(I2.upper()) + 1e-15); r2 = (1 + arb(w1))*arb(v1)**2/((n + 2)*arb(Vsharp(i2))); R2 = (1 + arb(w2))*arb(v2)**2/((n + 2)*Vflat(i1))
    if r2 > 1 or R2 < arb(c1)**2 or R2 < arb(v1)**2: cnt['E1'] += 1; continue
    r0, R0 = float(r2.sqrt().lower())*(1 - 1e-15), float(R2.sqrt().upper())*(1 + 1e-15); j = next((j for j, c in enumerate(C) if c[0] <= c1 and c2 <= c[1] and c[2] <= r0 and R0 <= c[3]), None)
    if j is not None: cnt['covered'] += 1; used.add(j); big = max(big, c2); continue
    if R0 > 1.0001 and v2 < R0:
        M = moment(R0*(1 + 1e-14), v2)
        if M is not None and (1 + arb(w1))*arb(v1)**3 > M: cnt['E2'] += 1; continue
    s = max(range(3), key=lambda i: (c2 - c1, v2 - v1, .4*(w2 - w1))[i]); m = (B[2*s] + B[2*s+1])/2
    if B[2*s+1] - B[2*s] < 1e-6: bad.append(B)
    p, q = list(B), list(B); p[2*s+1] = m; q[2*s] = m; st += [tuple(p), tuple(q)]
print('n = %d: %s, elements used: %d of %d, largest c in a covered box: %.4f: %s, %.0f s' % (n, cnt, len(used), len(C), big, 'NOT COVERED %r' % bad if bad else 'EVERYTHING COVERED', time.time() - t0))
