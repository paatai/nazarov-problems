# Curated by Paata Ivanisvili
# Second paper audit: own check of Proposition 4.2.  Exact integers and fractions; standard library only.
#   nice -n 10 python3 check_return_set.py > check_return_set.txt        (about one minute)
# Part 1: greatest set with property (P) on the grid of the paper, found with a work list.  At the end every R_k equals the
#         intersection of R_k with the set of good points, and this is property (P).
# Part 2: exact test at random points (mu,c), also at end points, and at the corners and a random point of the rectangle Q.
# Part 3: digits: 40 random points c with |c| <= 0.9997 are expanded with the maps, and c is recovered from the signs.
import random
from fractions import Fraction as F
from bisect import bisect_left, bisect_right
from collections import deque
D, K = 10**8, 9602
M = [30119421]
for _ in range(K): M.append(M[-1] + M[-1]//4000)
assert M[-1] == 332057938 and all(x < y for x, y in zip(M, M[1:]))

def touch(lo, hi):                       # slabs that meet [lo,hi]; None if [lo,hi] is not inside [M_0,M_K]
    if lo < M[0] or hi > M[K]: return None
    return range(max(bisect_left(M, lo) - 1, 0), min(bisect_right(M, hi) - 1, K - 1) + 1)

def cap(x, y):
    r = []; i = j = 0
    while i < len(x) and j < len(y):
        l = max(x[i][0], y[j][0]); h = min(x[i][1], y[j][1])
        if l <= h: r.append((l, h))
        if x[i][1] < y[j][1]: i += 1
        else: j += 1
    return r

def find(A1, A2, B1, B2, N):
    TA = [touch(F(N*M[k], A2), F(N*M[k+1], A1)) for k in range(K)]
    TB = [touch(F(B1*M[k], N), F(B2*M[k+1], N)) for k in range(K)]
    def common(idx):
        S = R[idx[0]]
        for j in idx[1:]: S = cap(S, R[j])
        return S
    def good(k):                         # c (unit 1/D) for which one fixed map works for all mu in the slab and all (a,b)
        out = []
        if TA[k] is not None:
            for l, r in common(TA[k]):
                for s in (1, -1):        # s(1-a)/2 + a l <= c <= s(1-a)/2 + a r, affine in a
                    out.append((max(-((-(s*(N-A)*D + 2*A*l))//(2*N)) for A in (A1, A2)), min((s*(N-A)*D + 2*A*r)//(2*N) for A in (A1, A2))))
        if TB[k] is not None:
            lo = ((N-B2)*M[k])//(2*N); hi = -((-(N-B1)*M[k+1])//(2*N))       # lo <= (1-b)mu/2 <= hi
            for l, r in common(TB[k]): out += [(l + hi, r + lo), (l - lo, r - hi)]
        u = []
        for l, r in sorted(z for z in out if z[0] <= z[1]):
            if u and l <= u[-1][1]: u[-1] = (u[-1][0], max(u[-1][1], r))
            else: u.append((l, r))
        return u
    R = [[(-((D + M[k])//2) - 1, (D + M[k])//2 + 1)] for k in range(K)]
    rev = [[] for _ in range(K)]
    for k in range(K):
        for T in (TA[k], TB[k]):
            for j in T or (): rev[j].append(k)
    q = deque(range(K)); inq = [True]*K; steps = 0
    while q:
        k = q.popleft(); inq[k] = False; steps += 1
        n = cap(R[k], good(k))
        if n != R[k]:
            R[k] = n
            for i in rev[k]:
                if not inq[i]: inq[i] = True; q.append(i)
    final = all(cap(R[k], good(k)) == R[k] and R[k] for k in range(K))
    return R, final, steps

def inside(R, mu, c):
    if mu < M[0] or mu > M[K]: return False
    j = min(bisect_right(M, mu) - 1, K - 1)
    return any(l <= c <= r for i in ([j, j-1] if j > 0 and M[j] == mu else [j]) for l, r in R[i])

random.seed(20261222)
for name, A1, A2, B1, B2, N in (("Q_0", 2826, 2826, 3755, 3755, 10**4), ("Q_1", 28077, 28079, 37608, 37610, 10**5)):
    R, ok, steps = find(A1, A2, B1, B2, N)
    one = [k for k in range(K) if M[k] <= D <= M[k+1]]
    print(name, ": property (P)", ok, "; intervals", sum(map(len, R)), "; shortest longest interval", min(max(r-l for l, r in x) for x in R)/D,
          "; over mu=1: |c| <=", min(max(min(-l, r) for l, r in R[k] if l <= 0 <= r) for k in one)/D, flush=True)
    rnd = lambda x, y: x + F(random.randrange(1001), 1000)*(y - x)
    As = [F(A1, N), F(A2, N)]; Bs = [F(B1, N), F(B2, N)]; bad = 0
    for _ in range(12000):
        k = random.randrange(K); l, r = random.choice(R[k]); t = random.random()
        c = F(l) if t < .2 else F(r) if t < .4 else rnd(F(l), F(r))
        mus = [F(M[k]), F(M[k+1]), rnd(F(M[k]), F(M[k+1]))]; a3 = As + [rnd(*As)]; b3 = Bs + [rnd(*Bs)]
        bad += not any(all(inside(R, m/a, (c - s*(1-a)/2*D)/a) for m in mus for a in a3) or all(inside(R, b*m, c - s*(1-b)/2*m) for m in mus for b in b3) for s in (1, -1))
    print("   random exact tests: 12000, failures:", bad, flush=True)
    a, b, worst = As[0], Bs[0], 0
    for _ in range(40):
        c0 = F(random.randrange(-99970000, 99970001)); mu, c = F(D), c0; sa = sb = F(0); pa = pb = F(1)
        for step in range(60):
            for s in (1, -1):
                if inside(R, mu/a, (c - s*(1-a)/2*D)/a): sa += s*(1-a)/2*pa; pa *= a; mu, c = mu/a, (c - s*(1-a)/2*D)/a; break
                if inside(R, b*mu, c - s*(1-b)/2*mu): sb += s*(1-b)/2*pb; pb *= b; mu, c = b*mu, c - s*(1-b)/2*mu; break
            else: raise SystemExit("no map found")
        worst = max(worst, abs(sa + sb - c0/D))
    print("   40 expansions with 60 maps: largest error %.1e" % float(worst), flush=True)
