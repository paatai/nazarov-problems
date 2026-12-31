# Curated by Paata Ivanisvili
# High-precision values (mpmath, 40 digits) of the levels of the sets printed by cmp_level.c; checks: true value <= interval bound <= true value + 1e-11 |T|.
import sys
from mpmath import mp, mpf, quad, sin, cos, sqrt, lu_solve, matrix, findroot, pi, asinh, asin
mp.dps = 40
def level(L, G, w):
    n = len(L); a = [mpf(0)]
    for i in range(n-1): a.append(a[-1]+L[i]+G[i])
    b = [a[i]+L[i] for i in range(n)]; c = [(a[i]+b[i])/2 for i in range(n)]
    def pts(i, top=None):
        p = []; q = pi/2 if top is None else top
        if i > 0: z = sqrt(G[i-1]/L[i]); 
        else: z = mpf(1)
        x = z
        while x < pi/4: p.append(x); x *= 3
        r = sqrt(G[i]/L[i]) if i < n-1 else mpf(1); x = r; s = []
        while x < pi/4: s.append(pi/2-x); x *= 3
        return [mpf(0)]+[x for x in p+[pi/4]+s[::-1] if x < q]+[q]
    def w0(i, ph):
        s2 = sin(ph)**2; c2 = cos(ph)**2; R = mpf(1)
        for j in range(n):
            if j < i: u = L[i]*s2+(a[i]-b[j]); R *= u*(u+L[j])
            if j > i: u = L[i]*c2+(a[j]-b[i]); R *= u*(u+L[j])
        return 2/sqrt(R), a[i]+L[i]*s2
    def integ(i, f, top=None): return quad(lambda ph: (lambda W, x: W*f(x))(*w0(i, ph)), pts(i, top), maxdegree=8)
    A = matrix(n, n); B = matrix(n, 1)
    def pr(x, skip): 
        v = mpf(1)
        for m in range(n):
            if m != skip: v *= x-c[m]
        return v
    for i in range(n):
        for j in range(n): A[i, j] = integ(i, lambda x: pr(x, j))
        B[i] = -integ(i, lambda x: pr(x, -1))
    q = lu_solve(A, B); P = lambda x: pr(x, -1)+sum(q[j]*pr(x, j) for j in range(n))
    lo, hi = mpf(0), pi/2; X = lambda ph: a[w]+L[w]*sin(ph)**2; s = P(X(lo))
    for _ in range(110):
        m = (lo+hi)/2
        if P(X(m))*s > 0: lo = m
        else: hi = m
    return 2*abs(integ(w, P, (lo+hi)/2))
mx = -1; mn = 1; k = 0
for line in open(sys.argv[1]):
    v = line.split(); n = int(v[0]); w = int(v[1]); bd = mpf(float(v[2])); L = [mpf(float.fromhex(x)) for x in v[3:3+n]]; G = [mpf(float.fromhex(x)) for x in v[3+n:2+2*n]]; t = level(L, G, w); d = float((bd-t)/sum(L)); mx = max(mx, d); mn = min(mn, d); k += 1
    if k >= int(sys.argv[2]): break
print(f'{k} sets: (interval bound - true value)/|T| in [{mn:.2e}, {mx:.2e}]')
