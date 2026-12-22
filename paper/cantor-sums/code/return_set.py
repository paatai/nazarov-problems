# Curated by Paata Ivanisvili
# Return sets for the pairs (C_a, C_b), for all (a,b) in a rectangle [A1,A2]/N x [B1,B2]/N at once (A1=A2, B1=B2: one pair).
# Everything is exact integer or rational arithmetic; Python 3, standard library only.
#
#   python3 return_set.py A1 A2 B1 B2 N            (add the word "fast" to skip the second check)
#
# Notation of the paper: K_a = C_a-1/2, K_b = C_b-1/2, alpha = (1-a)/2, beta = (1-b)/2, and the four maps
#   A_s(mu,c) = (mu/a, (c-s*alpha)/a),   B_t(mu,c) = (b*mu, c-t*beta*mu),   s,t = +1,-1.
# The set is R = union over k<K of [M_k,M_{k+1}] x R_k, where R_k is a finite union of closed intervals.  Unit of length: 1/D.
# Property (P): for every k and every c in R_k there is one of the four maps that sends (mu,c) into R for all mu in
# [M_k,M_{k+1}] and all (a,b) in the rectangle.
# First the set is found (start with all |c| <= (1+mu)/2 and delete what is not covered until nothing changes).
# Then (P) is checked twice: by preimages (check 1), and by images of small boxes (check 2, which uses only D, M and R).
import sys
from fractions import Fraction as F
from bisect import bisect_left

A1, A2, B1, B2, N = map(int, sys.argv[1:6])
assert 0 < A1 <= A2 and 2*A2 < N and 0 < B1 <= B2 and 2*B2 < N
D, Q, LO, HI = 10**8, 4000, 30119421, 332011692             # unit, fineness of the slabs, range of mu
fl = lambda p, q: p // q                                     # floor and ceiling of p/q, q > 0
ce = lambda p, q: -((-p) // q)
M = [LO]
while M[-1] < HI: M.append(M[-1] + M[-1] // Q)
K = len(M) - 1

def slabs(lo, hi):
    """all j such that [M_j,M_{j+1}] meets [lo,hi] (integers); None if [lo,hi] is not contained in [M_0,M_K]"""
    if lo < M[0] or hi > M[K]: return None
    j = max(bisect_left(M, lo) - 1, 0); out = []
    while j < K and M[j] <= hi: out.append(j); j += 1
    return out
SA = [slabs(fl(N*M[k], A2), ce(N*M[k+1], A1)) for k in range(K)]      # slabs that mu/a can reach
SB = [slabs(fl(B1*M[k], N), ce(B2*M[k+1], N)) for k in range(K)]      # slabs that b*mu can reach

def meet(x, y):
    out = []; i = j = 0
    while i < len(x) and j < len(y):
        l = max(x[i][0], y[j][0]); r = min(x[i][1], y[j][1])
        if l <= r: out.append((l, r))
        if x[i][1] < y[j][1]: i += 1
        else: j += 1
    return out

def join(v):
    out = []
    for l, r in sorted(z for z in v if z[0] <= z[1]):
        if out and l <= out[-1][1]: out[-1] = (out[-1][0], max(out[-1][1], r))
        else: out.append((l, r))
    return out

def preimage(R, k):
    """a set of c for which one fixed map sends (mu,c) into R for all mu in slab k and all (a,b)"""
    J = []
    if SA[k]:
        S = R[SA[k][0]]
        for j in SA[k][1:]: S = meet(S, R[j])
        for l, r in S:
            for s in (1, -1):        # s*alpha+a*l <= c <= s*alpha+a*r for all a; both sides are affine in a
                J.append((max(ce(s*(N-A)*D + 2*A*l, 2*N) for A in (A1, A2)), min(fl(s*(N-A)*D + 2*A*r, 2*N) for A in (A1, A2))))
    if SB[k]:
        S = R[SB[k][0]]
        for j in SB[k][1:]: S = meet(S, R[j])
        bl, bh = fl((N-B2)*M[k], 2*N), ce((N-B1)*M[k+1], 2*N)                # bl <= beta*mu <= bh
        for l, r in S: J += [(l + bh, r + bl), (l - bl, r - bh)]             # c = c' + beta*mu, c = c' - beta*mu
    return join(J)

# ---------- search ----------
R = [[(-(D + M[k])//2 - 1, (D + M[k])//2 + 1)] for k in range(K)]
dep = [(SA[k] or []) + (SB[k] or []) for k in range(K)]
dirty = [True]*K; rounds = 0
while any(dirty):
    new = [False]*K; rounds += 1
    for k in range(K):
        if dirty[k] or any(new[j] for j in dep[k]):
            n = meet(R[k], preimage(R, k))
            if n != R[k]: R[k] = n; new[k] = True
    dirty = [any(new[j] for j in dep[k]) for k in range(K)]
print(f"rectangle [{A1},{A2}]/{N} x [{B1},{B2}]/{N}: slabs {K}, mu from {F(M[0],D)} to {F(M[K],D)} (= {M[0]/D}, {M[K]/D}), rounds {rounds}, intervals {sum(map(len, R))}")

# ---------- check 1: preimages ----------
ok1 = all(meet(R[k], preimage(R, k)) == R[k] for k in range(K))
wide = min(max((r - l for l, r in R[k]), default=-1) for k in range(K))
one = [k for k in range(K) if M[k] <= D <= M[k+1]]
h = min(max((min(-l, r) for l, r in R[k] if l <= 0 <= r), default=-1) for k in one)
print(f"check 1 of (P): {ok1}; every R_k contains an interval of length at least {wide/D}; over mu=1 the set R contains |c| <= {h/D}")

# ---------- check 2: images of small boxes, exact fractions; uses only D, M, R ----------
def check2():
    mu = [F(x, D) for x in M]; S = [[(F(l, D), F(r, D)) for l, r in x] for x in R]
    As = sorted({F(A1, N), F(A2, N)}); Bs = sorted({F(B1, N), F(B2, N)})
    def touched(m0, m1):                                                     # slabs that meet [m0,m1]
        j = max(bisect_left(mu, m0) - 1, 0)
        while j < K and mu[j] <= m1:
            if mu[j+1] >= m0: yield j
            j += 1
    def inside(m0, m1, c0, c1):                                              # is [m0,m1] x [c0,c1] contained in R ?
        return m0 >= mu[0] and m1 <= mu[K] and all(any(l <= c0 and c1 <= r for l, r in S[j]) for j in touched(m0, m1))
    def images(m0, m1, c0, c1):                                              # boxes containing the images for all (a,b); extreme values at corners
        for s in (1, -1):
            v = [(c - s*(1-a)/2)/a for c in (c0, c1) for a in As]; yield m0/As[-1], m1/As[0], min(v), max(v)
        for t in (1, -1):
            v = [c - t*(1-b)/2*m for c in (c0, c1) for b in Bs for m in (m0, m1)]; yield Bs[0]*m0, Bs[-1]*m1, min(v), max(v)
    boxes = bad = 0
    for k in range(K):
        P = set()                                                            # all points where an image box can touch an end point of R
        for j in touched(mu[k]/As[-1], mu[k+1]/As[0]): P |= {a*e + s*(1-a)/2 for I in S[j] for e in I for a in As for s in (1, -1)}
        for j in touched(mu[k]*Bs[0], mu[k+1]*Bs[-1]): P |= {e + t*(1-b)/2*m for I in S[j] for e in I for b in Bs for m in (mu[k], mu[k+1]) for t in (1, -1)}
        P = sorted(P)
        for l, r in S[k]:
            c = [l] + [p for p in P[bisect_left(P, l):bisect_left(P, r)] if p > l] + [r]
            for u, v in zip(c, c[1:]):
                boxes += 1; bad += not any(inside(*x) for x in images(mu[k], mu[k+1], u, v))
    return boxes, bad
ok2 = True
if "fast" not in sys.argv:
    boxes, bad = check2(); ok2 = bad == 0
    print(f"check 2 of (P): boxes {boxes}, boxes without an image inside R: {bad}")
print("VERIFIED" if ok1 and ok2 and wide > 0 and h > 0 else "NOT VERIFIED")
