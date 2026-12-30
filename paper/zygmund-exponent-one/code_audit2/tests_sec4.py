# Curated by Paata Ivanisvili
# Attempts to refute Lemma 4.1 and Lemma 4.2 with small examples (minimal-norm solutions, reproducing kernels), 50-digit arithmetic.
import random, math
import mpmath as mp
mp.mp.dps = 50
random.seed(7)
def freqs(q, kind):
    if kind == 'spread': return [random.uniform(-3, 3) for _ in range(q)]
    if kind == 'cluster': c = random.uniform(-1, 1); return [c + 1e-3*random.random() for _ in range(q)]
    if kind == 'equal': c = random.uniform(-1, 1); return [c]*q            # one frequency with multiplicity q
    a = freqs(q - q//2, 'spread'); return a + freqs(q//2, 'cluster') if q > 1 else a
def rows(Om, idx, tau):
    # conditions sum_j a_j j^k e(j omega tau) = 0, 0 <= k < mult
    R = []; seen = {}
    for w in Om:
        k = seen.get(w, 0); seen[w] = k + 1
        R.append([mp.mpf(j)**k*mp.expjpi(2*mp.mpf(w)*tau*j) for j in idx])
    return R
def minnorm(Om, B, tau):
    q = len(Om); N = 4*q
    J = [j for j in range(min(B) - N + 1, max(B) + N) if j not in B and min(abs(j - i) for i in B) < N]
    R = rows(Om, [0] + J, tau)
    rhs = mp.matrix([-r[0] for r in R]); A = mp.matrix([[r[c + 1] for c in range(len(J))] for r in R])
    G = A*A.H
    y = mp.lu_solve(G, rhs); a = A.H*y
    return mp.fsum(abs(x)**2 for x in a)          # sum_{j != 0} |a_j|^2, minimal
worst0 = 0; worstb = -1e9
for t in range(40):
    q = random.randint(1, 5); Om = freqs(q, random.choice(['spread', 'cluster', 'equal', 'mix'])); tau = mp.mpf(random.uniform(.05, 1.5))
    try: v = minnorm(Om, {0}, tau); worst0 = max(worst0, float(v))
    except ZeroDivisionError: pass
for t in range(40):
    q = random.randint(1, 4); Om = freqs(q, random.choice(['spread', 'cluster', 'equal', 'mix'])); tau = mp.mpf(random.uniform(.05, 1.5))
    b = random.randint(2, 6); B = {0} | set(random.sample(range(-4, 9), b - 1))
    try: v = minnorm(Om, B, tau); worstb = max(worstb, float(mp.log(1 + v))/len(B))
    except ZeroDivisionError: pass
print('Lemma 4.1: B={0}: max of sum_{j!=0}|a_j|^2 =', worst0, '(claimed <= 4/9);  general B: max of log(sum|a_j|^2)/b =', worstb, '(claimed <= 20)')
# Lemma 4.2(a): max |P(x)|^2 / int_{x-d}^{x+d}|P|^2 = K(x,x), kernel of the space E(Omega) on [x-d,x+d]; also with an exceptional set (b)
def kern(Om, ivs, x):
    # basis y^k e(omega y); Gram matrix by Gauss-Legendre quadrature on the intervals ivs
    seen = {}; bas = []
    for w in Om: k = seen.get(w, 0); seen[w] = k + 1; bas.append((mp.mpf(w), k))
    pts = []
    for (l, r) in ivs:
        for (nd, wt) in GL: pts.append((l + (r - l)*(nd + 1)/2, wt*(r - l)/2))
    V = mp.matrix(len(pts), len(bas))
    for i, (y, w) in enumerate(pts):
        for j, (om, k) in enumerate(bas): V[i, j] = mp.sqrt(w)*(y - x)**k*mp.expjpi(2*om*(y - x))
    G = V.H*V; e = mp.matrix([1 if k == 0 else 0 for (_, k) in bas])
    return mp.re((e.H*mp.lu_solve(G.T, e))[0])
GL = [(mp.mpf(a), mp.mpf(b)) for a, b in mp.calculus.quadrature.GaussLegendre(mp.mp).calc_nodes(4, 200)]
wa = 0
for t in range(14):
    q = random.randint(1, 6); Om = freqs(q, random.choice(['spread', 'cluster', 'equal', 'mix'])); d = mp.mpf(random.choice([.3, 1, 2]))
    wa = max(wa, float(kern(Om, [(-d, d)], mp.mpf(0))*d/q))
print('Lemma 4.2(a): max of K(x,x) d/q =', wa, '(paper: 11; Borwein-Erdelyi 2006: 2)')
wb = -1e9
for t in range(14):
    q = random.randint(1, 5); Om = freqs(q, random.choice(['spread', 'cluster', 'equal', 'mix'])); s = mp.mpf(random.choice([.2, .5, 1])); L = mp.mpf(random.choice([.05, .2, .5]))
    # W=[-L,L], B=W: only the two intervals of length s next to W are used
    K = kern(Om, [(-L - s, -L), (L, L + s)], mp.mpf(0)); bound = mp.log(48*q/s) + 20 + 960*q*2*L/s
    wb = max(wb, float(mp.log(K) - bound))
print('Lemma 4.2(b), B=W: max of log K - log(bound) =', wb, '(must be <= 0)')
