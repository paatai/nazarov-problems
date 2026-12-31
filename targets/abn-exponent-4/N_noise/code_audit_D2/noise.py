# Curated by Paata Ivanisvili
# Own implementation of Theorems 1 and 2 of NOISE_FINAL_D.md; test for S = interval of length 1, where A_eta(Sigma,S) = u_Sigma(eta) exactly (own Martin solver).
import math, sys, numpy as np
from martin import Martin
from bound import hul, dist
def data(C):
    H = [hul(K) for K in C]; h1 = H[0][1]-H[0][0]; sg = [b-a for a, b in H[1:]]; M = max(sg); X = min(dist(H[0], q) for q in H[1:]); D = {(i, j): dist(H[i+1], H[j+1]) for i in range(len(sg)) for j in range(i)}; return H, h1, sg, M, X, D
def nu(C, tau): H, h1, sg, M, X, D = data(C); rho = max([tau/X]+[min(sg[i], sg[j], tau)/d for (i, j), d in D.items()]); return .5*math.sqrt((X+h1)/(X+M))*(tau+rho*M)
def rhs2(C, xi):                                    # right side of (1.1) for |S| = 1
    H, h1, sg, M, X, D = data(C); b1, b2 = H[0]; a, b = xi-b1, b2-xi; om = lambda y, p, q: 2/math.pi*math.atan(math.sqrt(p*y/(q*(y+h1)))) if y > 0 else 0.
    brk = sorted(set(sg)); lo = 0.; pts = [(0., 0.)]
    for t in brk:
        rR = max([q[1]-b2 for q, s in zip(H[1:], sg) if s >= t-1e-14 and q[0] > b2-1e-14] or [0.]); rL = max([b1-q[0] for q, s in zip(H[1:], sg) if s >= t-1e-14 and q[1] < b1+1e-14] or [0.]); pts.append((t, pts[-1][1]+(t-lo)*(om(rR, a, b)+om(rL, b, a)))); lo = t
    h = lambda m: float(np.interp(m, [p[0] for p in pts], [p[1] for p in pts])); rh = max([h(M)/X]+[h(min(sg[i], sg[j]))/d for (i, j), d in D.items()]); return math.sqrt(a*b)+.5*math.sqrt((X+h1)/(X+M))*(h(M)+rh*M)
def heights(C):
    al = sorted((k, i) for i, K in enumerate(C) for k in K); M = Martin([k for k, i in al]); hi = [0.]*len(C); K1 = []
    for j, (k, i) in enumerate(al):
        x, u = M.at(j); hi[i] = max(hi[i], u.max())
        if i == 0: K1.append((x, u))
    return hi, K1
def quot(C):
    hi, K1 = heights(C); sg = data(C)[2]; q1 = min(nu(C, t)/max(h for h, s in zip(hi[1:], sg) if s <= t+1e-14) for t in sorted(set(sg))); q2 = 9
    for x, u in K1:
        for k in np.linspace(0, len(x)-1, 25).astype(int): q2 = min(q2, rhs2(C, float(x[k]))/u[k])
    return q1, q2
def draw(rng, P):
    h1 = float(rng.uniform(.3, 1)); hs = [h1]+[h1*float(np.exp(rng.uniform(-5, 0))) for _ in range(P-1)]; return hs, [float(np.exp(rng.uniform(-5, 1))) for _ in range(P-1)], list(rng.permutation(P))
def build(D):
    hs, gs, o = D; y = 0.; pos = {}
    for r, i in enumerate(o): pos[i] = [(y, y+hs[i])]; y += hs[i]+(gs[r] if r < len(gs) else 0)
    return [pos[i] for i in range(len(hs))]
if __name__ == '__main__':
    rng = np.random.default_rng(4); best = [9., 9.]; arg = [None, None]
    for it in range(2500):
        D = draw(rng, int(rng.integers(2, 13))); q = quot(build(D))
        for k in (0, 1):
            if q[k] < best[k]: best[k], arg[k] = q[k], D
    print(f'S = interval, 2500 random Sigma with 2 to 12 pieces: smallest bound/true value: Theorem 1 (all tau) {best[0]:.4f}, Theorem 2 {best[1]:.4f}')
    for k in (0, 1):
        cur, D = best[k], arg[k]
        for it in range(900):
            hs, gs, o = D; E = ([hs[0]]+[min(hs[0], max(1e-5, h*float(np.exp(rng.normal(0, .25))))) for h in hs[1:]], [min(20., max(1e-3, g*float(np.exp(rng.normal(0, .3))))) for g in gs], o); q = quot(build(E))[k]
            if q < cur: cur, D = q, E
        best[k] = cur
    print(f'after a local search (gaps between .001 and 20, lengths >= 1e-5): {best[0]:.4f}, {best[1]:.4f}')
    for rho in (.2, .05): N = 14; tau = .02; g = tau/rho; C = [[(0., .6)], [(.6+g, .9+g)]]+[[(.9+2*g+k*(tau+g), .9+2*g+k*(tau+g)+tau)] for k in range(N)]; hi, _ = heights(C); print(f'dust: {N} pieces of length {tau}, spacing {g}: nu = {nu(C, tau):.5f}, largest height of the dust = {max(hi[2:]):.5f}, tau/2 = {tau/2}')
