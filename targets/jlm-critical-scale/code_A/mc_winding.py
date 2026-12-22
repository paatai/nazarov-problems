# Curated by Paata Ivanisvili
# Evidence only (no proof uses it): Monte Carlo estimate of Lambda_r(theta) = r^{-1} log E exp(theta (n(r)-r^2)),
# n(r) = number of zeros of the Gaussian entire function in |z|<r, computed as the winding number of
# g(phi) = sum_k zeta_k sqrt(lambda_k) exp(i k phi), lambda_k = e^{-r^2} r^{2k}/k!.
import numpy as np, sys, math
from scipy.special import gammaln
rng = np.random.default_rng(20261222)
thetas = [0.25, 0.5, 1.0, 1.5]
c1 = 2.6123753486854883/(4*math.sqrt(math.pi))
def run(r, nsamp, batch=2000):
    kmin = max(0, int(r*r-9*r)); kmax = int(r*r+9*r)+5
    k = np.arange(kmin, kmax+1)
    loglam = -r*r + 2*k*math.log(r) - gammaln(k+1)
    a = np.exp(0.5*loglam)
    M = 1
    while M < 80*r: M *= 2
    shift = k - int(r*r)
    X = []
    done = 0
    while done < nsamp:
        z = (rng.standard_normal((batch, len(k))) + 1j*rng.standard_normal((batch, len(k))))/math.sqrt(2)
        buf = np.zeros((batch, M), dtype=complex)
        buf[:, shift % M] = z*a
        g = np.fft.ifft(buf, axis=1)*M
        ratio = np.roll(g, -1, axis=1)/g
        w = np.angle(ratio).sum(axis=1)/(2*math.pi)
        X.append(np.rint(w) + int(r*r) - r*r)
        done += batch
    X = np.concatenate(X)
    print(f"r={r} samples={len(X)} mean={X.mean():.4f} var/r={X.var()/r:.4f} (c1={c1:.4f})")
    for th in thetas:
        for s in (1, -1):
            y = np.exp(s*th*X)
            m = y.mean(); se = y.std()/math.sqrt(len(X))
            print(f"   theta={s*th:+.2f}  Lambda_r={math.log(m)/r:.4f} +- {se/m/r:.4f}   c1 theta^2/2={c1*th*th/2:.4f}")
for r, ns in ((5, 200000), (10, 200000), (20, 100000), (40, 40000)):
    run(r, ns)
