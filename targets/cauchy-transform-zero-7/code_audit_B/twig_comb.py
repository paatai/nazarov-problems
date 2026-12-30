# Curated by Paata Ivanisvili
# Theorem F(c), combinatorial part, exact: insert three folded intervals into every atom of a random finite comb (random places in its intervals),
# H' = -L_j on them, J' = -L_j on A_j x A_j if one of the two points is in a twig.  Test (G1)-(G5).  Control: J' unchanged (= -oo) there.
import random
from fractions import Fraction as Q
from atoms_exact import rand_general, errors, INF
rng = random.Random(33); runs = bad = neg = 0
for trial in range(1500):
    L, st, at, J = rand_general(rng, rng.randint(1, 8)); n = len(L); atoms = sorted({x for x in at if x is not None})
    if not atoms: continue
    low = min([x for r in J for x in r if x > INF], default=Q(0)); lev = {j: low-Q(rng.randint(1, 50), 7) for j in atoms}
    cuts = {a: [(Q(0), L[a], None)] for a in range(n)}
    for j in atoms:
        mem = [a for a in range(n) if at[a] == j]
        for k in range(3):
            a = rng.choice(mem); i = rng.choice([i for i, p in enumerate(cuts[a]) if p[2] is None]); x, y, _ = cuts[a][i]; l = (y-x)/4; T = (j, k)
            cuts[a][i:i+1] = [(x, x+l, None), (x+l, x+l+l/2, T+(0,)), (x+l+l/2, x+2*l, T+(1,)), (x+2*l, y, None)]
    P = [(a, t) for a in range(n) for _, _, t in cuts[a]]; idx = {t: i for i, (a, t) in enumerate(P) if t}; first = {}
    for i, (a, t) in enumerate(P):
        if t is None: first[a] = i
    at2 = [None if t else at[a] for a, t in P]; st2 = [idx[t[0], t[1], 1-t[2]] if t else (first[st[a]] if at[a] is None else None) for a, t in P]
    def JJ(i, k, change=True):
        (a, s), (b, t) = P[i], P[k]
        if at[a] is not None and at[a] == at[b] and (s or t): return lev[at[a]] if change else (INF if (s or t) and i != k and not (s and t and s[:2] == t[:2]) else lev[at[a]])
        return J[a][b]
    N = len(P); e = errors(st2, at2, [[JJ(i, k) for k in range(N)] for i in range(N)]); runs += 1; bad += bool(e)
    neg += bool(errors(st2, at2, [[JJ(i, k, False) for k in range(N)] for i in range(N)]))
    if e and bad < 4: print(trial, e)
print("combs with twigs:", runs, "violations of (G1)-(G5):", bad, "| control:", neg)
