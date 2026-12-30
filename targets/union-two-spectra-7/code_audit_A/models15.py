# Curated by Paata Ivanisvili
# Theorem 15 on small models: components of G_T, number of representations by points of different components, bound 2R+2T.
import random, itertools
from collections import Counter, defaultdict
random.seed(1)
def reps(P, Q): return Counter(a - b for a in P for b in Q)
def R(S): c = reps(S, S); c.pop(0, None); return max(c.values(), default=1)
def comps(L1, L2, T):
    M = reps(L1, L2); par = {x: x for x in list(L1) + list(L2)}
    def f(x):
        while par[x] != x: par[x] = par[par[x]]; x = par[x]
        return x
    for a in L1:
        for b in L2:
            if M[a - b] > T: par[f(a)] = f(b)
    g = defaultdict(list)
    for x in par: g[f(x)].append(x)
    return list(g.values()), {x: f(x) for x in par}, M
def check(L1, L2, T, name, show=True):
    L1, L2 = sorted(set(L1)), sorted(set(L2) - set(L1)); r = max(R(L1), R(L2)); C, lab, M = comps(L1, L2, T)
    c = Counter(); L = L1 + L2
    for x in L:
        for y in L:
            if x != y and lab[x] != lab[y]: c[x - y] += 1
    K = max(c.values(), default=0); assert K <= 2 * r + 2 * T, (name, K, r, T)
    S1 = set(L1); MC = 0
    for comp in C:
        A = [x for x in comp if x in S1]; B = [x for x in comp if x not in S1]; MC = max([MC] + list(reps(A, B).values()))
    if show: print("%-34s #L=%4d R=%d T=%d max M=%3d comps=%4d largest=%4d reps across=%d (bound %d) max M_C=%d" % (name, len(L), r, T, max(M.values()), len(C), max(map(len, C)), K, 2*r+2*T, MC), flush=True)
def fp3(p, Z, step=None, classes=None):
    psi = lambda z: z[0] + 4 * p * z[1] + 16 * p * p * z[2]; w = psi((p, p, p)); T0 = 5 * w; A, B = [], []
    for c in classes or range(1, p):
        h = 2 ** c * T0
        A += [Z * T0 + h + psi((s, c * s % p, c * s * s % p)) for s in range(p)]
        B += [h + psi((-t % p, c * t % p, c * t * t % p)) for t in range(p)]
    return A, B
for p in (3, 5, 7, 11, 13):
    for T in ((1, 2) if p < 11 else (1, 2)):
        A, B = fp3(p, 0); check(A, B, T, "F_%d^3, interlaced (Z=0)" % p)
def reguli(p):
    lab = defaultdict(lambda: random.getrandbits(220)); P1 = [(1, t) for t in range(p)] + [(0, 1)]
    X = list(itertools.product(range(p), repeat=4)); A, B = [], []
    for x in X:                                             # x = 2x2 matrix (x0 x1; x2 x3); L: coset of a(x)F^2, M: coset of F^2(x)b
        for a in P1:                                        # invariant of x modulo a(x)F^2: a^perp applied to the columns
            L = (a, (a[1]*x[0] - a[0]*x[2]) % p, (a[1]*x[1] - a[0]*x[3]) % p); A.append(lab['r', x] + lab['s', L])
        for b in P1:
            Mm = (b, (b[1]*x[0] - b[0]*x[1]) % p, (b[1]*x[2] - b[0]*x[3]) % p); B.append(lab['r', x] + lab['t', Mm])
    return A, B
for p in (2, 3):
    A, B = reguli(p); check(A, B, 1, "reguli p=%d, random 220-bit labels" % p)
for i in range(300):
    n = random.randint(5, 25); W = random.choice([40, 100, 300]); A = random.sample(range(W), n); B = random.sample(range(W), n)
    if i % 3 == 0: B = list({a + random.choice([1, 5]) for a in A})
    check(A, B, random.randint(1, 4), "random", show=False)
print("300 random pairs: bound 2R+2T never exceeded")
