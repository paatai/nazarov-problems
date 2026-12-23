# Curated by Paata Ivanisvili
# Sanity check of the constant nu''(l)/2 in Claim 8 (b), m = 2.  Periodic field (torus, no boundary effect) with spectral density
# |xi|^(a-2) (1+|xi|^2)^((2-a)/2-k), variance 1.  phi(xi) -> nu''(l) as xi -> 0 is tested by regressing the count on
# T_eta = int (F_eta^2 - E F_eta^2), F_eta = part of F with frequencies |xi| <= eta; the coefficient should approach nu''(l)/2 as eta -> 0.
# LS count = components of {F > l} plus components of {F < l} on the torus.
import numpy as np, sys
from scipy.ndimage import label
a = float(sys.argv[1]); n = int(sys.argv[2]); h = float(sys.argv[3]); samples = int(sys.argv[4]); seed = int(sys.argv[5])
k = 4.5; rng = np.random.default_rng(seed)
xi = 2*np.pi*np.fft.fftfreq(n, h); X, Y = np.meshgrid(xi, xi, indexing='ij'); r2 = X**2 + Y**2; r2[0, 0] = np.inf
rho = r2**((a - 2)/2)*(1 + r2)**((2 - a)/2 - k); rho[0, 0] = 0
S = np.sqrt(rho/rho.sum())*n; W = (n*h)**2; r = np.sqrt(np.where(np.isinf(r2), 0, r2))
etas = [float(e) for e in sys.argv[6].split(",")]
def comps(mask):
    lab, c = label(mask)
    if c == 0: return 0
    p = list(range(c + 1))
    def find(u):
        while p[u] != u: p[u] = p[p[u]]; u = p[u]
        return u
    for u, v in set(zip(lab[0], lab[-1])) | set(zip(lab[:, 0], lab[:, -1])):
        if u and v:
            u, v = find(u), find(v)
            if u != v: p[u] = v; c -= 1
    return c
base = [0.0, 0.7]; d = 0.25; L = sorted({round(l + s*d, 6) for l in base for s in (-1, 0, 1)})
C = {l: [] for l in L}; T = {e: [] for e in etas}
for i in range(samples):
    Z = S*np.fft.fft2(rng.normal(size=(n, n)))/n
    F = np.fft.ifft2(Z*n).real; P = np.abs(Z)**2/n**2        # mean of F_eta^2 = sum of P over |xi| <= eta
    for e in etas: T[e].append(P[r <= e].sum()*W)
    for l in L: C[l].append(comps(F > l) + comps(F < l))
for l in base:
    N = np.array(C[round(l, 6)], float); m = {s: np.array(C[round(l + s*d, 6)], float)/W for s in (-1, 0, 1)}
    q = (m[1] - 2*m[0] + m[-1])/(2*d*d)
    print("a=%.2f side=%.0f l=%.1f  nu=%.5f  nu''/2=%.6f +- %.6f" % (a, n*h, l, N.mean()/W, q.mean(), q.std()/samples**.5), end='')
    for e in etas:
        t = np.array(T[e]); b = np.cov(N, t)[0, 1]/t.var(ddof=1); res = N - N.mean() - b*(t - t.mean())
        print("   eta=%.2f: %.6f +- %.6f" % (e, b, res.std()/t.std()/samples**.5), end='')
    print(flush=True)
