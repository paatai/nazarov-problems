# Curated by Paata Ivanisvili
# constructor_M, Lemma 3 on the circle R/vZ (needed for "word for word for periodic functions"): same definition of R_i as on the line (2 g R_i log(R_i/r_i) = H_i), obstacle solution w on the circle, 2 sum R_i < v.
# Claims: w >= H_i on J_i, |{w>0}| <= 2 sum R_i.
import math, numpy as np
from scipy.linalg import circulant
rng = np.random.default_rng(5)
def Rof(H, g, r):
    lo, hi = r, r*2+H/g+r
    for _ in range(100): m = (lo+hi)/2; lo, hi = (m, hi) if 2*g*m*math.log(m/r) < H else (lo, m)
    return (lo+hi)/2
def solve(J, nu, g, v, n):
    h = v/n; x = h*(np.arange(n)+.5); f = np.full(n, -math.pi*g)
    for (p, q), c in zip(J, nu): f[(x > p) & (x < q)] += c
    s = h*np.arange(n); row = -(1/v)*(1/np.tan(np.pi*(s-h/2)/v)-1/np.tan(np.pi*(s+h/2)/v)); M = circulant(row); act = np.ones(n, bool)
    act = f > 0                                                     # start: the charged cells; the set grows and shrinks (primal-dual active set)
    for it in range(400):
        I = np.flatnonzero(act); w = np.zeros(n); w[I] = np.linalg.solve(M[np.ix_(I, I)], f[I]); r = M @ w-f; new = (act & (w > 0)) | (~act & (r < -1e-9))
        if (new == act).all(): return x, w, act
        act = new
    return None
worst = [9., 0.]; cnt = 0; top = 0; bad = 0
while cnt < 120:
    m = int(rng.integers(1, 5)); g = 1.; r = np.exp(rng.uniform(-3.5, 0, m)); H = np.array([g*ri*float(np.exp(rng.uniform(-1, 3))) for ri in r]); R = np.array([Rof(Hi, g, ri) for Hi, ri in zip(H, r)]); v = 2*R.sum()/float(rng.uniform(.4, .985)); free = v-r.sum()
    if free <= .05*v: continue
    gaps = rng.dirichlet(np.ones(m))*free; y = 0; J = []
    for ri, gp in zip(r, gaps): J.append((y, y+ri)); y += ri+gp
    n = 1400
    J = [(round(p/v*n)*v/n, max(round(q/v*n), round(p/v*n)+3)*v/n) for p, q in J]        # snap to the grid; new lengths
    if any(J[i][1] >= J[i+1][0] for i in range(m-1)) or J[-1][1] >= v: continue
    r = np.array([q-p for p, q in J]); R = np.array([Rof(Hi, g, ri) for Hi, ri in zip(H, r)])
    if 2*R.sum() >= .99*v: continue
    out = solve(J, [2*math.pi*g*Ri/ri for Ri, ri in zip(R, r)], g, v, n)
    if out is None: bad += 1; continue
    x, w, act = out; cnt += 1; top = max(top, 2*R.sum()/v)
    for Hi, (p, q) in zip(H, J): k = (x > p) & (x < q); worst[0] = min(worst[0], w[k].min()/Hi)
    worst[1] = max(worst[1], act.sum()*v/n/(2*R.sum()))
print(f'{cnt} random cases on the circle (not converged: {bad}), 2 sum R_i/v up to {top:.3f}: min of w/H_i on J_i = {worst[0]:.3f} (claim >= 1), max |{{w>0}}|/(2 sum R_i) = {worst[1]:.3f} (claim <= 1)')
