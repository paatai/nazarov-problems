"""Section 5 on finite models: Omega has W points, E_omega is a union of cells of length 1/M.
delta(omega,x) is computed exactly (the function s -> |(x,x+s) \\ E_omega| - c0 s is piecewise linear), then delta_*, E_1, E_2, U.
Checked: the measures of E_1, E_2; |J_x \\ E| = c0 |J_x|; J_x inside U; mu(U) >= (1+c0/10) mu(E); the case delta_* = 1;
the set T of Lemma 5.1 (measure >= 3/8 tau) and the pigeonhole bound for E'.  Evidence only."""
import math
import numpy as np
rng = np.random.default_rng(4)
c0 = 1/128

def delta_exact(cells, x):
    """sup{d in (0,1]: |(x,x+s) minus E| <= c0 s for all s <= d}; x in [0,1) in the interior of a cell of E"""
    M = len(cells); i0 = int(x*M); pos = x; miss = 0.0
    for r in range(M+1):
        i = (i0+r) % M; end = (i0+r+1)/M if r < M else x+1
        end = min(end, x+1)
        if not cells[i]:
            # at position p in this gap: miss + (p-pos) <= c0 (p-x)  first violated at p with equality
            p = (c0*x-pos+miss)/(c0-1)                       # miss+p-pos = c0(p-x)
            if p < end: return max(p, pos)-x
            miss += end-pos
        pos = end
        if pos >= x+1: break
    return 1.0

def U_mask(cells, dstar, K):
    """cells of the K-times finer grid that are covered by arcs J with grid endpoints, |J| <= dstar/2, density > 1/2 (a lower bound for U)"""
    M = len(cells); f = np.repeat(cells, K); n = M*K; w = int(math.floor(dstar/2*n+1e-12))
    F = np.concatenate([[0], np.cumsum(np.tile(f, 2)*2-1)])
    cov = np.zeros(2*n+1, dtype=int)
    for u in range(n):
        seg = F[u+1:u+w+1]
        good = np.nonzero(seg > F[u])[0]
        if len(good): v = u+1+good[-1]; cov[u] += 1; cov[v] -= 1
    c = np.cumsum(cov)[:2*n] > 0
    return c[:n] | c[n:]

def random_set(W, M):
    E = np.zeros((W, M), bool)
    for w in range(W):
        kind = rng.integers(0, 4)
        if kind == 0: E[w] = rng.random(M) < rng.uniform(.05, 1)
        elif kind == 1:                                      # long runs, short gaps of several sizes
            i = 0
            while i < M:
                run = int(rng.geometric(1/rng.choice([5, 60, 300]))); gap = int(rng.geometric(.6)); E[w, i:i+run] = True; i += run+gap
        elif kind == 2: a = rng.integers(0, M); l = int(M*rng.uniform(.02, .9)); E[w, np.arange(a, a+l) % M] = True
        else: E[w] = True; E[w, rng.integers(0, M, int(rng.integers(0, 4)))] = False
        if rng.random() < .3: E[w] = False
    return E
stat = dict(models=0, one=0, viol=0); gain = np.inf; relU = np.inf
for trial in range(150):
    W, M = int(rng.integers(2, 7)), int(rng.choice([128, 256, 512])); E = random_set(W, M)
    if not E.any(): continue
    stat['models'] += 1; mu = E.mean(); pts = []
    for w in range(W):
        for i in np.nonzero(E[w])[0]:
            x = (i+rng.random())/M; pts.append((w, x, delta_exact(E[w], x)))     # one random point per cell of E: equal weights
    d = np.array([p[2] for p in pts]); srt = np.sort(d)[::-1]
    dstar = srt[int(math.ceil(len(d)/2))-1]                   # sup{delta: #{d >= delta} >= half}
    if (d >= dstar).sum() < len(d)/2 or (dstar < 1 and (d <= dstar).sum() < len(d)/2): stat['viol'] += 1
    if dstar >= 1:
        stat['one'] += 1
        if (E.mean(1) >= 1-c0).mean() < mu/2-1e-12: stat['viol'] += 1
        continue
    # exact identity |J_x \ E| = c0 |J_x| for x in E_2
    for (w, x, dl) in [pts[j] for j in rng.integers(0, len(pts), 30)]:
        if dl > dstar or dl >= 1: continue
        n0 = 4000; s = x+dl*(np.arange(n0)+.5)/n0; miss = 1-E[w][(np.floor(s*M).astype(int)) % M].mean()
        if abs(miss-c0) > 2/n0+1e-9: stat['viol'] += 1
    if dstar*M >= 6:                                          # U is resolved by the grid only if delta_* is a few cells long
        K = max(1, int(math.ceil(24/(dstar*M))))
        U = np.array([U_mask(E[w], dstar, K) for w in range(W)]); g = U.mean()/mu; relU = min(relU, (g-1)/c0)
        if not U[np.repeat(E, K, axis=1)].all(): stat['viol'] += 1
        if g < 1+c0/10: stat['viol'] += 1
        gain = min(gain, g)
print("scale and covering:", stat, "; smallest mu(U)/mu(E) = %.5f, i.e. gain >= %.3f c0 (paper: 0.1 c0)" % (gain, relU))

# Lemma 5.1: the set T and the pigeonhole step, n small, one-dimensional E
viol = 0; least = 1; cnt = 0
for trial in range(300):
    M = 4096; n = int(rng.integers(5, 13)); cells = np.ones(M, bool)
    for _ in range(int(rng.integers(1, 30))): a = rng.integers(0, M); cells[np.arange(a, a+int(rng.integers(1, 3))) % M] = False
    delta = 10**rng.uniform(-2, 0); xs = (rng.integers(0, M, 1500)+rng.random(1500))/M; xs = xs[cells[(xs*M).astype(int)]]
    dx = np.array([delta_exact(cells, x) for x in xs]); X1 = xs[dx >= delta]
    if len(X1) < len(xs)/2 or len(X1) == 0: continue
    cnt += 1; tau = delta/n; ts = tau/2+tau/2*(np.arange(200)+.5)/200
    N = np.array([sum((~cells[(np.floor((X1+k*t)*M).astype(int)) % M]).astype(int) for k in range(n+1)) for t in ts])
    good = N.mean(1) <= 8*c0*n; least = min(least, good.mean()/2)          # |T|/tau
    if good.mean()/2 < 3/8-.02: viol += 1
    for i in np.nonzero(good)[0][:20]:
        if (N[i] <= 16*c0*n).mean() < .5: viol += 1
print("Lemma 5.1: models %d, violations %d, smallest |T|/tau = %.3f (paper: 3/8)" % (cnt, viol, least))
h = lambda p: p*math.log(math.e/p)
ok = all(sum(math.comb(N, i) for i in range(int(math.floor(p*N+1e-12))+1)) <= math.exp(h(p)*N)*(1+1e-12) for N in range(1, 120) for p in np.linspace(.005, 1, 60))
print("subset count sum_{i<=pN} C(N,i) <= e^{h(p)N} for N<120:", ok)
D = np.array([1, 1.5, 2, 5, 64, 1000.]); okn = True
for dd in D:
    for L in np.concatenate([[math.log(2)], np.linspace(.7, 60, 300)]):
        n = math.ceil(2*dd*(L+math.log(4))); okn &= n >= 5 and L <= n/2 and dd*(L+math.log(4))+(n+1)/8+1 < 7*(n+1)/8 and 4*(n+1)*math.exp((n+1)/8+n/2) < math.exp(3*n) if n < 200 else True
print("inequalities after (5.1) and in the proof of Lemma 5.1:", bool(okn))
