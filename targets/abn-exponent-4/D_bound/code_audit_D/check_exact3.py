# Curated by Paata Ivanisvili
# Three and four clusters (intervals or pairs of intervals), random S and combs: exact values at t = 12 (|S| = 1) against all parts of Theorem 1; the slope between t = 7 and t = 12 for the parts F_i.
import math, sys, time, numpy as np
from check_exact import *
rng = np.random.default_rng(int(sys.argv[1])); lim = float(sys.argv[2]); T = 12.; T0 = 7.; t0 = time.time(); pT = math.pi*T
w = dict(a=-99., b=-99., eta=-99., c=-99., d=-99., slope=0., cor=-99.); q = dict(parts=0., eta=0., slope=0.); cnt = 0; W = None
def cluster(h):                                     # an interval of length h, or a pair with hull h
    if rng.random() < .55: return [(0., h)]
    u = float(rng.uniform(.03, .35))*h; p = float(rng.uniform(.1, .9))*(h-u); return [(0., p), (p+u, h)]
while time.time()-t0 < lim:
    P = int(rng.integers(3, 5)); h1 = float(rng.uniform(.35, .8)); hs = [h1]+[h1*float(np.exp(rng.uniform(-2.8, 0))) for _ in range(P-1)]; Cl = [cluster(h) for h in hs]; o = list(rng.permutation(P)); y = 0.; pos = {}
    for i in o: pos[i] = [(a+y, b+y) for a, b in Cl[i]]; y = pos[i][-1][1]+float(np.exp(rng.uniform(-3.2, -.5)))
    C = [pos[i] for i in range(P)]; n = int(rng.integers(1, 5)); S = [(0., 1.)] if n == 1 else mk(np.ones(n), np.full(n-1, float(rng.uniform(.1, 1.2))/n)) if rng.random() < .4 else mk(np.exp(rng.uniform(-1.5, 0, n)), np.exp(rng.uniform(-3, -.2, n-1)))
    if span([k for c in C for k in c])*S[-1][1] > 4.5: continue
    A = partA(C); M = levels(C)[2]; tg = np.linspace(0, M, 25); Bt = [partB(C, float(t)) for t in tg]; Bm = min(Bt); ub = [min(a, Bm) for a in A]; Dl = hul(C[0])[1]-hul(C[0])[0]-M; c2 = cor2(C)[0]; fD = factorD(C)
    Ks = [[(a*T, b*T) for a, b in K] for K in C]; xs = grid(S, 5, 1); nS = 5*len(S); r = values(S, Ks, xs, [({i}, range(len(xs))) for i in range(1, P)]+[(None, range(nS))]); v = [max(d.values()) for d in r[:-1]]; v0 = parts(S, C, T0, 5)
    for i in range(P-1):
        e = v[i]-pT*ub[i]; w['a'] = max(w['a'], v[i]-pT*A[i]); w['b'] = max(w['b'], v[i]-pT*Bm); w['cor'] = max(w['cor'], v[i]-pT*c2); sl = (v[i]-v0[i])/(math.pi*(T-T0)); q['parts'] = max(q['parts'], v[i]/(pT*ub[i])); q['slope'] = max(q['slope'], sl/ub[i])
    u = np.concatenate([np.interp(xs[5*j:5*j+5], *Martin(S).at(j)) for j in range(len(S))]); F = np.array([r[-1][p] for p in range(nS)]); w['c'] = max(w['c'], (F-pT*(Dl*u+Bm)).max())
    al = sorted([k for c in C for k in c]); es = [(i, float(a+(b-a)*s)) for i, K in enumerate(C) for a, b in K for s in (.12, .5, .88)]; z = values([(a*T, b*T) for a, b in al], [S], [e for i, e in es] and [e*T for i, e in es], [(None, range(len(es)))])[0]
    for p, (i, e) in enumerate(es):
        if i: w['eta'] = max(w['eta'], z[p]-pT*ub[i-1]); q['eta'] = max(q['eta'], z[p]/(pT*ub[i-1]))
        w['d'] = max(w['d'], z[p]-pT*.5*sum(b-a for a, b in C[i])*fD)
    cnt += 1
print(f'{cnt} pairs (P = 3, 4 clusters, S with 1 to 4 components), t = 12. Largest excess over pi t*bound (must be O(log t) = 2.5):')
print(f"  parts F_i: (a) {w['a']:.2f}, (b) with the best tau_* {w['b']:.2f}, Corollary 2 {w['cor']:.2f}; A_eta on K_i, i >= 2: {w['eta']:.2f}; (c) admissible pair (h1-M, beta): {w['c']:.2f}; (d): {w['d']:.2f}")
print(f"  largest quotients value/bound: parts {q['parts']:.3f}, A_eta {q['eta']:.3f}, slope between t = 7 and 12: {q['slope']:.3f}")
