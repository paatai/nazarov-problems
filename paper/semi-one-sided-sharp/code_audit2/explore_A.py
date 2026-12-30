# Curated by Paata Ivanisvili
# Attempt to refute Theorem A: maximise log|f^(0)| / (n + int log^+|f|) for given K.
# f = sum_{k in K} c_k z^{-k} + g, g in H^2 (polynomial of degree L).  Local search by
# the extremal functions of Cor. D (f = -conj(w)/delta) for measures mu made of arcs / masses, plus
# a direct subgradient ascent.
import numpy as np
rng = np.random.default_rng(1)
n = 8192; x = 2*np.pi*np.arange(n)/n; z = np.exp(1j*x)
ft = lambda g: np.fft.fft(g)/n
def ratio_from_lambda(lam, K):
    lam = lam - lam.mean()
    lh = ft(lam); N = max(K)
    # delta coefficients up to N by the exponential recursion, and delta on the circle
    q = np.arange(1, n//2)
    H = np.zeros(n, complex); H[1:n//2] = lh[1:n//2]
    logd = -np.fft.ifft(H)*n
    delta = np.exp(logd); dh = ft(delta)
    P = np.zeros((len(K), N+1), complex)
    for i, k in enumerate(sorted(K)): P[i, k-np.arange(k+1)] = np.conj(dh[:k+1])
    one = np.zeros(N+1, complex); one[0] = 1
    coef = np.linalg.lstsq(P.T, one, rcond=None)[0]
    w = one - P.T @ coef; nw = np.linalg.norm(w)
    W = np.zeros(n, complex); W[:N+1] = w
    wx = np.fft.ifft(W)*n
    absf = np.abs(wx)*np.exp(lam/2)            # |f| = |w| e^{lam/2},  f^(0) = -1
    best = 0; arg = None
    for s in np.exp(np.linspace(np.log(nw)-3, np.log(nw)+3, 25)):
        J = np.mean(np.maximum(np.log(absf/s+1e-300), 0))
        r = np.log(1/s)/(len(K)+J)
        if r > best: best, arg = r, (np.log(1/s), J)
    return best, arg, np.log(1/nw)
def arc(c, l): return (np.abs((x-c+np.pi) % (2*np.pi)-np.pi) < np.pi*l).astype(float)
res = []
Ks = {'1..n (n=5)': range(1, 6), '1..n (n=20)': range(1, 21), 'squares 1..8': [k*k for k in range(1, 9)],
      '2^j j<9': [2**j for j in range(9)], 'blocks 3 scales': list(range(1, 6))+list(range(40, 60, 4))+list(range(400, 440, 8)),
      'random 15 in 1..300': sorted(rng.choice(np.arange(1, 301), 15, replace=False).tolist()), '{1}': [1], '{7}': [7]}
for name, K in Ks.items():
    K = list(K); best = (0, None, None); par = None
    for trial in range(250):
        m = rng.integers(1, 4); lam = np.zeros(n)
        for _ in range(m):
            l = np.exp(rng.uniform(np.log(0.002), np.log(0.4))); mass = np.exp(rng.uniform(np.log(0.05), np.log(3)))*len(K)
            lam += 2*mass/l*arc(rng.uniform(0, 2*np.pi), l)
        # smooth a little to keep the FFT honest
        lh = ft(lam); lh *= np.exp(-np.abs(np.fft.fftfreq(n, 1/n))*0.004); lam = np.real(np.fft.ifft(lh)*n)
        if lam.max()-lam.min() > 500: continue
        r = ratio_from_lambda(lam, K)
        if np.isfinite(r[0]) and r[0] > best[0]: best = r; par = m
    print('%-22s n=%2d best ratio log|f^(0)|/(n+J) = %.3f  (log|f^(0)|, J)=(%.2f, %.2f)  masses %s' % (name, len(K), best[0], *(best[1] or (0, 0)), par), flush=True)
