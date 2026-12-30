# Curated by Paata Ivanisvili
# Dense F_p^3 model: classes C_c = h_c + (V_c u U_c), V_c={(s,cs,cs^2)}, U_c={(-t,ct,ct^2)}, h_c random in F_p^3.
# Question: how many representations r = lambda - lambda' use points of two DIFFERENT classes (all types A-A, B-B, A-B, B-A together)?
# If this is bounded, Theorem C of sheet N132 (clusters = classes, each class in Z_4) applies to the model.
import random, sys
from collections import Counter
def run(p, N, seed):
    rnd = random.Random(seed)
    cs = rnd.sample(range(1, p), N)
    cl = []
    for c in cs:
        h = tuple(rnd.randrange(p) for _ in range(3))
        A = [((h[0]+s) % p, (h[1]+c*s) % p, (h[2]+c*s*s) % p) for s in range(1, p)]
        B = [((h[0]-t) % p, (h[1]+c*t) % p, (h[2]+c*t*t) % p) for t in range(1, p)]
        cl.append((A, B))
    enc = lambda a, b: ((a[0]-b[0]) % p)*p*p + ((a[1]-b[1]) % p)*p + (a[2]-b[2]) % p
    cross = Counter(); inside_max = 0; RA = Counter(); RB = Counter(); pop = Counter(); crossAB = Counter()
    for i, (A, B) in enumerate(cl):
        ins = Counter()
        P = A + B
        for x in P:
            for y in P:
                if x != y: ins[enc(x, y)] += 1
        ins.pop(0, None)
        inside_max = max(inside_max, max(ins.values()))
        for a in A:
            for b in B: pop[enc(a, b)] += 1
            for a2 in A:
                if a != a2: RA[enc(a, a2)] += 1
        for b in B:
            for b2 in B:
                if b != b2: RB[enc(b, b2)] += 1
        for j, (A2, B2) in enumerate(cl):
            if i == j: continue
            for a in A:
                for a2 in A2: RA[enc(a, a2)] += 1
                for b in B2: crossAB[enc(a, b)] += 1
            for b in B:
                for b2 in B2: RB[enc(b, b2)] += 1
            for x in P:
                for y in A2 + B2:
                    r = enc(x, y)
                    if r: cross[r] += 1
    for q in (RA, RB): q.pop(0, None)
    K = [((x*p+y)*p + x*y % p) for x in range(1, p) for y in range(1, p)]
    popk = [pop[k] for k in K]
    acc = sum(crossAB[k] for k in K)
    return dict(p=p, N=N, R1=max(RA.values()), R2=max(RB.values()), inside=inside_max, cross=max(cross.values()),
                M_on_K_min=min(popk), accidental_partners_per_point=round(acc/(N*(p-1)), 2))
for p in (13, 31, 61, 101):
    for e in (0.30, 0.40, 0.50):
        N = max(2, round(p**e))
        for seed in (1, 2): print(run(p, N, seed), flush=True)
