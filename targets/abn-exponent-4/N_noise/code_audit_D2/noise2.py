# Curated by Paata Ivanisvili
# Theorem 2 of NOISE_FINAL_D.md near equality: difference (right side of (1.1)) - u_Sigma(xi) against the exact potential-theoretic difference; u_Sigma(xi)-u_B(xi) = E_xi[u_Sigma(X_tau); X_tau in the short pieces] is computed directly, so that no cancellation occurs.  K_1 = one interval.
import numpy as np, math
from noise import draw, build, rhs2, data
from martin import Martin
rng = np.random.default_rng(6)
def gain(C, xis):                                   # (true excess u_Sigma-u_B, allowed excess) at the points xi of B
    al = sorted((k, i) for i, K in enumerate(C) for k in K); M = Martin([k for k, i in al], n=500); b1, b2 = C[0][0]; L = b2-b1; out = []
    for xi in xis:
        a, b = xi-b1, b2-xi; s = 0.
        for j, (k, i) in enumerate(al):
            if i == 0: continue
            x, u = M.at(j); w = (k[1]-k[0])/2*np.sin((np.arange(len(x))+.5)*np.pi/len(x))*np.pi/len(x); v = x-b2 if k[0] > b2 else b1-x; s += (math.sqrt(a*b)/np.pi*u*w/np.sqrt(v*(v+L))/np.abs(x-xi)).sum()
        out.append((s, rhs2(C, xi)-math.sqrt(a*b)))
    return out
best = math.inf; A = None
for it in range(3000):
    D = draw(rng, int(rng.integers(2, 9))); C = build(D); b1, b2 = C[0][0]; q = min(r/t for t, r in gain(C, [b1+(b2-b1)*s for s in (.003, .05, .3, .5, .8, .95, .997)]))
    if q < best: best, A = q, D
for it in range(2500):
    hs, gs, o = A; E = ([hs[0]]+[min(hs[0], max(1e-5, h*float(np.exp(rng.normal(0, .25))))) for h in hs[1:]], [min(20., max(1e-3, g*float(np.exp(rng.normal(0, .3))))) for g in gs], o); C = build(E); b1, b2 = C[0][0]; q = min(r/t for t, r in gain(C, [b1+(b2-b1)*s for s in (.003, .05, .3, .5, .8, .95, .997)]))
    if q < best: best, A = q, E
print(f'S = interval: (allowed excess over u_B)/(true excess over u_B) at 7 points of B: smallest value after 3000 random sets and a local search: {best:.4f}; hulls {[round(h, 4) for h in A[0]]}, gaps {[round(g, 4) for g in A[1]]}, order {[int(i) for i in A[2]]}')
