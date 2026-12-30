# Curated by Paata Ivanisvili
# Theorem F(e), exact: general comb with atoms -> truncated comb (Lemma 1) -> finite comb of [B], Lemma 6, Steps 1-3, with t_0 < -L < t_1 and the
# classes C_j^1 in the family CC'_1 -> atoms put back (H'' = J'' = -oo on C_j' x C_j').  Test: the result satisfies (G1)-(G5); size of C_j' /\ A_j.
import random
from fractions import Fraction as Q
from atoms_exact import rand_general, truncate, errors, INF
def lemma6(L, st, J, t, d, N, must):
    n = len(L); H = [J[a][a] for a in range(n)]; pos = [Q(0)]
    for x in L: pos.append(pos[-1]+x)
    S = pos[-1]; h = S/N; k = len(t)-1; cls = []
    for j in range(k+1):
        seen = set(); C = []
        for a in range(n):
            if H[a] < t[j] and a not in seen: K = frozenset(b for b in range(n) if J[a][b] < t[j]); seen |= K; C.append(K)
        cls.append(C)
    assert cls[k] == [frozenset(range(n))] and not cls[0]
    m = lambda K: sum(L[a] for a in K); keep = [set() for _ in range(k+1)]; keep[k] = {cls[k][0]}
    for j in range(1, k):
        r = Q(0)
        for K in sorted(cls[j], key=m):
            if r+m(K) < d/k: r += m(K)
            else: keep[j].add(K)
    for a in must: keep[1].add(next(K for K in cls[1] if a in K))
    for j in range(1, k):
        for K in keep[j]: keep[j+1].add(next(K2 for K2 in cls[j+1] if K <= K2))
    typ = []
    for a in range(n):
        j = next(j for j in range(1, k+1) if any(a in K for K in keep[j])); typ.append((j, next(K for K in keep[j] if a in K)))
    Jt = lambda T, U: next(t[i] for i in range(max(T[0], U[0]), k+1) if any(T[1] <= K and U[1] <= K for K in keep[i]))
    T = [None]*N
    for c in range(N):
        me = {}
        for a in range(n):
            o = min((c+1)*h, pos[a+1])-max(c*h, pos[a])
            if o > 0: me[typ[a]] = me.get(typ[a], 0)+o
        b = max(me, key=lambda z: me[z]); T[c] = b if me[b] > (1-d)*h else None
    p = {}
    for a in range(n):
        b = st[a]
        for c in range(N):
            x0, x1 = max(c*h, pos[a]), min((c+1)*h, pos[a+1])
            if x0 >= x1 or T[c] != typ[a]: continue
            y1, y0 = pos[b]+pos[a+1]-x0, pos[b]+pos[a+1]-x1
            for e in range(int(y0/h), min(N-1, int(y1/h))+1):
                o = min(y1, (e+1)*h)-max(y0, e*h)
                if o > 0 and e != c and T[e] == T[c]: p[c, e] = p.get((c, e), 0)+o
    P = []
    for c in range(N):
        part = [e % N for e in range(c+1, c+N) if (c, e % N) in p]; rest = h
        for e in reversed(part): P.append((c, e, p[c, e])); rest -= p[c, e]
        if rest > 0: P += [(c, 'r1', rest/2), (c, 'r2', rest/2)]
    idx = {(c, e): i for i, (c, e, _) in enumerate(P)}
    st2 = [idx[e, c] if not isinstance(e, str) else idx[c, 'r2' if e == 'r1' else 'r1'] for c, e, _ in P]
    J2 = [[t[k] if T[c] is None or T[e] is None else Jt(T[c], T[e]) for e, _, _ in P] for c, _, _ in P]
    return P, st2, J2, T, h, [next(K for K in cls[1] if a in K) for a in must]
rng = random.Random(21); runs = bad = natoms = 0; worst = {}; collide = 0
for trial in range(400):
    L, st, at, J = rand_general(rng, rng.randint(1, 7)); atoms = sorted({x for x in at if x is not None})
    if not atoms: continue
    vals = sorted({x for r in J for x in r if x > INF}); low = vals[0] if vals else Q(0)
    for d, N in ((Q(1, 5), 12), (Q(1, 12), 40)):
        Lv = max(1/d, -low+1)+Q(1, 97); Kv = 1/d if not vals else max(1/d, vals[-1]+1)
        l2, s2, J2, P0 = truncate(L, st, at, J, Lv, Kv, rng); t = [-Lv-d/2, -Lv+d/3]; B = max(max(r) for r in J2)
        rest = sorted({x for r in J2 for x in r if x > -Lv})                       # further levels: only just above the values of J (others give nothing new)
        t += [x+d/7 for x in rest if x+d/7 > t[1]]; t = sorted(set(t)); t = t if t[-1] > B else t+[B+d/2]
        must = [next(i for i, (a, _, _) in enumerate(P0) if at[a] == j) for j in atoms]
        P, st3, J3, T, h, C1 = lemma6(l2, s2, J2, t, d, N, must)
        at3 = [None]*len(P)
        for j, K in zip(atoms, C1):
            for i, (c, e, _) in enumerate(P):
                if T[c] is not None and T[c] == (1, K): collide += at3[i] is not None; at3[i] = j
        J4 = [[INF if at3[a] is not None and at3[a] == at3[b] else J3[a][b] for b in range(len(P))] for a in range(len(P))]
        er = errors(st3, at3, J4); er |= {'G1x'} if any(at3[a] is None and at3[st3[a]] is not None for a in range(len(P))) else set()
        runs += 1; bad += bool(er); natoms += len(atoms)
        # measure of C_j' /\ A_j, summed over the atoms, relative to |S|
        x = [Q(0)]; [x.append(x[-1]+q[2]) for q in P]; y = [Q(0)]; [y.append(y[-1]+v) for v in L]; D = Q(0)
        for i in range(len(P)):
            for a in range(len(L)):
                o = min(x[i+1], y[a+1])-max(x[i], y[a])
                if o > 0 and at3[i] != at[a]: D += o
        worst.setdefault((str(d), N), []).append(float(D/x[-1]))
        if er: print("violation", trial, d, N, er)
print("runs", runs, "atoms", natoms, "violations of (G1)-(G5):", bad, "two atoms in one class:", collide)
for k, v in worst.items(): print("  d, N =", k, " mean / max share of S where the atoms differ: %.3f / %.3f" % (sum(v)/len(v), max(v)))
