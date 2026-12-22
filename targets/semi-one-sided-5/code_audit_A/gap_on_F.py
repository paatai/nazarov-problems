# Curated by Paata Ivanisvili
"""The weaker sufficient inequality (W) of the audit, Section 3: for mu = l chi_E dm, |E| = beta, F = complement:  |v| >= e^{B|K|}  =>  int_F |v|^2 dm >= eta |v|^2.
Random unions E of arcs (also combs), random heads (dense, blocks, lacunary, random), l up to 60.  Reported for each beta: the smallest value of int_F|v|^2/|v|^2 among the cases with log|v| >= B|K|, and U = (1 - this value)/beta.
Orthogonalization in extended precision; cases with log|v| > 16 are skipped."""
import numpy as np, sys
rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 1); LD, CD = np.longdouble, np.clongdouble
def solve(mu, K):
    m = K[-1]; d = np.zeros(m+1, CD); d[0] = 1; j = np.arange(1, m+1); jm = j*mu[1:]
    for q in range(1, m+1): d[q] = -LD(2)/q*(jm[:q]*d[q-1::-1][:q]).sum()
    Q = []
    for k in K:
        u = np.zeros(m+1, CD); u[:k+1] = np.conj(d[k::-1])
        for _ in range(2):
            for w in Q: u = u-(np.conj(w)*u).sum()*w
        Q.append(u/np.sqrt((abs(u)**2).sum()))
    x = np.zeros(m+1, CD); x[0] = 1
    for _ in range(3):
        for w in Q[::-1]: x = x-(np.conj(w)*x).sum()*w
    return x/(abs(x)**2).sum()
def coeff(arcs, m): q = np.arange(1, m+1); c = np.zeros(m+1, CD); c[0] = sum(b-a for a, b in arcs); c[1:] = sum((np.exp(-2j*np.pi*q*LD(a))-np.exp(-2j*np.pi*q*LD(b)))/(2j*np.pi*q) for a, b in arcs); return c
def head(n):
    t = rng.integers(5)
    if t == 0: return list(range(1, n+1))
    if t == 1: d = int(rng.integers(1, 5)); return [d*i for i in range(1, n+1)]
    if t == 2:
        K, k = [], int(rng.integers(1, 4))
        while len(K) < n: L = int(rng.integers(1, 4)); K += list(range(k, k+L)); k += L+int(rng.integers(1, 6))
        return K[:n]
    if t == 3:
        K, z = [], 1.0
        while len(K) < n: z *= rng.uniform(1.2, 2); K.append(max(int(z), K[-1]+1 if K else 1))
        return K if K[-1] <= 90 else list(range(1, n+1))
    return sorted(rng.choice(np.arange(1, 5*n+1), n, replace=False).tolist())
import time; t0 = time.time(); best = {}; cnt = 0; T = float(sys.argv[2]) if len(sys.argv) > 2 else 60
while time.time()-t0 < T:
    n = int(rng.integers(1, 9)); K = head(n); beta = rng.choice([.05, .1, .2, .35, .5]); J = int(rng.integers(1, 6)); p = np.sort(rng.uniform(0, 1, J)) if rng.random() < .6 else np.arange(J)/J; w = rng.dirichlet(np.ones(J)*rng.choice([.5, 3]))*beta; arcs = [(a, a+b) for a, b in zip(p, w)]
    if any(arcs[i][1] > arcs[(i+1) % J][0]+(1 if i == J-1 else 0) for i in range(J)) and J > 1: continue
    c = coeff(arcs, K[-1]); l = np.exp(rng.uniform(np.log(.5), np.log(60))); v = solve(l*c, K); nv = float((abs(v)**2).sum()); lg = .5*np.log(nv); cnt += 1
    if not np.isfinite(lg) or lg > 16: continue
    e = np.zeros(K[-1]+1, complex); vv = v.astype(complex)
    for q in range(K[-1]+1): e[q] = (vv[q:]*np.conj(vv[:len(vv)-q])).sum()                      # Fourier coefficients of |v|^2
    onE = e[0].real*c[0].real+2*(e[1:]*np.conj(c[1:].astype(complex))).real.sum()
    f = 1-float(onE)/nv
    for B in (.25, .5, 1, 1.5):
        kk = (float(beta), B)
        if lg >= B*n and (kk not in best or f < best[kk][0]): best[kk] = (f, float(beta), n, K, round(float(l), 2), round(float(lg), 2), [(round(float(a), 3), round(float(b), 3)) for a, b in arcs])
print(cnt, 'cases'); [print('beta = %.2f B = %.2f: smallest int_F|v|^2/|v|^2 = %.4f (U = %.3f)  n = %d K = %s l = %g log|v| = %g arcs %s' % (kk+(best[kk][0], (1-best[kk][0])/kk[0])+best[kk][2:])) for kk in sorted(best)]
