# Curated by Paata Ivanisvili
# Audit of Part B, Consequence 2: random dilation v in [1,1+eta].
# (1) g_v^(m) = v^{-1} f^(s0 + m/v); (2) |{g_v = 0}| >= 1 - |E|/v; (3) mean number of m with s0 + m/v in Sigma
#     <= 1 + (1+eta)|Sigma| + ((1+eta)/eta) * int_{Sigma - s0, |y| >= 1/(1+eta)} dy/|y|, also for sets Sigma that are bad for v = 1.
import numpy as np
rng = np.random.default_rng(3)
# f = sum of a_j 1_[x_j, x_j + h], total length 1/2
J = 25; h = 0.5/J
xs = np.sort(rng.choice(np.arange(-400, 400), J, replace=False))*0.037; a = rng.normal(size=J)+1j*rng.normal(size=J)
fh = lambda s: np.sum(a*np.exp(-2j*np.pi*s*(xs+h/2))*h*np.sinc(s*h))
s0 = 0.731; v = 1.137; M = 200000
t = (np.arange(M)+0.5)/M; g = np.zeros(M, complex); cover = np.zeros(M, bool)
for xj, aj in zip(xs, a):
    for k in range(int(np.floor(xj/v))-1, int(np.floor((xj+h)/v))+2):
        y = v*(t+k); I = (y >= xj) & (y < xj+h); g[I] += aj*np.exp(-2j*np.pi*s0*y[I]); cover |= I
gh = np.fft.fft(g)/M*np.exp(-1j*np.pi*np.arange(M)/M)
err = max(abs(gh[m % M]*(np.exp(2j*np.pi*0) if m >= 0 else np.exp(1j*np.pi*(M)/M)*np.exp(0j)) - fh(s0+m/v)/v) for m in range(0, 60))
print("max error in g_v^(m) = v^{-1} f^(s0+m/v), m=0..59: %.2e;  |{g_v=0}| = %.4f >= 1-|E|/v = %.4f" % (err, 1-cover.mean(), 1-0.5/v))
def count(S, s0, v):       # S: array of intervals (l, r)
    lo = np.ceil((S[:, 0]-s0)*v-1e-12); hi = np.floor((S[:, 1]-s0)*v+1e-12)
    return np.maximum(hi-lo+1, 0).sum()
for name, S in {
    "one interval": np.array([[0.0, 40.0]]),
    "integers +- 0.05 (bad for v=1)": np.array([[k-0.05, k+0.05] for k in range(1, 401)]),
    "random 400 intervals of length 0.1": np.array([[u, u+0.1] for u in np.cumsum(rng.exponential(3, 400))+0.1*np.arange(400)]),
}.items():
    L = (S[:, 1]-S[:, 0]).sum(); s0 = S[len(S)//2].mean()
    for eta in (0.05, 0.2, 1.0):
        vs = 1+eta*(np.arange(4000)+0.5)/4000
        mean = np.mean([count(S, s0, v) for v in vs]); c = 1/(1+eta)
        def I(l, r):   # int dy/|y| over [l,r] minus (-c,c)
            r1 = 0
            if r > c: r1 += np.log(r/max(l, c)) if max(l, c) < r else 0
            if l < -c: r1 += np.log(-l/max(-r, c)) if max(-r, c) < -l else 0
            return r1
        bound = 1+(1+eta)*L+(1+eta)/eta*sum(I(l-s0, r-s0) for l, r in S)
        print("%-36s |Sigma|=%.1f eta=%.2f  count at v=1: %4d  mean over v: %7.2f  bound: %8.2f" % (name, L, eta, count(S, s0, 1.0), mean, bound))
