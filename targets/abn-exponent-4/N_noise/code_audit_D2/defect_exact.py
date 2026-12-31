# Curated by Paata Ivanisvili
# Theorem 1delta against exact exponents: (i) S = interval, delta = 0, A_eta(Sigma,S) = u_Sigma(eta) (Martin solver), Sigma with 2 to 5 clusters; (ii) exact values at t = 12 for S with small defect.
import math, sys, time, numpy as np
from bound import levels, hul
from defect_lcp import E
from defect import mk
from noise import build, draw, heights
from martin import Martin
from check_exact import parts, values, grid, span
def bounds(C, delta, nt=4, m=6):                    # (a) for i >= 2, best beta_delta(tau_*), h1-M, zeta(0)
    h1, sg, M, L = levels(C); acc = 0.; val = {}; cand = []; z0 = None
    for a, b, X, g in L:
        e = E(delta, h1, M, X, g, 120); ts = np.linspace(a, b, m+1); zs = [e.zeta(t) for t in ts[:-1]]; z0 = z0 or zs[0]
        for k in range(m):
            if k % max(1, m//nt) == 0: cand.append((acc+e.B(ts[k]), ts[k]))
            acc += .5*zs[k]*(ts[k+1]-ts[k])
        val[b] = acc
    cand.append((acc, M)); return [min(v for t, v in val.items() if abs(t-s) < 1e-12) for s in sg], min(cand), h1-M, z0
if __name__ == '__main__':
    rng = np.random.default_rng(int(sys.argv[1])); best = [9.]*4; t0 = time.time(); cnt = 0
    while time.time()-t0 < float(sys.argv[2]):
        C = build(draw(rng, int(rng.integers(2, 6)))); hi, _ = heights(C); A, Bb, D, z0 = bounds(C, 0., 3, 5); cnt += 1; q = [min(a/h for a, h in zip(A, hi[1:])), Bb[0]/max(hi[1:]), (D/2+Bb[0])/max(hi), min(z0*(k[0][1]-k[0][0])/2/h for k, h in zip(C, hi))]; best = [min(x, float(y)) for x, y in zip(best, q)]
    print(f'(i) S = interval, delta = 0: {cnt} random Sigma, smallest bound/true value for (a), (b), (c), (d): {[round(x, 4) for x in best]}', flush=True)
    T = 12.; pT = math.pi*T; t0 = time.time(); cnt = 0; w = [-99.]*2; q = [0.]*2; dm = 0.
    while time.time()-t0 < float(sys.argv[3]):
        P = int(rng.integers(2, 5)); h1 = float(rng.uniform(.35, .8)); C = build(([h1]+[h1*float(np.exp(rng.uniform(-2.3, 0))) for _ in range(P-1)], [float(np.exp(rng.uniform(-3.2, -.7))) for _ in range(P-1)], list(rng.permutation(P))))
        n = int(rng.integers(2, 5)); l = np.exp(rng.uniform(-2.5, 0, n)); l[int(rng.integers(n))] = float(rng.uniform(4, 30)); S = mk(l, np.exp(rng.uniform(-3.5, -.3, n-1))); d = 1-2*Martin(S).max()
        if d > .25 or span([k for c in C for k in c])*S[-1][1] > 4: continue
        A, Bb, D, z0 = bounds(C, max(d, 0.)); ub = [min(a, Bb[0]) for a in A]; v = parts(S, C, T, 5); al = sorted(k for c in C for k in c); es = [float(sum(c[0])/2) for c in C[1:]]; z = values([(x*T, y*T) for x, y in al], [S], [e*T for e in es], [(None, range(len(es)))])[0]; cnt += 1; dm = max(dm, d)
        for i in range(P-1): w[0] = max(w[0], v[i]-pT*ub[i]); q[0] = max(q[0], v[i]/(pT*ub[i])); w[1] = max(w[1], z[i]-pT*ub[i]); q[1] = max(q[1], z[i]/(pT*ub[i]))
    print(f'(ii) t = 12, {cnt} pairs, S with 2 to 4 components and defect <= {dm:.3f}: largest excess over pi t*bound: parts {w[0]:.2f}, exponents on the pieces {w[1]:.2f}; largest quotients {q[0]:.3f}, {q[1]:.3f}')
