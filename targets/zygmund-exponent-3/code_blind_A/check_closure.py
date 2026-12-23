# Curated by Paata Ivanisvili
# Blind reconstruction A, test 1: Claim 0 and the chain in Claim 3, exactly, for arc-sets whose end points lie on the grid (1/N)Z.
# A set is a list of N cells; cell k is the closed arc [k/N,(k+1)/N]. Runs of filled cells are components, runs of empty cells are gaps.
import random, sys
from fractions import Fraction as Q

def runs(S):
    """cyclic runs (value, start, length) in order; None if all cells have the same value"""
    N = len(S)
    if all(S) or not any(S): return None
    s = next(k for k in range(N) if S[k] != S[k-1])
    out = []; k = s
    while k < s+N:
        v = S[k % N]; j = k
        while j < s+N and S[j % N] == v: j += 1
        out.append((v, k % N, j-k)); k = j
    return out

def thin_gaps(S, th):
    r = runs(S)
    if r is None: return []            # empty set does not occur; the full set has no gap
    m = len(r); out = []
    for i, (v, a, l) in enumerate(r):
        if not v:
            L, R = r[i-1][2], r[(i+1) % m][2]
            if l*th.denominator <= th.numerator*(L+R): out.append((a, l))
    return out

def fill(S, gaps):
    S = list(S)
    for a, l in gaps:
        for j in range(l): S[(a+j) % len(S)] = True
    return S

def closure(S, th):
    while True:
        g = thin_gaps(S, th)
        if not g: return S
        S = fill(S, g)

def closure_random_order(S, th):
    while True:
        g = thin_gaps(S, th)
        if not g: return S
        S = fill(S, [random.choice(g)])

def is_closed(S, th): return all(S) or not thin_gaps(S, th)
sub = lambda S, T: all(t or not s for s, t in zip(S, T))

random.seed(7)
def rand_set(N):
    S = [False]*N
    for _ in range(random.randint(1, 12)):
        a = random.randrange(N); l = max(1, int(N*10**random.uniform(-2.5, -0.3)))
        for j in range(min(l, N-1)): S[(a+j) % N] = True
    return S

out = []
for th in (Q(1, 16), Q(1, 32), Q(1, 100), Q(1, 4), Q(1)):
    n = 0; full = 0; big = 0
    for _ in range(int(sys.argv[1]) if len(sys.argv) > 1 else 3000):
        N = random.choice((60, 240, 600)); F = rand_set(N)
        if not any(F): continue
        c = closure(F, th); assert is_closed(c, th) and sub(F, c)
        for _ in range(2): assert closure_random_order(F, th) == c
        F2 = [a or b for a, b in zip(F, rand_set(N))] if random.random() < .5 else [a or random.random() < .02 for a in F]
        assert sub(c, closure(F2, th))
        n += 1; full += all(c); big += sum(c) > sum(F)
    out.append('theta = %s: %d random arc-sets, closure = T in %d cases, larger than F in %d; order independence and monotonicity hold' % (th, n, full, big))

# minimality: cl(F) is the smallest closed arc-set containing F (all pairs, small grid)
N = 12
for th in (Q(1, 16), Q(1, 4), Q(1, 2)):
    sets = [[bool(m >> k & 1) for k in range(N)] for m in range(1, 1 << N)]
    closed = [m for m, S in zip(range(1, 1 << N), sets) if is_closed(S, th)]
    for m, S in zip(range(1, 1 << N), sets):
        c = sum(1 << k for k, v in enumerate(closure(S, th)) if v)
        assert all(h & c == c for h in closed if h & m == m) and c in closed
    out.append('theta = %s, N = %d: cl(F) is the smallest closed set containing F, for all %d arc-sets F (%d closed ones)' % (th, N, len(sets), len(closed)))

# the chain in the proof of Claim 3: theta <= eps/8, groups of single fillings
for eps in (Q(1), Q(1, 2), Q(1, 4)):
    th = min(Q(1, 16), eps/8); cnt = 0; worst = 0.0
    for _ in range(1500):
        N = random.choice((400, 1000, 3000)); F = rand_set(N)
        if not any(F): continue
        target = closure(F, th); K = F; H = [F]
        while K != target:
            base = sum(H[-1])
            while True:
                g = thin_gaps(K, th)
                if not g: break
                K = fill(K, [random.choice(g)])
                if sum(K)-base >= eps*base/2: break
            assert sum(K)-base <= eps*base and sub(H[-1], K) and sub(K, closure(H[-1], th))
            if K != target: assert sum(K) >= (1+eps/2)*base
            H.append(K)
        s = sum(sum(F)/sum(h) for h in H[:-1]); worst = max(worst, s*float(eps)/3); cnt += 1
    out.append('eps = %s, theta = %s: %d chains; max of (eps/3)|F| sum_j 1/|H_j| = %.3f <= 1' % (eps, th, cnt, worst))
print('Curated by Paata Ivanisvili'); print('\n'.join(out))
