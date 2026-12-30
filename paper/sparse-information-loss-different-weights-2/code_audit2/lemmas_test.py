# Curated by Paata Ivanisvili
# Attempts to refute Lemmas 3.1, 3.2, the combinatorial part of Lemma 3.3, Lemma 5.1 and the decay (5.2) with random dyadic data (n = 1).
# Intervals are (k, j) = [j 2^-k, (j+1) 2^-k); measures and functions are random cascades on 2^D leaves. Floating point.
import numpy as np, math
rng = np.random.default_rng(3); D = 11; th0 = (2+math.sqrt(2))/4
def cascade(rough):
    v = np.ones(1)
    for _ in range(D):
        a = np.exp(rng.normal(size=len(v))*rough); b = np.exp(rng.normal(size=len(v))*rough); s = (a+b)/2
        v = np.stack([v*a/s, v*b/s], 1).ravel()
    return v
def sums(x):                                   # sums over all dyadic intervals
    out = [x]
    for _ in range(D): out.append(out[-1].reshape(-1, 2).sum(1))
    return out[::-1]
def anc(R, k): return (k, R[1] >> (R[0]-k))
def family():                                  # random family: every interval with probability pr, root included
    pr = rng.choice([.15, .35, .7, 1.0]); return [(0, 0)]+[(k, j) for k in range(1, D+1) for j in np.nonzero(rng.random(2**k) < pr)[0]]
def stopping(S, av):                           # returns pi: S -> F, processing from large to small
    inS = set(S); pi = {}
    for R in sorted(S):
        P = None
        for k in range(R[0]-1, -1, -1):
            if anc(R, k) in inS: P = anc(R, k); break
        if P is None: pi[R] = R; continue
        F = pi[P]; pi[R] = R if (av[R] > 2*av[F] or av[R] < .5*av[F]) else F
    return pi
def leaves(R): w = 2**(D-R[0]); return slice(R[1]*w, (R[1]+1)*w)
worst = dict(L31=0, L32={}, L33a=0, L33b={}, L51=0, dec=0)
for trial in range(260):
    ro, rg = rng.uniform(.1, 1.6, 2); sig = cascade(ro); g = cascade(rg)**rng.choice([1, 2]); Ss, Gs = sums(sig), sums(sig*g); S = family()
    m = {R: Ss[R[0]][R[1]] for R in S}; av = {R: Gs[R[0]][R[1]]/m[R] for R in S}; pi = stopping(S, av); Fam = sorted(set(pi.values()))
    z = {F: math.floor(2*math.log2(av[F])) for F in Fam}
    for zz in set(z.values()):                 # Lemma 3.1 for Q = root and one random Q
        for Q in ((0, 0), Fam[rng.integers(len(Fam))]):
            n = np.zeros(2**D, int)
            for F in Fam:
                if z[F] == zz and F[0] >= Q[0] and anc(F, Q[0]) == Q: n[leaves(F)] += 1
            V = sig[n > 0].sum()
            for j in range(1, n.max()+1 if n.max() else 1): worst['L31'] = max(worst['L31'], sig[n > j].sum()/(th0**j*V))
    # an i-spread family: disjoint cubes with the same pi; then a random subfamily X
    R_, used = [], {}
    for R in (S if rng.random() < .5 else [S[i] for i in rng.permutation(len(S))]):
        F = pi[R]; L = used.setdefault(F, [])
        if all(not (anc(R, min(R[0], T[0])) == anc(T, min(R[0], T[0]))) for T in L): L.append(R); R_.append(R)
    X = [R for R in R_ if rng.random() < rng.choice([.3, 1.0])] or R_
    for q in (2.5, 4, 8):
        f = np.zeros(2**D); 
        for R in X: f[leaves(R)] += av[pi[R]]**2
        lhs = ((f**(q/2))*sig).sum()**(1/q); rhs = sum(av[pi[R]]**q*m[R] for R in X)**(1/q); worst['L32'][q] = max(worst['L32'].get(q, 0), lhs/rhs)
    # Lemma 5.1: threshold Th = K_1^{C_5}
    Th = 2.0**rng.integers(1, 14); mx = {}
    for R in sorted(S): P = [mx[anc(R, k)] for k in range(R[0]) if anc(R, k) in mx]; mx[R] = max([av[R]]+P[-1:])
    sharp = [R for R in R_ if mx[R] <= Th*av[R]]; pack = {}
    for R in sharp:
        for k in range(R[0]+1): pack[anc(R, k)] = pack.get(anc(R, k), 0)+m[R]
    worst['L51'] = max(worst['L51'], max((v/Ss[Q[0]][Q[1]] for Q, v in pack.items()), default=0)/(1+math.log2(Th)))
    # Lemma 3.3(a): disjoint sets H_R, t, D, U_D
    cov = np.zeros(2**D, bool); own = {}
    for R in sorted(S, reverse=True): a = np.zeros(2**D, bool); a[leaves(R)] = True; own[R] = a & ~cov; cov |= a
    t = rng.choice([.02, .05, .1, .3]); Rt = [R for R in S if (sig*own[R]).sum() >= t*m[R]]; DD = math.ceil(2/t); byF = {}
    for R in Rt: byF.setdefault(pi[R], []).append(R)
    d = {R: sum(1 for T in L if T[0] < R[0] and anc(R, T[0]) == T) for L in byF.values() for R in L}
    for L in byF.values():
        for R in L:
            u = sum(m[T] for T in L if d[T] == d[R]+DD and T[0] > R[0] and anc(T, R[0]) == R); worst['L33a'] = max(worst['L33a'], u/m[R])
    for r in set(v % DD for v in d.values()):
        f = np.zeros(2**D)
        for R in Rt:
            if d[R] % DD == r: f[leaves(R)] += av[pi[R]]**2
        for q in (2.5, 4, 8): worst['L33b'][q] = max(worst['L33b'].get(q, 0), ((f**(q/2))*sig).sum()**(1/q)/((g**q*sig).sum()**(1/q)))
    # decay (5.2) for Xi = geometric mean of three measures
    ms = [Ss, sums(cascade(rng.uniform(.1, 1.5))), sums(cascade(rng.uniform(.1, 1.5)))]; ex = rng.dirichlet(np.ones(3)); Xi = {R: math.prod(ms[i][R[0]][R[1]]**ex[i] for i in range(3)) for R in S}
    tot = {}
    for R in S:
        for k in range(R[0]+1):
            if anc(R, k) in Xi: tot[anc(R, k)] = tot.get(anc(R, k), 0)+Xi[R]
    Y = max(tot[R]/Xi[R] for R in S); G = math.ceil(2*Y); X = {R for R in S if rng.random() < .7} | {(0, 0)}
    for R0 in list(X)[:12]:
        lev = {}
        for R in X:
            if R[0] >= R0[0] and anc(R, R0[0]) == R0: h = sum(1 for k in range(R0[0], R[0]) if anc(R, k) in X); lev[h] = lev.get(h, 0)+Xi[R]
        for h, v in lev.items(): worst['dec'] = max(worst['dec'], v/(2.0**(-(h//G))*Xi[R0]))
print('Lemma 3.1: max sigma(n>j)/(theta_0^j sigma(V)) = %.3f (<= 1)' % worst['L31'])
print('Lemma 3.2: max LHS/RHS for q = 2.5, 4, 8:', {q: round(float(v), 3) for q, v in worst['L32'].items()}, '(bounded)')
print('Lemma 3.3(a): max sigma(U_D)/sigma(R) = %.3f (<= 1/2); max norm/||g||_q:' % worst['L33a'], {q: round(float(v), 3) for q, v in worst['L33b'].items()})
print('Lemma 5.1: max packing/(1+log2 threshold) = %.3f (bounded);  (5.2): max ratio = %.3f (<= 1)' % (worst['L51'], worst['dec']))
