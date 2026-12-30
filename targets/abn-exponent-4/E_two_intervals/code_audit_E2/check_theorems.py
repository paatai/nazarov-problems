# Curated by Paata Ivanisvili
# Own tests of Theorems 12, 15, 17 (and of the integral form) on random finite unions with exact values at finite t.  usage: check_theorems.py which number seed
import sys, math, numpy as np
from exact import delta, hull
from martin import Martin
which, num, seed = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); rng = np.random.default_rng(seed)
def build(l, g): I = []; y = 0; [I.append((y+(g[i-1] if i else 0), (y := y+(g[i-1] if i else 0)+l[i]))) for i in range(len(l))]; return I
def norm(l, m=1.0): l = np.array(l, float); return list(map(float, l*m/l.sum()))
sc = lambda I, c: [(a*c, b*c) for a, b in I]
L = lambda S, Q: math.log(1/delta(S, Q)); I1 = {}
def L0(T):
    if T not in I1: r = T**.5; I1[T] = L([(0, r)], [(0, r)])
    return I1[T]
if which == '12':
    worst = -9
    for it in range(num):
        n = rng.integers(2, 9); kap = float(np.exp(rng.uniform(-5, -1.7))); Q = build(norm(np.exp(rng.uniform(-3, 0, n))), norm(np.exp(rng.uniform(-3, 0, n-1)), kap)); k = rng.integers(1, 7); g = np.exp(rng.uniform(-7, .3, max(k-1, 1))); S = build(norm(np.exp(rng.uniform(-3, 0, k))), list(map(float, g))); T = float(rng.choice([6, 9, 12]))
        if hull(S) > 3: continue
        d = L(S, sc(Q, T))-L0(T)
        if d > worst: worst = d; W = (T, round(kap, 4), n, k, S)
    print(f'Theorem 12: {num} pairs, Sigma with 2 to 8 components, hull = (1+kappa)|Sigma|, kappa in [.007,.18]; S with 1 to 6 components: max of log 1/delta(S,Sigma) - log 1/delta(intervals) = {worst:.4f} at', W)
if which == '15':
    r1 = r2 = r3 = 0
    for it in range(num):
        N = rng.integers(2, 6); s = sorted(norm(np.exp(rng.uniform(-3.5, 0, N))), reverse=True); pos = list(rng.permutation(N)); lens = [s[j] for j in pos]; gaps = list(map(float, np.exp(rng.uniform(-4, 0, N-1)))); Q = build(lens, gaps); k = rng.integers(1, 5); S = build(norm(np.exp(rng.uniform(-3, 0, k))), list(map(float, np.exp(rng.uniform(-6, 0, max(k-1, 1))))))
        if hull(Q) > 2.6 or hull(S) > 2.6: continue
        sb = (s[0]+s[1])/2; place = {j: Q[i] for i, j in enumerate(pos)}; sg = s+[0.0]
        def gm(m): P = sorted(place[j] for j in range(m)); return min(P[i+1][0]-P[i][1] for i in range(m-1))
        g = {m: gm(m) for m in range(2, N+1)}; mS = Martin(S).max(); b1 = sum((sg[m-1]-sg[m])*(g[m]+sb)/(g[m]+sg[m]) for m in range(2, N+1))+2*(s[0]-s[1])*mS
        b2 = sum((g[m]+sb)*math.log((g[m]+sg[m-1])/(g[m]+sg[m])) for m in range(2, N+1) if sg[m-1] > sg[m])+2*(s[0]-s[1])*mS     # integral form, exact
        T1, T2 = 7., 12.; v1, v2 = L(S, sc(Q, T1)), L(S, sc(Q, T2)); sl = (v2-v1)/(math.pi*(T2-T1)); r1 = max(r1, v2/(math.pi*T2*b1)); q2 = v2/(math.pi*T2*b2)
        if q2 > r2: r2 = q2; W = (round(b2, 3), [round(x, 3) for x in s], pos, [round(x, 3) for x in gaps], S)
        r3 = max(r3, sl/min(b2, 9))
    print(f'Theorem 15: {num} pairs, N = 2..5, S with 1..4 components: max of log(1/delta)/(pi t 2A-bound) = {r1:.3f} for (15.1), {r2:.3f} for (15.2); max of slope/(15.2) between T=7 and 12 = {r3:.3f}; worst case', W)
if which == '17':
    r = 0; w0 = -9
    for it in range(num):
        P = rng.integers(2, 4); K = [build(norm([1, float(np.exp(rng.uniform(-2, 0)))], 1/P), [float(np.exp(rng.uniform(-4, -.7)))/P]) for _ in range(P)]; h = sorted((hull(k) for k in K), reverse=True); sb = (h[0]+h[1])/2; g = sb/(P-1)*float(rng.uniform(1, 1.3)); Q = []; y = 0
        for k in K: Q += [(a+y, b+y) for a, b in k]; y = Q[-1][1]+g
        k = rng.integers(1, 5); S = build(norm(np.exp(rng.uniform(-3, 0, k))), list(map(float, np.exp(rng.uniform(-6, 0, max(k-1, 1))))))
        if hull(S) > 2.5: continue
        T = 9.; v = L(S, sc(Q, T)); r = max(r, v/(math.pi*T*(1+sb/g)/P)); w0 = max(w0, v-L0(T))
    print(f'Theorem 17: {num} clusters of pairs (P = 2, 3), distances >= mean hull/(P-1): max of log(1/delta)/(pi t (1+s/g) max|K_i|) = {r:.3f}; max of log 1/delta - log 1/delta(intervals) = {w0:.3f}')
