# Stress test of the decomposition F=F1+F2, of Lemma 3.2 and of Lemma 4 in finite dimension.
# Stationary Gaussian sequences on Z/n; rho_0 = Lebesgue (white noise, covariance delta >= 0), spectral density in [c1,c2].
# Low frequencies carry c1, high ones c2: sums over neighbouring blocks are negatively correlated.
import numpy as np
from scipy.stats import norm

rng = np.random.default_rng(1)


def eta(k, q, th):
    C = 1 / (1 - np.sqrt(1 - th)); w = q
    for _ in range(k - 1):
        w = w / 2 * (q * w / 2) ** C
    return w


n, N = 64, 400000
f = np.fft.fftfreq(n)
for c1, c2, cut in [(0.05, 1.0, 0.1), (0.2, 1.0, 0.25), (0.5, 1.0, 0.25)]:
    dens = np.where(np.abs(f) < cut, c1, c2)
    th = c1 / c2
    K = np.real(np.fft.ifft(dens))
    C = np.array([[K[(i - j) % n] for j in range(n)] for i in range(n)])
    # maximal correlation between H and H_2: largest root of Sigma_2 v = lambda Sigma v  (Sigma_2 = Sigma - c1 I)
    lam = np.max(np.real(np.fft.fft(K)) * 0 + (dens - c1) / dens)
    z = rng.standard_normal((N, n))
    F1 = np.sqrt(c1) * z
    w = np.fft.fft(rng.standard_normal((N, n)), axis=1) * np.sqrt(dens - c1)
    F2 = np.real(np.fft.ifft(w, axis=1))
    F = F1 + F2
    err = np.abs(np.cov(F[:, :6].T) - C[:6, :6]).max()
    # increasing events: block sums above a level, k blocks; monotone nonlinear ones: a run of positive signs
    L = n // 4
    B = np.stack([F[:, i * L:(i + 1) * L].sum(axis=1) for i in range(4)], axis=1)
    sd = B.std(axis=0)
    out = []
    for t in (0.0, 1.0):
        E = B > t * sd
        q = E.mean(axis=0).min()
        for k in (2, 3, 4):
            p = E[:, :k].all(axis=1).mean()
            out.append("t=%.0f k=%d: P=%.2e, product=%.2e, bound eta=%.1e" % (t, k, p, np.prod(E[:, :k].mean(axis=0)), eta(k, q, th)))
            assert p >= eta(k, q, th)
    # Lemma 3.2 with the most anti-correlated choice: A={B0>a sd}, Phi={sum of F2 over block 0 < -b}
    S2 = F2[:, :L].sum(axis=1); r = np.sqrt(1 - th); Cth = 1 / (1 - r)
    chk = []
    for a in (0.0, 0.5, 1.0):
        for b in (0.0, 0.5, 1.0):
            A, Ph = B[:, 0] > a * sd[0], S2 < -b * S2.std()
            chk.append((A & Ph).mean() / (A.mean() * Ph.mean()) ** Cth)
    print("c1/c2=%.2f: cov error %.3f, sup corr(H,H2)^2=%.3f <= 1-theta=%.3f, corr(B0,B1)=%.3f" % (th, err, lam, 1 - th, np.corrcoef(B[:, 0], B[:, 1])[0, 1]))
    print("   " + "\n   ".join(out))
    print("   Lemma 3.2: min over 9 cases of P(A n Phi)/(P(A)P(Phi))^C = %.2e (must be >= 1)" % min(chk))
    assert min(chk) >= 1
# sharpness of the exponent in Lemma 3.2: corr(X,Y)=r, A={X>a}, Phi={Y<-a}; ratio of logarithms -> 1 as a grows
from scipy.integrate import quad
for r in (0.5, 0.8):
    row = []
    for a in (1.0, 2.0, 4.0, 8.0):
        # log P(X>a, Y<-a) = log int_a^oo phi(x) Phi((-a - r x)/sqrt(1-r^2)) dx, scaled by the value at x=a
        lg = lambda x: norm.logpdf(x) + norm.logcdf((-a - r * x) / np.sqrt(1 - r * r))
        m = lg(a)
        v = m + np.log(quad(lambda x: np.exp(lg(x) - m), a, a + 12)[0])
        row.append("%.3f" % (v / (2 * norm.logcdf(-a) / (1 - r))))
    print("exponent test r=%.1f, a=1,2,4,8: log P(A n Phi) / log (P P)^{1/(1-r)} = %s (<=1, tends to 1)" % (r, row))
