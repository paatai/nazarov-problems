# Curated by Paata Ivanisvili
# Sanity check of Theorem A / Corollary D: ratio log cost_mu(K) / (n + M) for heads with many terms in many scales
# and small sets E with structure at many scales (mu = l * 1_E, M = l|E|).
# (values with log cost >= 28 are skipped: double precision is not sufficient there)
# cost_mu(K)^2 = 1 / dist(C_0, span{C_k : k in K})^2, C_k = sum_{i<=k} conj(delta^(k-i)) z^i.
import numpy as np
rng = np.random.default_rng(7)
def delta_coeffs(E, l, nmax):
    N = len(E); phi = l*E.astype(float)
    c = np.fft.fft(phi)/N                      # mu^(q)
    s = np.zeros(N, complex); s[1:N//2] = -2*c[1:N//2]
    # exp of a power series on a circle of radius 1 (coefficients up to nmax), Newton recursion
    d = np.zeros(nmax+1, complex); d[0] = 1
    q = np.arange(nmax+1); a = q*s[:nmax+1]
    for k in range(1, nmax+1):
        d[k] = np.dot(a[1:k+1], d[k-1::-1][:k])/k
    return d
def logcost(d, K):
    K = sorted(K); S = [0]+K
    A = np.zeros((len(S), K[-1]+1), complex)
    for r, k in enumerate(S):
        A[r, :k+1] = np.conj(d[k::-1])
    # distance of C_0 from the span of the others by QR
    Q, R = np.linalg.qr(A[::-1].T)
    return -np.log(abs(R[-1, -1]))
def multiscale_set(N, beta, depth):
    x = np.arange(N)/N; w = np.zeros(N)
    for j in range(depth):
        m = 2**j*rng.integers(1, 3); w += np.cos(2*np.pi*(m*x+rng.random()))*rng.random()
    t = np.quantile(w, 1-beta); return w > t
worst = 0
for trial in range(200):
    N = 2**13; nmax = 1500
    beta = rng.choice([0.02, 0.05, 0.1, 0.25]); E = multiscale_set(N, beta, rng.integers(2, 11))
    w = rng.integers(1, 7); q = rng.integers(2, 9); K = set(); ratio = rng.choice([2, 2, 3, 4])
    for i in range(q):
        lo = int(ratio**i); hi = int(ratio**(i+1))
        if hi > nmax: break
        c = np.arange(lo, hi)
        K |= set(rng.choice(c, size=min(w, len(c)), replace=False).tolist() if rng.random() < .5 else c[:w].tolist())
    n = len(K); M = n*rng.choice([0.2, 0.5, 1, 2, 4]); l = M/beta
    lc = logcost(delta_coeffs(E, l, max(K)), K)
    r = lc/(n+M)
    if lc < 28 and r > worst: worst = r; print(f"trial {trial}: beta={beta} n={n} M={M:.1f} logcost={lc:.3f} ratio={r:.3f} (trivial bound l-M={l-M:.1f})")
print("largest ratio", worst)
