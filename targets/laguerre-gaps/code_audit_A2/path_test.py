# Curated by Paata Ivanisvili
"""(1) dist_t for one missing index: direct least squares against 1+|phi^(m)|^2/sum_{j<m}|phi^(j)|^2.
(2) Test of the inequality (4.1) of the audit in the form P <= M+n log(c_0+2M/n), c_0=2-log 2, for general (not lacunary) K: random starts and hill climbs over atoms, weights, K, M;
P by dynamic programming on a time grid from lambda_i(t)=log dist_t(C_{k_i}, span{C_0,..,C_{k_{i-1}}}).  Evidence only."""
import numpy as np, time
rng = np.random.default_rng(12); c0 = 2-np.log(2); t0 = time.time()


def ser(c, N):
    d = np.zeros(N+1, complex); d[0] = 1; q = np.arange(1, N+1); qc = q*c[1:N+1]
    for j in range(1, N+1): d[j] = np.dot(qc[:j], d[j-1::-1][:j])/j
    return d


mu = lambda x, w, N: np.array([np.dot(w, np.exp(-2j*np.pi*q*x)) for q in range(N+1)])
er = 0
for _ in range(60):
    k = int(rng.integers(3, 14)); m = int(rng.integers(1, k)); n = int(rng.integers(1, 5)); x = rng.uniform(0, 1, n); w = rng.dirichlet(np.ones(n)); t = rng.uniform(.1, 4); c = mu(x, w, k); d, f = ser(-2*t*c, k), ser(2*t*c, k); C = lambda j: np.array([np.conj(d[j-i]) if i <= j else 0 for i in range(k+1)])
    A = np.array([C(j) for j in range(k) if j != k-m]).T; r = C(k)-A@np.linalg.lstsq(A, C(k), rcond=None)[0]; v = 1+abs(f[m])**2/np.sum(np.abs(f[:m])**2); er = max(er, abs(np.vdot(r, r).real/v-1))
print("(1) formula for one missing index, 60 random cases: relative error %.0e" % er)


def excess(x, w, K, M, ng=60):                         # P-M and the bound n log(c0+2M/n)
    N = K[-1]; c = mu(x, w, N); lam = []; idx = [0]+K
    for t in np.linspace(0, M, ng+1):
        d = ser(-2*t*c, N); C = np.zeros((N+1, len(idx)), complex)
        for a, k in enumerate(idx): C[:k+1, a] = np.conj(d[k::-1][:k+1]) if k else np.conj(d[:1])
        lam.append(np.log(np.abs(np.diag(np.linalg.qr(C, mode='r')))))
    L = np.array(lam); L[:, 0] = 0; val = np.zeros(len(idx))
    for r in range(ng-1, -1, -1):
        val = val+(L[r]-L[r+1])
        for i in range(len(idx)-2, -1, -1): val[i] = max(val[i], val[i+1])
    return val[0]-len(K)*np.log(c0+2*M/len(K)), val[0]


best = (-9,); mxd = 0; cnt = 0
while time.time()-t0 < 150:
    n = int(rng.integers(1, 6)); K = sorted((rng.choice(int(rng.integers(n+1, 28)), n, replace=False)+1).tolist()); na = int(rng.integers(2, 7)); x = rng.uniform(0, 1, na); w = rng.dirichlet(np.ones(na)); M = 10**rng.uniform(-.5, 1.3); cur = excess(x, w, K, M); cnt += 1
    for it in range(60):
        x1, w1, K1, M1 = x+rng.normal(size=na)*10**rng.uniform(-3, -.7), np.abs(w*np.exp(rng.normal(size=na)*.3)), list(K), M*np.exp(.2*rng.normal())
        if rng.random() < .4: i = int(rng.integers(n)); K1[i] = max(1, K1[i]+int(rng.integers(-2, 3))); K1 = sorted(set(K1))
        if len(K1) < n or M1 > 25: continue
        w1 /= w1.sum(); new = excess(x1, w1, K1, M1); cnt += 1; mxd = max(mxd, new[1])
        if new[1]/(n*np.log(c0+2*M1/n)) > cur[1]/(n*np.log(c0+2*M/n)): x, w, K, M, cur = x1, w1, K1, M1, new
    q = cur[1]/(n*np.log(c0+2*M/n))
    if q > best[0]: best = (q, K, round(M, 2), cur[1])
print("(2) %d evaluations in hill climbs: largest (P-M)/(n log(c_0+2M/n)) = %.3f at K=%s, M=%s (P-M=%.2f); largest P-M %.2f" % (cnt, best[0], best[1], best[2], best[3], mxd))
