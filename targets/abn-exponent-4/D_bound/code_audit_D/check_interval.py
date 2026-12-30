# Curated by Paata Ivanisvili
# S = interval of length 1: the exact exponents are A_eta(Sigma,S) = u_Sigma(eta), A(S,Sigma) = max u_Sigma (own Martin solver).  Test of Theorem 1 (a), (b) for all tau_*, (c), (d), Corollary 2; then a local search for the smallest quotient bound/true value.
import math, numpy as np
from martin import Martin
from bound import *
rng = np.random.default_rng(8)
def draw(P):
    h1 = float(rng.uniform(.2, 1)); hs = [h1]+[h1*float(np.exp(rng.uniform(-4, 0))) for _ in range(P-1)]; return hs, [float(np.exp(rng.uniform(-6, 1.5))) for _ in range(P-1)], list(rng.permutation(P)), [(float(rng.uniform(.02, .5)), float(rng.uniform(.05, .95)), rng.random() < .4) for _ in range(P)]
def build(D):
    hs, gs, o, pr = D; y = 0.; pos = {}
    for r, i in enumerate(o):
        h = hs[i]; u, p, two = pr[i]; K = [(0., p*(h-u*h)), (p*(h-u*h)+u*h, h)] if two else [(0., h)]; pos[i] = [(a+y, b+y) for a, b in K]; y += h+(gs[r] if r < len(gs) else 0)
    return [pos[i] for i in range(len(hs))]
def quot(C):
    al = sorted((k, i) for i, K in enumerate(C) for k in K); M = Martin([k for k, i in al]); hi = [0.]*len(C)
    for j, (k, i) in enumerate(al): hi[i] = max(hi[i], M.at(j)[1].max())
    A = partA(C); Mm = levels(C)[2]; Bs = [partB(C, float(t)) for t in np.linspace(0, Mm, 15)]; sh = max(hi[1:]); c = cor2(C); fD = factorD(C); m = max(hi); h1 = hul(C[0])[1]-hul(C[0])[0]
    return [min(a/x for a, x in zip(A, hi[1:])), min(Bs)/sh, ((h1-Mm)/2+min(Bs))/m, min(fD*sum(b-a for a, b in K)/2/x for K, x in zip(C, hi)), c[0]/sh, (c[1]/2+c[0])/m]
if __name__ == '__main__':
    best = [9.]*6; arg = [None]*6
    for it in range(6000):
        D = draw(int(rng.integers(2, 6))); q = quot(build(D))
        for k in range(6):
            if q[k] < best[k]: best[k], arg[k] = q[k], D
    print('6000 random Sigma (2 to 5 clusters): smallest bound/true value for (a), (b), (c), (d), Cor. 2 (B+), Cor. 2 (A):', [round(float(x), 4) for x in best])
    for k in range(6):
        cur, D = best[k], arg[k]
        for it in range(700):
            hs, gs, o, pr = D; h2 = [hs[0]]+[min(hs[0], h*float(np.exp(rng.normal(0, .25)))) for h in hs[1:]]; E = (h2, [min(20., max(3e-4, g*float(np.exp(rng.normal(0, .3))))) for g in gs], o, [(min(.6, max(.01, u*float(np.exp(rng.normal(0, .2))))), min(.97, max(.03, p+float(rng.normal(0, .05)))), z) for u, p, z in pr]); q = quot(build(E))[k]
            if q < cur: cur, D = q, E
        best[k] = cur
    print('after a local search (gaps between 3e-4 and 20; the quotient tends to 1 for gaps -> infinity):', [round(float(x), 4) for x in best])
    w = 9; wA = 9
    for h2 in np.linspace(.01, .5, 50):
        for g in np.exp(np.linspace(-9, 4, 80)):
            q = quot([[(0., 1-h2)], [(1-h2+g, 1.+g)]]); w = min(w, q[4]); wA = min(wA, q[5])
    print(f'two intervals, |Sigma| = 1, grid h2 = .01..5, g = e^-9..e^4: smallest B+/max_K2 u = {w:.4f}, smallest (B+ + (h1-h2)/2)/max u = {wA:.5f}')
    x = np.exp(np.linspace(-12, 12, 200001)); r = np.sqrt(1+1/x)*2*np.arccos(1/(1+2*x))/np.pi; print(f'short cluster, sigma -> 0: (E/g)/R(2g/h1), R(h) = pi/(2 arccos(1/(1+h))) = sharp constant of Lemma 24: between {r.min():.5f} and {r.max():.5f} (4/pi = {4/math.pi:.5f})')
