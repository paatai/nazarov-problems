"""Hostile audit A of part 2 (N203): models M and M'.
(1) c(S) of a configuration is computed twice: by the recursion with functions of the shift (A(y), B(y)), and by brute force over all shifts.
(2) My strengthening (report, Section 5): for arbitrary nonzero patterns, with n_j = M_j + N_j and m_j = max(max_h |g_1|, max_{h,D>=1} |g_2|)
    computed for Bin(n_j, 1/2), the greedy choice "one child or two congruent children" gives b_j with |b_j| >= b_{j-1}^2 m_j / 4 and a set S of
    at most 2^b leaves with |c(S)| = 2|b_b|.  Checked exactly for random patterns, shift sizes and depths b <= 4 (no smallness assumption).
(3) the telescoping estimates of the corollaries for random lengths S_j >= S_{j-1}^2.
Exact rational arithmetic in (1) and (2).  Evidence only."""
import random, itertools, math
from fractions import Fraction as Fr
from math import comb
rnd = random.Random(12)
binl = lambda N: [Fr(comb(N, v), 2**N) for v in range(N+1)]
class Level:
    def __init__(s, sg, M, N): s.sg, s.M, s.N, s.L = sg, M, N, len(sg)
    def sig(s, z): return s.sg[z] if 0 <= z < s.L else 0
def g(lv, n):                                             # g1(x), g2(x,D) for Bin(n,1/2)
    ph = binl(n)
    g1 = {x: sum((ph[v]*lv.sig(x-v) for v in range(n+1)), Fr(0)) for x in range(-lv.L, n+2*lv.L)}
    g2 = {(x, D): sum((ph[v]*(lv.sig(x-v)*abs(lv.sig(x+D-v))+abs(lv.sig(x-v))*lv.sig(x+D-v)) for v in range(n+1)), Fr(0)) for D in range(1, lv.L) for x in range(-lv.L, n+lv.L)}
    return g1, g2
# a configuration is None (leaf) or a list of (label x, configuration); labels are measured so that xi = x - (V+H) (window shifts dropped)
def AB(conf, j, lev):                                     # functions A(y), B(y) of the own shift y = v+h of a vertex of level j
    if j == 0: return lambda y: (Fr(1, 2), Fr(-1, 2))
    lv = lev[j]; sub = [(x, AB(c, j-1, lev)) for x, c in conf]
    if j == 1: E = {(): None}
    memo = {}
    if j >= 2:
        low = lev[j-1]; pv, ph = binl(low.M), binl(low.N)
        inner = [[tuple(sum((ph[h]*f(v+h)[i] for h in range(low.N+1)), Fr(0)) for i in (0, 1)) for v in range(low.M+1)] for _, f in sub]
    def F(y):
        if y in memo: return memo[y]
        vals = []
        for t in (1, -1):
            ty = [1-abs(lv.sig(x-y))+lv.sig(x-y)*t for x, _ in sub]
            if j == 1: r = Fr(1); 
            if j == 1:
                for u in ty: r *= Fr(1-u, 2)
            else: r = sum((pv[v]*math.prod((inner[i][v][0]+inner[i][v][1]*ty[i] for i in range(len(sub))), start=Fr(1)) for v in range(low.M+1)), Fr(0))
            vals.append(r)
        memo[y] = ((vals[0]+vals[1])/2, (vals[0]-vals[1])/2); return memo[y]
    return F
def c_rec(conf, b, lev): f = AB(conf, b, lev); ph = binl(lev[b].N); return 2*sum((ph[y]*f(y)[1] for y in range(lev[b].N+1)), Fr(0))
def brute(conf, b, lev):                                  # direct expectation over all V's and H's
    def prob(conf, j, t, y):                               # E prod n_v given type and own shift, enumerating offsets explicitly
        if j == 0: return Fr(1-t, 2)
        lv = lev[j]
        ty = [1-abs(lv.sig(x-y))+lv.sig(x-y)*t for x, _ in conf]
        if j == 1: return math.prod((Fr(1-u, 2) for u in ty), start=Fr(1))
        low = lev[j-1]; r = Fr(0)
        for v, pv in enumerate(binl(low.M)):
            for hs in itertools.product(range(low.N+1), repeat=len(conf)):
                w = pv*math.prod((Fr(comb(low.N, h), 2**low.N) for h in hs), start=Fr(1))
                r += w*math.prod((prob(c, j-1, ty[i], v+hs[i]) for i, (x, c) in enumerate(conf)), start=Fr(1))
        return r
    return sum((p*(prob(conf, b, 1, y)-prob(conf, b, -1, y)) for y, p in enumerate(binl(lev[b].N))), Fr(0))
def pat():
    L = rnd.randint(1, 5)
    while True:
        s = [rnd.choice((-1, 0, 1)) for _ in range(L)]
        if any(s): return s
nt = nz = 0
for _ in range(300):                                       # (1)
    b = rnd.choice((1, 2, 2, 3)); lev = [None]+[Level(pat(), rnd.randint(0, 2) if j < b else 0, rnd.randint(1, 2 if b == 3 else 3)) for j in range(1, b+1)]
    def rc(j): return None if j == 0 else [(x, rc(j-1)) for x in sorted(rnd.sample(range(-1, 6), rnd.randint(1, 2)))]
    c = rc(b); v = brute(c, b, lev); assert c_rec(c, b, lev) == v; nt += 1; nz += v != 0
print(f'(1) recursion = brute force in {nt} random cases (exact), {nz} of them with c(S) != 0')
worst = Fr(10**9); one = two = 0; cases = 0
for _ in range(400):                                      # (2)
    b = rnd.randint(1, 4); lev = [None]
    for j in range(1, b+1): lev.append(Level(pat(), 0 if j == b else rnd.choice((0, 1, 3, 8, 15)), rnd.randint(1, 10)))
    conf = None; bj = Fr(-1, 2); kap = Fr(1, 4); leaves = 1; bound = Fr(1, 2)
    for j in range(1, b+1):
        lv = lev[j]; n = lv.M+lv.N; g1, g2 = g(lv, n); x1 = max(g1, key=lambda x: abs(g1[x])); al = abs(g1[x1])
        x2 = max(g2, key=lambda k: abs(g2[k])) if g2 else None; m = max(al, abs(g2[x2]) if g2 else 0); assert m > 0
        # kap = E B(Y_c) B(Y_c') of the configuration of level j-1 for siblings
        if al*al*16 >= kap*m*m: conf = [(x1, conf)]; one += 1            # case 1: alpha >= sqrt(kappa) m / 4
        else: conf = [(x2[0], conf), (x2[0]+x2[1], conf)]; leaves *= 2; two += 1
        f = AB(conf, j, lev); law = [Fr(0)]*(n+1)
        for v, pv in enumerate(binl(lv.M)):
            for h, ph in enumerate(binl(lv.N)): law[v+h] += pv*ph
        new = sum((law[y]*f(y)[1] for y in range(n+1)), Fr(0))
        kap = sum((pv*sum((ph*f(v+h)[1] for h, ph in enumerate(binl(lv.N))), Fr(0))**2 for v, pv in enumerate(binl(lv.M))), Fr(0))
        assert kap >= new*new and abs(new) >= bj*bj*m/4, (j, float(new), float(bj), float(m))
        worst = min(worst, abs(new)/(bj*bj*m)); bj = new; bound = bound*bound*m/4
    assert leaves <= 2**b and abs(c_rec(conf, b, lev)) == 2*abs(bj) >= 2*bound; cases += 1
print(f'(2) |b_j| >= b_(j-1)^2 m_j/4 in all {cases} random models of depth <= 4 (one child {one}, two children {two} times); smallest |b_j|/(b_(j-1)^2 m_j) = {float(worst):.3f}')
# (2') the same with floating point, patterns with vanishing moments and larger shifts, so that both cases occur
import numpy as np
from scipy.special import gammaln
def bl(N): v = np.arange(N+1.); return np.exp(gammaln(N+1)-gammaln(v+1)-gammaln(N-v+1)-N*np.log(2))
TM = lambda k: [1] if k == 0 else TM(k-1)+[-z for z in TM(k-1)]
def poly(*L):                                             # products of (1 - z^a), if the coefficients stay in {-1,0,1}
    p = np.array([1.])
    for a in L: q = np.zeros(a+1); q[0] = 1; q[a] = -1; p = np.convolve(p, q)
    return p
PAT = [np.array(TM(k), float) for k in (1, 2, 3, 4)]+[p for L in itertools.product(range(1, 9), repeat=2) for p in [poly(*L)] if np.abs(p).max() <= 1]+[p for L in itertools.product(range(1, 12), repeat=3) for p in [poly(*L)] if np.abs(p).max() <= 1]
one = two = 0; worst = 9e9; hist = {}
for trial in range(3000):
    b = rnd.randint(1, 5); B = None; bj = -.5; kap = .25; A1 = 0.; bound = .5; leaves = 1; seq = ''
    for j in range(1, b+1):
        sg = PAT[rnd.randrange(len(PAT))]*rnd.choice((1, -1)); L = len(sg); M = 0 if j == b else int(rnd.choice((0, 5, 40, 200, 1000, 5000))*rnd.uniform(.5, 1)); N = int(rnd.choice((5, 30, 200, 1500))*rnd.uniform(.5, 1))+1; n = M+N
        pn = bl(n); ch = np.abs(sg); g1 = np.convolve(sg, pn); al = np.abs(g1).max(); m2 = 0; bestD = None
        for D in range(1, L):
            G = np.zeros(L); G[:L-D] = ch[:L-D]*sg[D:]+sg[:L-D]*ch[D:]
            if G.any():
                g = np.convolve(G, pn); k = int(np.abs(g).argmax())
                if abs(g[k]) > m2: m2 = abs(g[k]); bestD = (k, D, G)
        m = max(al, m2); y = np.arange(n+1); val = lambda v, x: np.where((x-y >= 0) & (x-y < L), v[np.clip(x-y, 0, L-1)], 0.)
        if al >= np.sqrt(kap)*m/4: x = int(np.abs(g1).argmax()); By = bj*val(sg, x); F1 = None; one += 1; seq += '1'
        else:
            x, D, G = bestD; g1x = val(sg, x); g1d = val(sg, x+D); By = A1*(g1x+g1d)-kap*(val(ch, x)*g1d+val(ch, x+D)*g1x); two += 1; leaves *= 2; seq += '2'
        # A1 = E F(1;Y_c) B(Y_c') for the next level: F(1;y) is needed; keep the pair (F(1;y), F(-1;y))
        if al >= np.sqrt(kap)*m/4:
            tp = 1-val(ch, x)+val(sg, x); tm = 1-val(ch, x)-val(sg, x); mean = (EF1, EFm) if j > 1 else (0., 1.)
            Fp = np.where(tp > 0, mean[0], mean[1]); Fm = np.where(tm > 0, mean[0], mean[1])
        else:
            R = {(1, 1): E11, (1, -1): E1m, (-1, 1): E1m, (-1, -1): Emm} if j > 1 else {(1, 1): 0., (1, -1): 0., (-1, 1): 0., (-1, -1): 1.}
            def comb2(t):
                u = 1-val(ch, x)+val(sg, x)*t; w = 1-val(ch, x+D)+val(sg, x+D)*t; r = np.zeros(n+1)
                for (p_, q_), v in R.items(): r += np.where((u == p_) & (w == q_), v, 0.)
                return r
            Fp, Fm = comb2(1), comb2(-1)
        assert np.allclose((Fp-Fm)/2, By, atol=1e-13) and Fp.min() >= -1e-15 and Fp.max() <= 1+1e-12
        new = float((pn*By).sum()); pv, ph = bl(M), bl(N)
        iB = np.convolve(By, ph[::-1], 'valid'); iP = np.convolve(Fp, ph[::-1], 'valid'); iM = np.convolve(Fm, ph[::-1], 'valid')
        kn = float((pv*iB**2).sum()); A1 = float((pv*iP*iB).sum()); EF1, EFm = float((pn*Fp).sum()), float((pn*Fm).sum())
        E11, E1m, Emm = float((pv*iP*iP).sum()), float((pv*iP*iM).sum()), float((pv*iM*iM).sum())
        assert kn >= new*new*(1-1e-9)-1e-300 and abs(A1) <= np.sqrt(kn)*(1+1e-9) and abs(new) >= bj*bj*m/4*(1-1e-7), (trial, j, new, bj, m)
        worst = min(worst, abs(new)/(bj*bj*m)); bound = bound**2*m/4; bj, kap = new, kn
        if abs(bj) < 1e-60: break
    hist[seq] = hist.get(seq, 0)+1; assert abs(bj) >= bound*(1-1e-6) and leaves <= 2**b
print(f"(2') patterns with vanishing moments, shifts up to 6500, depth <= 5: one child {one}, two children {two} times; smallest |b_j|/(b_(j-1)^2 m_j) = {worst:.3f} (claim: >= 0.25)")
print("     sequences of choices that occurred:", ', '.join(sorted(hist, key=lambda z: (len(z), z))[:40]))
for _ in range(200000):                                   # (3)
    b = rnd.randint(1, 10); s = [rnd.uniform(0, 5)]
    for j in range(b): s.append(2*s[-1]+rnd.choice((0, 0, rnd.expovariate(1/(1+s[-1])))))
    A = sum(2**(b-j)*2*(s[j]-s[j-1]) for j in range(1, b+1)); assert A <= (b+1)*s[b]+1e-6*(1+s[b])
    B = sum(2**(b-j)*2*(s[j]-s[j-1]) for j in range(1, b))+s[b]-2*s[b-1]; assert B <= b*s[b]-2**b*s[0]+1e-6*(1+s[b])
print('(3) sum 2^(b-j) log n_j <= (b+1) log S_b, and <= b log S_b - 2^b log S_0 if n_b <= S_b/S_(b-1)^2: 200000 random sequences')
