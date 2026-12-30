# Curated by Paata Ivanisvili
# Own test of Section 25: universal bounds (B1) (all fillings), admissible pairs (P1), (P2), h(T), e(T); (25.2) with exact pointwise values for random and comb-like partners; pairs in which both sets satisfy (H').
import math, sys, itertools, numpy as np
from flint import arb, acb, acb_mat, ctx
from exact import nodes, hull, delta
from martin import Martin
from rfun import Rfun
rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 1); ctx.prec = 150
def bounds(Q, m=12):                                # B_j for the components of Q (list), in the order of Q; longest: B_2+(s1-s2)/2
    n = len(Q); l = [b-a for a, b in Q]
    if n == 1: return [l[0]/2], (l[0], 0.)
    o = sorted(range(n), key=lambda i: -l[i]); L = [l[i] for i in o]; D = L[0]-L[1]; lev = sorted(set(L[1:])); tot = lo = 0; val = {}
    for t in lev:
        E = sorted(Q[i] for i in range(n) if l[i] >= t-1e-13); g = min(E[i+1][0]-E[i][1] for i in range(len(E)-1)); e = np.linspace(lo, t, m+1)[:-1]; tot += sum(Rfun(D, L[1]-x, g+x, n=30) for x in e)*(t-lo)/m/2; val[t] = tot; lo = t
    out = [0]*n
    for k, i in enumerate(o): out[i] = val[L[k]] if k else val[L[1]]+D/2
    return out, (D, val[L[1]])
def universal(T):
    n = len(T); beta = [9.]*n; pairs = []
    for fill in itertools.product((0, 1), repeat=n-1):
        Q = []; idx = []
        for i, (a, b) in enumerate(T):
            if i and fill[i-1]: Q[-1] = (Q[-1][0], b); idx[-1].append(i)
            else: Q.append((a, b)); idx.append([i])
        v, p = bounds(Q); pairs.append(p)
        for q, I in zip(v, idx):
            for i in I: beta[i] = min(beta[i], q)
    for i in range(n):
        for j in range(i, n): pairs.append((T[j][1]-T[i][0], max([0.]+[beta[k] for k in range(n) if k < i or k > j])))
    return beta, pairs
def info(T): beta, P = universal(T); h = min((1-(1-2*b)/k, k, b) for k, b in P if k > 0); return dict(beta=beta, pairs=P, d=1-2*Martin(T).max(), h=h[0], arg=h[1:])
def point(S, Q, xs):                                # log sup|F(x)|, spec F in Q, int off S |F|^2 <= 1
    X, Y = nodes(S, hull(Q)), nodes(Q, hull(S)); n, m = len(X), len(Y); two = arb.pi()*2; K = acb_mat(n, m, [acb(0, -two*x*y).exp()*(u*v) for x, u in X for y, v in Y]); G = K.conjugate().transpose()*K
    A = acb_mat(m, m, [((acb(1) if i == j else acb(0))-G[i, j]).mid() for i in range(m) for j in range(m)]); k = acb_mat(m, len(xs), [(acb(0, two*arb(x)*y).exp()*v).mid() for y, v in Y for x in xs]); z = A.solve(k)
    return np.array([math.log(abs(float(sum((k[i, j].conjugate()*z[i, j] for i in range(m)), acb(0)).real)))/2 for j in range(len(xs))])
def rand(n, glo=-5, ghi=-.3, llo=-2.5): l = np.exp(rng.uniform(llo, 0, n)); l /= l.sum(); g = np.exp(rng.uniform(glo, ghi, max(n-1, 1))); I = []; y = 0; [I.append((float(y+(g[i-1] if i else 0)), float(y := y+(g[i-1] if i else 0)+l[i]))) for i in range(n)]; return I
if __name__ == '__main__':
    Tm = 10.; w1 = w2 = -99; cnt = 0; c = 0; best = -99; mism = 9
    for it in range(int(sys.argv[2])):
        T = rand(int(rng.integers(2, 5))); 
        if rng.random() < .4: k = int(rng.integers(2, 5)); rho = float(rng.uniform(1.1, 2.6)); P = [(i*rho/k, i*rho/k+1/k) for i in range(k)]
        else: P = rand(int(rng.integers(1, 5)))
        if hull(T)*hull(P) > 3.6: continue
        cnt += 1; I = info(T); J = info(P); sc = lambda A: [(a*Tm, b*Tm) for a, b in A]; tt = np.linspace(.06, .94, 7)
        ys = [float(a+(b-a)*s) for a, b in T for s in tt]; v = point(T, sc(P), ys); w1 = max(w1, (v-np.repeat(np.array(I['beta'])*math.pi*Tm, 7)).max())                      # universal bounds
        xs = [float(a+(b-a)*s) for a, b in P for s in tt]; v = point(P, sc(T), xs); M = Martin(P); u = np.concatenate([np.interp(xs[7*i:7*i+7], *M.at(i)) for i in range(len(P))])
        w2 = max(w2, max((v-math.pi*Tm*(k*u+b)).max() for k, b in I['pairs']))                                                                          # (25.2) for ALL pairs
        ok = I['d'] >= I['h'] and J['d'] >= J['h']; mism = min(mism, (I['d']-I['h']) if len(T) > 1 else 9)
        if ok: c += 1; D = delta(T, sc(P)); r = 10**.5; best = max(best, math.log(1/D)-26.96)
    print(f'{cnt} pairs, |T||T\'| = 10: max over y of log|F(y)| - pi T beta_i = {w1:.2f}; max over x and over all admissible pairs of log|F(x)| - pi T(kappa u(x)+beta) = {w2:.2f} (both must be O(log T) = 2.3)')
    print(f'pairs with (H\') for both sets: {c}; max of log 1/delta - (value of two intervals, about) = {best:.2f}; smallest d(T)-h(T) seen: {mism:.3f}')
