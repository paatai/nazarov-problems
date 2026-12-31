# Curated by Paata Ivanisvili
# Small numerical checks of the integrator for THEOREM_T7 and THEOREM_T8 (no proof uses them). Runs in less than one minute.
import itertools, math
import numpy as np
rng = np.random.default_rng(7)
# 1. T7(a): N_cube(g o pi) = 2^(m-1) (N g) o pi, G = {0,1}^m, n factors
def t7a(n, m):
    G = 2**m; pts = list(itertools.product(range(G), repeat=n)); idx = {x: i for i, x in enumerate(pts)}
    g = rng.normal(size=len(pts)) + 1j*rng.normal(size=len(pts)); A = g.reshape((G,)*n)
    Ng = sum(A - A.mean(axis=i, keepdims=True) for i in range(n)).reshape(-1)
    M = G - 1; err = 0.
    for u in itertools.product((0, 1), repeat=n*M):
        def pi(v):
            x = [0]*n
            for i in range(n):
                for b in range(M):
                    if v[i*M+b]: x[i] ^= b+1
            return idx[tuple(x)]
        k = pi(u); s = 0
        for j in range(n*M):
            w = list(u); w[j] ^= 1; s += 0.5*(g[k] - g[pi(w)])
        err = max(err, abs(s - 2**(m-1)*Ng[k]))
    return err
print('1. T7(a), largest error:', max(t7a(1, 2), t7a(2, 2), t7a(1, 3)))
# 2. T7(d): von Neumann's rule, C = sum_j E x(I-E_j)x <= 1/(eps(1-eps)); Poisson: E x N x = 2 log 2 at mean log 2
def vonneumann(eps, K=12):
    q = eps**2 + (1-eps)**2; tot = 0.                       # pair k is read with probability q^(k-1)
    pr = {(a, b): (eps if a else 1-eps)*(eps if b else 1-eps) for a in (0, 1) for b in (0, 1)}
    x = lambda a, b: 1. if (a, b) == (1, 0) else (-1. if (a, b) == (0, 1) else 0.)   # value 0 = go on (mean of x afterwards is 0)
    for k in range(1, K*20):
        # E Var_j(x) for the two entries of the pair k; if the pair is equal, x is decided later: mean 0, second moment 1
        for pos in (0, 1):
            v = 0.
            for o in (0, 1):
                po = eps if o else 1-eps; vals = [x(*((c, o) if pos == 0 else (o, c))) for c in (0, 1)]; w = [1-eps, eps]
                eq = [1. if (c == o) else 0. for c in (0, 1)]
                # given the later pairs, x takes the value y = +-1 (prob. 1/2 each) when the pair is equal
                for y in (1., -1.):
                    z = [vals[c] if not eq[c] else y for c in (0, 1)]; mean = sum(w[c]*z[c] for c in (0, 1)); v += .5*po*sum(w[c]*(z[c]-mean)**2 for c in (0, 1))
            tot += q**(k-1)*v
    return tot
for e in (.5, .2, .05): C = vonneumann(e); print(f'2. eps = {e}: C = {C:.6f}, bound 1/(eps(1-eps)) = {1/(e*(1-e)):.6f}'); assert C <= 1/(e*(1-e)) + 1e-9
# the same sum in exact arithmetic, all outcomes of K pairs; if all K pairs are equal, x is an independent fair sign: the sum must be 2(1-q^K), so C = 2 for every eps
from fractions import Fraction as Fr
def exact(eps, K):
    n = 2*K; q = eps**2 + (1-eps)**2; tot = Fr(0)
    def x(z, y):
        for k in range(K):
            if z[2*k] != z[2*k+1]: return 1 if z[2*k] == 1 else -1
        return y
    for y in (1, -1):
        for z in itertools.product((0, 1), repeat=n):
            for j in range(n):
                if z[j]: continue                            # each pair of neighbours once
                o = math.prod((eps if z[i] else 1-eps) for i in range(n) if i != j); z1 = z[:j] + (1,) + z[j+1:]
                tot += Fr(1, 2)*o*eps*(1-eps)*(x(z1, y) - x(z, y))**2
    assert tot == 2*(1-q**K); return tot
print('   exact arithmetic, K = 1, ..., 4 pairs: sum = 2(1-q^K) for eps = 1/2, 1/5, 1/20, 3/7:', all(exact(e, K) >= 0 for e in (Fr(1, 2), Fr(1, 5), Fr(1, 20), Fr(3, 7)) for K in (1, 2, 3, 4)))
mu = math.log(2); f = lambda k: -1. if k == 0 else 1.; en = sum(math.exp(-mu)*mu**k/math.factorial(k)*f(k)*(mu*(f(k)-f(k+1)) + (k*(f(k)-f(k-1)) if k else 0)) for k in range(60)); print('   Poisson: E xNx =', en, ' 2 log 2 =', 2*mu)
# 3. T8(a), T8(b) and the inequality (4.3) on products of biased bits and of three-point spaces; smallest ratios (true exponent)/(claimed exponent)
def space(n, k):
    P = [rng.dirichlet(np.full(k, .3)) + 1e-4 for _ in range(n)]; P = [p/p.sum() for p in P]; W = P[0]
    for p in P[1:]: W = np.multiply.outer(W, p)
    return P, W
def E(A, i, P): return np.broadcast_to(np.tensordot(A, P[i], axes=([i], [0])).reshape([1 if j == i else A.shape[j] for j in range(A.ndim)]), A.shape)
def comps(A, P):
    c = {0: A}
    for i in range(A.ndim):
        n = {}
        for o, B in c.items(): m = E(B, i, P); n[o] = n.get(o, 0) + m; n[o+1] = n.get(o+1, 0) + B - m
        c = n
    return c
ra = rb = 1e9; r3 = 0
for _ in range(4000):
    n = int(rng.integers(1, 5)); k = int(rng.integers(2, 4)); d = int(rng.integers(1, n+1)); p = float(rng.uniform(2.05, 10)); P, W = space(n, k)
    A = rng.normal(size=(k,)*n)*np.exp(2*rng.normal(size=(k,)*n)) + (1j*rng.normal(size=(k,)*n) if rng.random() < .5 else 0); c = {o: B for o, B in comps(A, P).items() if o >= d}
    nor = lambda B: float((W*abs(B)**p).sum()**(1/p)); f0 = sum(c.values()); N0 = nor(f0); tp = math.pi*(p-2)/(2*math.sqrt(p-1))
    if N0 == 0: continue
    fl = lambda t: sum(math.exp(-o*t)*B for o, B in c.items())
    t = tp + float(rng.exponential(1)) + 1e-3; ra = min(ra, -math.log(nor(fl(t))/N0)/(d*(t-tp)))
    kk = math.ceil(math.log2(p)) - 1; t = float(np.exp(rng.uniform(-6, 0))); rb = min(rb, -math.log(nor(fl(t))/N0)/(d*t/(math.e**(kk+1)*(1+tp)**2*(2+math.log(1/t))**kk)))
    Nf = sum(o*B for o, B in c.items()); fp = abs(f0)**(p-2)*np.conj(f0); L = float((W*fp*(f0-fl(t))).sum().real); Q = float((W*fp*Nf).sum().real); r3 = max(r3, L/(p*p/(2*(p-1))*t*Q))
print(f'3. smallest quotient (true exponent)/(claimed exponent): T8(a) {ra:.3f}, T8(b) {rb:.3f} (claim: at least 1); (4.3): largest left/right {r3:.3f} (claim: at most 1)')
assert ra >= 1 and rb >= 1 and r3 <= 1
