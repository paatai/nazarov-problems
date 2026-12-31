# Curated by Paata Ivanisvili
# ASSEMBLY_3_B.md, Sections 3, 4: structural claims of Lemmas 3, 4, 5, tested on random multi-scale families (h = 1). The constants of the text are too small for a test; the claims used here hold for all theta < kappa < 1/2.
import math, random, collections
random.seed(4)
def cluster_family(L, depth):               # recursive: big members, and small structures inside the gaps between them
    out = []; x = 0.
    n = random.randint(2, 4)
    for i in range(n):
        l = L*random.uniform(.5, 2); out.append((x, x+l)); x += l
        if i < n-1:
            g = L*random.choice([.004, .01, .02, .05, .1, .3, 1.])*random.uniform(.6, 1.6)
            if depth > 0 and g > 6 and random.random() < .85:
                sub = cluster_family(max(.2, g*random.choice([.05, .1, .2])), depth-1); w = sub[-1][1]
                if w+2 < g: s = (g-w)*random.uniform(.2, .8); s = min(max(s, 1), g-w-1); out += [(x+s+a, x+s+b) for a, b in sub]
            x += max(g, 1.)
    return out
def fix(F):                                  # mutual distances >= 1
    F = sorted(F); G = [F[0]]; sh = 0
    for a, b in F[1:]:
        a += sh; b += sh
        if a < G[-1][1]+1: d = G[-1][1]+1-a; sh += d; a += d; b += d
        G.append((a, b))
    return G
def fill(F, s, t, gaps=None):                # fill every gap <= t s between neighbours among the members of length >= s
    out = []; last = None
    for a, b in F:
        if b-a >= s:
            if last is not None and a-out[last][1] <= t*s:
                if gaps is not None: gaps.append((out[last][1], a))
                out[last] = (out[last][0], b); del out[last+1:]; continue
            out.append((a, b)); last = len(out)-1
        else: out.append((a, b))
    return out
tot = lambda F: sum(b-a for a, b in F)
sep = nested = pairs = 0; bad3 = mono = 0; ratio = 0
for it in range(12000):
    F = fix(cluster_family(random.choice([200., 2000., 20000.]), 3)); K1 = 4; th = .4; n1 = random.randint(3, 8); j0 = random.randint(1, 5); fam = [F]*(K1+1); allg = []; Fi = [0.]*(K1+1)
    for j in range(j0, j0+n1):
        s = 2.**j; X = []
        for i in range(K1+1):
            g = []; fam[i] = fill(fam[i], s, th/2**i, g); Fi[i] += sum(b-a for a, b in g)
            for G in g: X.append((i, int(math.floor(math.log2(th/2**i*s/(G[1]-G[0])))), G)); allg.append(G)
        for i, p, G in X:
            for i2, p2, H in X:
                if p2 == p and (i2 <= i-p-1 or (i2 == i and H != G)):
                    pairs += 1; d = max(H[0]-G[1], G[0]-H[1])
                    if d < s*(1-1e-12): bad3 += 1
        for i in range(K1):
            for a, b in fam[i+1]:
                if not any(c <= a+1e-9 and b <= d+1e-9 for c, d in fam[i]): mono += 1
    st = list(set(allg))
    for u in range(len(st)):
        for v in range(u):
            G, H = st[u], st[v]
            if min(G[1], H[1]) > max(G[0], H[0])+1e-9: nested += 1
    ratio = max(ratio, sum(Fi[i]/(th/2**i) for i in range(K1+1))/(n1*tot(F)))
print(f'Lemma 3: {pairs} pairs of gaps in the same class: distance < s in {bad3} cases; monotonicity violated in {mono} cases; pairs of filled gaps that are neither equal nor disjoint: {nested} (the text says: none); largest sum F_i/t_i/(n_1 A) = {ratio:.3f}')
viol4 = viol5 = violc = viold = 0; nK = 0; worst4 = 0; runs2 = 0
for it in range(12000):
    F0 = fix(cluster_family(random.choice([300., 3000., 30000., 300000., 3e6]), 6)); kap = random.choice([.02, .05, .1]); K1 = 1; theta = kap/2; n1 = 9; A = tot(F0)+len(F0); N = A; J = math.ceil(2*math.log2(N)); tm = {}; groups = collections.defaultdict(float); AJ = 0; finals = []
    choice = {}
    for k, (a0, b0) in enumerate(F0):
        if b0-a0 > 20: continue
        nK += 1; F = F0; sig = []; tk = []
        for j in range(1, J+1):
            m = (j-1)//n1; key = (m, tuple(sig[:m*n1]))
            if key not in choice: choice[key] = theta/2**random.randint(0, K1)
            t = choice[key]; tk.append(t); s = 2.**j
            if j <= 4: sig.append(0); continue
            lf = max([b for a, b in F if b-a >= s and b <= a0+1e-9], default=-math.inf); rt = min([a for a, b in F if b-a >= s and a >= b0-1e-9], default=math.inf)
            if rt-lf < kap*s: sig.append(0)
            else: sig.append(1); F = fill(F, s, t)
        if not any(abs(a-a0) < 1e-9 and abs(b-b0) < 1e-9 for a, b in F): viold += 1
        AJ = max(AJ, tot(F)); groups[tuple(sig)] += b0-a0+1
        # Lemma 5: gamma_k
        beta = max(b-a for a, b in F); n = max(1, min(J, int(math.floor(math.log2(beta))))); b = [1.]
        for j in range(1, n+1): b.append(max(1., tk[j-1]*2.**j) if sig[j-1] else b[-1])
        gam = [max(b[:j+1]) for j in range(n+1)]
        for j in range(1, n+1):
            big = [I for I in F if I[1]-I[0] >= 2.**j]
            if any(big[q+1][0]-big[q][1] < gam[j]*(1-1e-12) for q in range(len(big)-1)): viol5 += 1
        T = [1.]+[gam[j]/2.**j for j in range(1, n+1)]
        R = []; j = 1
        while j <= J:
            if sig[j-1] == 0:
                e = j
                while e < J and sig[e] == 0: e += 1
                R.append((j, e-j+1)); j = e+1
            else: j += 1
        if len(R) > 2: runs2 += 1
        for j in range(1, n+1):
            m = (j-1)//n1
            if sig[j-1] and j <= (m+1)*n1-4*K1 and not any(a > j and a-j <= 4*K1+4+3*l for a, l in R):
                if min(2**((i-j)/4)*T[i] for i in range(j, n+1)) < tk[j-1]*(1-1e-12): violc += 1
    for sg, L in groups.items():
        s5 = sg[4:]; m = s5.count(0); r = sum(1 for q in range(len(s5)) if s5[q] == 0 and (q == 0 or s5[q-1] == 1))
        if r: b = AJ*(4*kap)**r*2.**(-m); worst4 = max(worst4, L/b); viol4 += L > b*(1+1e-9)
print(f'Lemmas 4, 5: {nK} clusters K, {runs2} with more than one bad run besides the first levels: K swallowed or joined {viold}; total length of a class sigma > A_J (4 kappa)^r 2^-m: {viol4} (largest quotient {worst4:.3f}); distance < gamma_k: {viol5}; clean level with t~_k < t_m: {violc}')
