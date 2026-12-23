# Direct Monte Carlo for P{n(r)>=m}, P{n(r)<=m} at small r (validation of split.c).
import numpy as np, sys
from scipy.special import gammaln
r = float(sys.argv[1]); n_tot = int(float(sys.argv[2])); rng = np.random.default_rng(int(sys.argv[3]))
N = int(np.ceil((r+1)**2 + 6*(r+1) + 14)); L = 1024
k = np.arange(N+1); w = np.exp(k*np.log(r) - 0.5*gammaln(k+1.) - 0.5*r*r)
hist = np.zeros(N+2, dtype=np.int64); done = 0; B = 5000
while done < n_tot:
    z = (rng.standard_normal((B, N+1)) + 1j*rng.standard_normal((B, N+1)))/np.sqrt(2)
    g = np.fft.ifft(z*w, L, axis=1)
    d = np.angle(np.roll(g, -1, axis=1)*np.conj(g)).sum(axis=1)/(2*np.pi)
    n = np.rint(d).astype(int); hist += np.bincount(n, minlength=N+2)[:N+2]; done += B
p = hist/done
print("r", r, "samples", done, "mean", (p*np.arange(N+2)).sum(), "var", (p*np.arange(N+2)**2).sum()-(p*np.arange(N+2)).sum()**2)
for m in range(0, 14):
    lo = p[:m+1].sum(); hi = p[m:].sum()
    print(m, "log P{n<=m} = %.3f (+-%.3f)" % (np.log(lo) if lo > 0 else -np.inf, 1/np.sqrt(max(lo*done, 1))), " log P{n>=m} = %.3f (+-%.3f)" % (np.log(hi) if hi > 0 else -np.inf, 1/np.sqrt(max(hi*done, 1))))
