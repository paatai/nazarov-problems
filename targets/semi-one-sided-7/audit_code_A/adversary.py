# Curated by Paata Ivanisvili
# Search for a counterexample to Theorem A: maximize log cost_mu(K) over K (n elements of {1..L}) AND over mu (mass M, atoms on a grid).
# K-step: exchange of one element (all L candidates).  mu-step: the derivative of log(e^M cost) in the direction nu is int |v|^2/||v||^2 dnu,
# v = minimizer; so mass is moved to the maximum of |v|, with a line search.
# Reference value: point mass and K = {1..n}, i.e. log D(M,n), D(M,n)^2 = sum_{q<=n} E_q(M)^2, exp(2Mz/(1-z)) = sum E_q z^q.
import numpy as np, sys, time
rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
L = int(sys.argv[2]) if len(sys.argv) > 2 else 128
T = float(sys.argv[3]) if len(sys.argv) > 3 else 600
N = 1024
qs = np.arange(L + 1); xg = np.arange(N) / N
Ex = np.exp(-2j * np.pi * np.outer(qs, xg))           # mu^(q) = Ex @ mu

def deltac(mu):
    s = -2 * (Ex @ mu); s[0] = 0
    d = np.zeros(L + 1, complex); d[0] = 1; a = qs * s
    for k in range(1, L + 1): d[k] = np.dot(a[1:k + 1], d[k - 1::-1][:k]) / k
    return d

def Cmat(d):
    A = np.zeros((L + 1, L + 1), complex)
    for k in range(L + 1): A[k, :k + 1] = np.conj(d[k::-1])
    return A

def resid(A, K):
    if len(K) == 0: return A[0].copy(), None
    Q, _ = np.linalg.qr(A[list(K)].T)                  # columns = orthonormal basis of span C_k
    r = A[0] - Q @ (Q.conj().T @ A[0]); r = r - Q @ (Q.conj().T @ r)
    return r, Q

def logcost(A, K):
    r, _ = resid(A, K); return -np.log(np.linalg.norm(r))

def best_exchange(A, K):
    K = list(K); cur = logcost(A, K); best = (cur, K)
    for i in range(len(K)):
        K0 = K[:i] + K[i + 1:]
        r, Q = resid(A, K0)
        R = A[1:] if Q is None else A[1:] - (A[1:] @ Q.conj()) @ Q.T
        nr = np.linalg.norm(R, axis=1); nr[[k - 1 for k in K0]] = np.inf
        g = np.abs(R.conj() @ r)**2 / np.maximum(nr, 1e-12)**2
        for k in (np.argsort(g)[-2:] + 1):
            if k in K0: continue
            K1 = sorted(K0 + [int(k)]); v = logcost(A, K1)
            if v > best[0] + 1e-9: best = (v, K1)
    return best

def mu_step(mu, K, M, val):
    A = Cmat(deltac(mu)); r, _ = resid(A, K)
    p = np.abs(np.fft.fft(np.concatenate([np.conj(r), np.zeros(N - L - 1)])))**2     # |v| on the grid (v ~ r)
    j = int(np.argmax(p)); out = (val, mu)
    e = np.zeros(N); e[j] = M
    for eta in [1, .5, .25, .1, .05, .02, .01]:
        m1 = (1 - eta) * mu + eta * e
        v = logcost(Cmat(deltac(m1)), K)
        if v > out[0] + 1e-7: out = (v, m1)
    # remove mass from the minimum of p on the support
    sup = np.where(mu > 1e-6 * M)[0]; i = sup[np.argmin(p[sup])]
    m1 = mu.copy(); m1[i] = 0
    if m1.sum() > 0:
        m1 *= M / m1.sum(); v = logcost(Cmat(deltac(m1)), K)
        if v > out[0] + 1e-7: out = (v, m1)
    return out

def Dref(M, n):
    s = np.zeros(n + 1); s[1:] = 2 * M; d = np.zeros(n + 1); d[0] = 1; a = np.arange(n + 1) * s
    for k in range(1, n + 1): d[k] = np.dot(a[1:k + 1], d[k - 1::-1][:k]) / k
    return 0.5 * np.log(np.sum(d**2))

def start_mu(M):
    t = rng.integers(0, 4)
    if t == 0:                                          # few atoms at many scales
        pos = [0]
        for _ in range(rng.integers(1, 7)): pos.append(int(round(N * 2.0**(-rng.uniform(1, 9)))))
        mu = np.zeros(N)
        for p in pos: mu[p % N] += rng.random()
    elif t == 1:                                        # thresholded multiscale sum
        w = sum((.5 + rng.random()) * np.cos(2 * np.pi * (2**i * xg + rng.random())) for i in range(rng.integers(2, 9)))
        mu = (w > np.quantile(w, 1 - rng.choice([.02, .05, .1, .25]))).astype(float)
    elif t == 2:                                        # Riesz product
        mu = np.ones(N)
        for i in range(0, 9, rng.integers(1, 4)): mu *= 1 + .98 * np.cos(2 * np.pi * (2**i * xg + rng.random()))
    else: mu = rng.random(N)**rng.integers(1, 30)
    return mu * M / mu.sum()

def start_K(n):
    t = rng.integers(0, 3)
    if t == 0: K = rng.choice(np.arange(1, L + 1), n, replace=False)
    elif t == 1: K = np.unique(np.round(np.exp(rng.uniform(0, np.log(L), 6 * n))).astype(int)); K = rng.choice(K, min(n, len(K)), replace=False)
    else: a = rng.integers(1, L - n); K = np.arange(a, a + n)
    K = sorted(set(int(k) for k in K))
    while len(K) < n: K = sorted(set(K) | {int(rng.integers(1, L + 1))})
    return K

if __name__ == "__main__":
    t0 = time.time(); rec = {}
    cases = [(2, 2), (2, 5), (4, 2), (4, 4), (6, 3), (6, 6), (8, 4), (3, 8)]
    it = 0
    while time.time() - t0 < T:
        n, M = cases[it % len(cases)]; it += 1
        mu = start_mu(M); K = start_K(n); val = logcost(Cmat(deltac(mu)), K); v0 = val
        for _ in range(60):
            old = val
            val, K = best_exchange(Cmat(deltac(mu)), K)
            for _ in range(4): val, mu = mu_step(mu, K, M, val)
            if val < old + 1e-4: break
        ref = Dref(M, n)
        if val > rec.get((n, M), (-1,))[0]:
            sup = np.where(mu > 1e-3 * M)[0]
            rec[(n, M)] = (val, K)
            print(f"run {it:4d} n={n} M={M}: start {v0:7.3f} -> log cost {val:8.4f}  reference log D(M,n) {ref:8.4f}  diff {val-ref:+.4f}  (log cost)/(n+M)={val/(n+M):.3f}  K={K}  atoms={len(sup)}", flush=True)
    print("runs", it, "largest log cost - log D(M,n):", max(v[0] - Dref(k[1], k[0]) for k, v in rec.items()))
