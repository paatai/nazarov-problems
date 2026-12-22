# Independent check of Proposition 4.2 (existence of the sets R_k with property (P)).  Exact integer arithmetic.
# Written without reading the program of the paper.  Usage: my_return_set.py {Q0|Q1} {paper|dyadic}; the sets are also saved to /tmp for orbit_test.py
import sys, time
from fractions import Fraction as Fr
from bisect import bisect_left, bisect_right
Qname, gridname = sys.argv[1], sys.argv[2]
a0, a1, b0, b1 = {'Q0': (Fr(2826,10**4),)*2+(Fr(3755,10**4),)*2, 'Q1': (Fr(28077,10**5), Fr(28079,10**5), Fr(37608,10**5), Fr(37610,10**5))}[Qname]
if gridname == 'paper':
    U = 10**8; M = [30119421]
    for k in range(9602): M.append(M[-1]+M[-1]//4000)
else:                                                    # a different unit, a different grid and different end points
    U = 2**32; M = [int(Fr(29, 100)*U)]
    while M[-1] < Fr(34, 10)*U: M.append(M[-1]+M[-1]//5000+1)
K = len(M)-1
fl = lambda x: x.numerator//x.denominator
ce = lambda x: -((-x.numerator)//x.denominator)
def meets(lo, hi):                                       # all j such that [M_j, M_{j+1}] meets [lo, hi]; None if [lo, hi] is not inside [M_0, M_K]
    if lo < M[0] or hi > M[K]: return None
    j0 = max(bisect_left(M, lo)-1, 0); j1 = min(bisect_right(M, hi)-1, K-1); return j0, j1
Aidx = [meets(M[k]/a1, M[k+1]/a0) for k in range(K)]
Bidx = [meets(b0*M[k], b1*M[k+1]) for k in range(K)]
for idx, f0, f1 in ((Aidx, 1/a1, 1/a0), (Bidx, b0, b1)):  # brute-force check of the index ranges on a sample
    for k in range(0, K, 997):
        if idx[k] is not None:
            want = [j for j in range(K) if M[j+1] >= f0*M[k] and M[j] <= f1*M[k+1]]; assert want == list(range(idx[k][0], idx[k][1]+1))
def inter(P, Q):
    out = []; i = j = 0
    while i < len(P) and j < len(Q):
        l = max(P[i][0], Q[j][0]); r = min(P[i][1], Q[j][1])
        if l <= r: out.append((l, r))
        if P[i][1] < Q[j][1]: i += 1
        else: j += 1
    return out
def union(P):                                            # union of closed real intervals; only intervals that really touch are joined
    P = sorted(P); out = []
    for l, r in P:
        if out and l <= out[-1][1]: out[-1] = (out[-1][0], max(out[-1][1], r))
        else: out.append((l, r))
    return out
al = [(1-a)/2*U for a in (a0, a1)]; be = [(1-b)/2 for b in (b0, b1)]
def good(R, k):                                          # set of c (closed intervals) for which one of the four maps works on the whole box
    G = []
    if Aidx[k] is not None:
        S = R[Aidx[k][0]]
        for j in range(Aidx[k][0]+1, Aidx[k][1]+1): S = inter(S, R[j])
        for l, r in S:
            for s in (1, -1):
                lo = max(ce(a*l+s*x) for a, x in zip((a0, a1), al)); hi = min(fl(a*r+s*x) for a, x in zip((a0, a1), al))
                if lo <= hi: G.append((lo, hi))
    if Bidx[k] is not None:
        S = R[Bidx[k][0]]
        for j in range(Bidx[k][0]+1, Bidx[k][1]+1): S = inter(S, R[j])
        shifts = [b*m for b in be for m in (M[k], M[k+1])]
        for l, r in S:
            for s in (1, -1):
                lo = max(ce(l+s*x) for x in shifts); hi = min(fl(r+s*x) for x in shifts)
                if lo <= hi: G.append((lo, hi))
    return union(G)
t0 = time.time()
R = [[(-((U+M[k+1]+1)//2), (U+M[k+1]+1)//2)] for k in range(K)]; rounds = 0
todo = set(range(K))
while True:
    rounds += 1; changed = 0
    for k in range(K):
        new = [iv for iv in inter(R[k], good(R, k)) if iv[1] > iv[0]]
        if new != R[k]: R[k] = new; changed += 1
    if any(not x for x in R): print('EMPTY', rounds); sys.exit()
    if not changed: break
# final test of (P), separate from the search: every interval of R_k lies in one component of good(R,k)
ok = all(any(l <= x and y <= r for l, r in good(R, k)) for k in range(K) for x, y in R[k])
longest = min(max(r-l for l, r in x) for x in R)
ones = [k for k in range(K) if M[k] <= U <= M[k+1]]
half = min(max(min(-l, r) for l, r in R[k] if l <= 0 <= r) for k in ones)
print('%s %s: slabs %d, M_0=%.8f, M_K=%.8f, sweeps %d, intervals %d, property (P): %s' % (Qname, gridname, K, M[0]/U, M[K]/U, rounds, sum(map(len, R)), ok))
print('   shortest longest interval %.8f, slabs over mu=1: %d, R contains |c|<=%.8f there; %.0f s' % (longest/U, len(ones), half/U, time.time()-t0))
import pickle; pickle.dump((U, M, R, (a0, a1, b0, b1)), open('/tmp/cs_%s_%s.pkl' % (Qname, gridname), 'wb'))
