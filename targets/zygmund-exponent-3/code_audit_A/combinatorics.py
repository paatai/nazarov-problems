"""Curated by Paata Ivanisvili
Audit A of zygmund-exponent-3: own exact checks (integer arithmetic on a circle of length N0) of the combinatorial parts of constructor_A.md.
theta = 1/T, T an integer >= 16. An arc-set is a sorted list of disjoint closed arcs (a, l): start a, length l > 0; the full circle is None.
(1) closure: one-at-a-time filling in random order ends at the same set as the simultaneous map; monotonicity F c F' => cl F c cl F'; thick sets have |G| (1+2 theta) < 1.
(2) Lemma 1: median scale, the arcs J_c^{+-} are pairwise disjoint, |G_1| >= (1+theta/16)|G|, |E'| >= |G|/4 for tuples of shifts in [0, 4 delta*] (extreme and random ones).
(3) Proposition 4: every stage adds at most eps |H_j|, all but the last one multiply the measure by at least 1+eps/2.
"""
import random
from fractions import Fraction as F
N0 = 2**44; rnd = random.Random(11)
def norm(arcs):                                   # union of closed arcs, merged
    if arcs is None: return None
    A = sorted((a % N0, l) for a, l in arcs); out = []
    for a, l in A:
        if l >= N0: return None
        if out and a <= out[-1][0]+out[-1][1]: out[-1][1] = max(out[-1][1], a+l-out[-1][0])
        else: out.append([a, l])
    while len(out) > 1 and out[-1][0]+out[-1][1]-N0 >= out[0][0]:
        e = out[0][0]+out[0][1]+N0; out[-1][1] = max(out[-1][1], e-out[-1][0]); out.pop(0)
    if out[0][1] >= N0 or (len(out) == 1 and out[0][1] >= N0): return None
    return [tuple(x) for x in out]
def gaps(A): return [((a+l) % N0, (A[(i+1) % len(A)][0]-a-l) % N0 if len(A) > 1 else N0-l, i, (i+1) % len(A)) for i, (a, l) in enumerate(A)]
def thin(A, T): return [g for g in gaps(A) if T*g[1] <= A[g[2]][1]+A[g[3]][1]]
def size(A): return N0 if A is None else sum(l for a, l in A)
def fill(A, gs): return norm(list(A)+[(g[0], g[1]) for g in gs])
def cl(A, T):
    while A is not None:
        g = thin(A, T)
        if not g: return A
        A = None if len(g) == len(A) else fill(A, g)
    return None
def cl_random(A, T, stop=None):
    while A is not None:
        g = thin(A, T)
        if not g: return A
        A = None if len(A) == 1 else fill(A, [rnd.choice(g)])
        if stop and size(A) >= stop: return A
    return None
def subset(A, B):
    if B is None: return True
    return A is not None and all(any((a-b) % N0 + l <= m for b, m in B) for a, l in A)
def cantor(lo, le, lev, dens):                    # arc with thin holes at several levels, random positions
    if lev == 0 or le < 64: return [(lo, le)]
    h = max(1, int(le*dens*rnd.random())); p = lo+int((le-h)*(.2+.6*rnd.random())); return cantor(lo, p-lo, lev-1, dens)+cantor(p+h, lo+le-p-h, lev-1, dens)
def sample():
    k = rnd.randint(1, 5); out = []
    for _ in range(k):
        le = int(N0*2**(-rnd.uniform(2, 14))); out += cantor(rnd.randrange(N0), le, rnd.randint(0, 6), rnd.choice([.05, .12, .3, .9]))
    return norm(out)
st = dict(order=0, mono=0, thick=0, lem=0, stage=0); mingain = 9.; minE = 9.; maxstage = 0.
for trial in range(6000):
    A = sample(); T = rnd.choice([16, 20, 40, 100])
    if A is None: continue
    C = cl(A, T); assert cl_random(A, T) == C; st['order'] += 1
    B = norm(list(A)+(sample() or [])); 
    if B is not None: assert subset(C if C else [(0, N0)], cl(B, T)) if C is not None else cl(B, T) is None; st['mono'] += 1
    if C is not None:
        assert F(size(C), N0)*(1+F(2, T)) < 1; st['thick'] += 1
        G = C; tot = size(G); L = sorted((l for a, l in G), reverse=True); s = 0
        for l in L:
            s += l
            if 2*s >= tot: d8 = l; break          # delta* = d8/8
        assert 2*sum(l for a, l in G if l >= d8) >= tot and 2*sum(l for a, l in G if l <= d8) >= tot
        h = [F(min(8*l, d8), 16*T) for a, l in G]  # h_c = (theta/2) min(l, delta*)
        for i, (a, g, c, e) in enumerate(gaps(G)): assert g > 2*(h[c]+h[e])*F(99, 100) and h[c] < F(g, 2)
        assert all(2*h[i] < G[i][1] for i in range(len(G)))
        gain = sum(2*x for x in h)/tot; assert gain >= F(1, 16*T); mingain = min(mingain, float(gain*T)); st['lem'] += 1
        for tup in ([0, d8//2], [d8//2]*3, [rnd.randint(0, d8//2) for _ in range(17)], [k*(d8//2)//16 for k in range(17)]):
            lo, hi = min(tup), max(tup)            # intersection of G - s_k: exact for the part coming from single components
            val = sum(max(0, l-(hi-lo)) for a, l in G); minE = min(minE, val/tot); assert 4*val >= tot
    eps = rnd.choice([F(1), F(1, 2), F(1, 4)]); TT = max(16, int(8/eps)); H = A; K = cl(A, TT)
    while H != K:
        s0 = size(H); H2 = cl_random(H, TT, stop=(1+eps/2)*s0); assert size(H2)-s0 <= eps*s0; maxstage = max(maxstage, float((size(H2)-s0)/(eps*s0)))
        assert H2 == K or size(H2) >= (1+eps/2)*s0; H = H2; st['stage'] += 1
print("trials passed:", st); print("Lemma 1: smallest gain / (theta |G|) = %.4f (claimed 1/16 = 0.0625); smallest |E'| / |G| = %.4f (claimed 1/4)" % (mingain, minE)); print("Proposition 4: largest stage / (eps |H_j|) = %.4f" % maxstage)
