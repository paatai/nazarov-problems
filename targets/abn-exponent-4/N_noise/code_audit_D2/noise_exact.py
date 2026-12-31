# Curated by Paata Ivanisvili
# Exact values at finite t (|S| = 1) for Sigma with 4 to 7 pieces, S random or a comb: Theorem 1 (parts F_i, exponents on the pieces) and Theorem 2 (exponents on K_1) of NOISE_FINAL_D.md; slopes between t = 7 and 12.
import math, sys, time, numpy as np
from check_exact import values, parts, grid, mk, span
from noise import nu, rhs2, build, data
rng = np.random.default_rng(int(sys.argv[1])); lim = float(sys.argv[2]); T, T0 = 12., 7.; pT = math.pi*T; t0 = time.time(); w = [-99.]*3; q = [0.]*4; cnt = 0
while time.time()-t0 < lim:
    P = int(rng.integers(4, 8)); h1 = float(rng.uniform(.3, .7)); hs = [h1]+[h1*float(np.exp(rng.uniform(-3, 0))) for _ in range(P-1)]; C = build((hs, [float(np.exp(rng.uniform(-3.5, -1))) for _ in range(P-1)], list(rng.permutation(P)))); n = int(rng.integers(1, 5))
    S = [(0., 1.)] if n == 1 else mk(np.ones(n), np.full(n-1, float(rng.uniform(.1, 1.2))/n)) if rng.random() < .5 else mk(np.exp(rng.uniform(-1.5, 0, n)), np.exp(rng.uniform(-3, -.2, n-1)))
    if span([k for c in C for k in c])*S[-1][1] > 4.5: continue
    sg = data(C)[2]; b = [nu(C, s) for s in sg]; v, v0 = parts(S, C, T, 4), parts(S, C, T0, 4); al = sorted(k for c in C for k in c); b1, b2 = C[0][0]; es = [(0, b1+(b2-b1)*s) for s in (.05, .2, .5, .8, .95)]+[(i+1, sum(C[i+1][0])/2) for i in range(P-1)]
    z = values([(x*T, y*T) for x, y in al], [S], [e*T for i, e in es], [(None, range(len(es)))])[0]; cnt += 1
    for i in range(P-1):
        w[0] = max(w[0], v[i]-pT*b[i]); q[0] = max(q[0], v[i]/(pT*b[i])); q[1] = max(q[1], (v[i]-v0[i])/(math.pi*(T-T0)*b[i]))
    for p, (i, e) in enumerate(es):
        if i: w[1] = max(w[1], z[p]-pT*b[i-1]); q[2] = max(q[2], z[p]/(pT*b[i-1]))
        else: r = rhs2(C, e); w[2] = max(w[2], z[p]-pT*r); q[3] = max(q[3], z[p]/(pT*r))
print(f'{cnt} pairs, 4 to 7 pieces, t = 12: largest excess over pi t*bound (must be O(log t) = 2.5): Theorem 1, parts {w[0]:.2f}, exponents on the pieces {w[1]:.2f}; Theorem 2 on K_1 {w[2]:.2f}')
print(f'  largest quotient value/bound: parts {q[0]:.3f} (slope {q[1]:.3f}), pieces {q[2]:.3f}, K_1 {q[3]:.3f}')
