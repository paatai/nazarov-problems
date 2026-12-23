# Unit tests on random samples:
#  Lemma 1: if n(r)=m then A_r <= A_{sqrt m} - (r^2/2) psi(m/r^2)          (deterministic consequence of Jensen's formula)
#  Lemma 5: on Omega_m (sampled exactly) the number of zeros in |z|<r is m
import numpy as np
from scipy.special import gammaln, xlogy
rng = np.random.default_rng(7)
psi = lambda x: xlogy(x, x) - x + 1
def g(z, t, L):                                    # values of e^{-t^2/2}F(t e^{i th}) on L points (up to nothing)
    k = np.arange(z.shape[1]); w = np.exp(k*np.log(t) - 0.5*gammaln(k+1.) - t*t/2)
    return np.fft.ifft(z*w, L, axis=1)*L
def A(z, t, L=4096): return np.log(np.abs(g(z, t, L))).mean(axis=1)
def n(z, t, L=4096):
    v = g(z, t, L); return np.rint(np.angle(np.roll(v, -1, axis=1)*np.conj(v)).sum(axis=1)/(2*np.pi)).astype(int)
worst = 1e9; cnt = 0
for r in (1.5, 2.3, 3.1, 4.7):
    N = int((r+3)**2+8*(r+3)+20); z = (rng.standard_normal((400, N))+1j*rng.standard_normal((400, N)))/np.sqrt(2)
    nn = n(z, r); Ar = A(z, r)
    for i in range(len(nn)):
        m = nn[i]
        if m == 0 or m == r*r: continue
        gap = A(z[i:i+1], np.sqrt(m))[0] - 0.5*r*r*psi(m/(r*r)) - Ar[i]      # must be >= 0
        worst = min(worst, gap); cnt += 1
print("Lemma 1: samples", cnt, " min of (A_rho - s_0 - A_r) =", worst, "(must be >= 0 up to quadrature error)")
bad = 0; tot = 0
for r, m in ((3., 0), (3., 4), (3., 20), (5., 40), (5., 12), (6., 80)):
    N = int(max(m, r*r)+12*np.sqrt(max(m, r*r))+40); k = np.arange(N); ll = 2*k*np.log(r)-gammaln(k+1.)
    with np.errstate(divide='ignore', over='ignore'):
        t2 = np.where(k == m, np.inf, np.exp(np.minimum(ll[m]-ll, 700))/(16*np.where(k == m, 1, (k-m)).astype(float)**4))
    for _ in range(200):
        u = rng.random(N)
        with np.errstate(over='ignore', invalid='ignore'):
            q = -np.log1p(-u*(-np.expm1(-t2)))      # |zeta_k|^2 conditioned to be <= t_k^2
        q[m] = 1 - np.log(rng.random())             # |zeta_m|^2 conditioned to be >= 1
        z = np.sqrt(q)*np.exp(2j*np.pi*rng.random(N)); tot += 1
        bad += (n(z[None, :], r)[0] != m)
print("Lemma 5: samples", tot, " cases with n(r) != m:", bad)
