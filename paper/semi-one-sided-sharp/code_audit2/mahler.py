# Curated by Paata Ivanisvili
# |c_n| <= binom(N,n) exp(int log|f|) for f = sum_{n<=N} c_n e(m_n t), m_0<...<m_N (Akhtari-Vaaler, Cor. 1.1): random test,
# and comparison with Theorem A, where only the negative frequencies are counted.
import numpy as np
from math import comb
rng = np.random.default_rng(7); G = 1 << 16; t = np.arange(G)/G; worst = 0
for trial in range(600):
    N = rng.integers(1, 8); m = np.sort(rng.choice(np.arange(-300, 301), N+1, replace=False))
    c = (rng.normal(size=N+1)+1j*rng.normal(size=N+1))*np.exp(rng.normal(size=N+1)*2)
    f = sum(c[i]*np.exp(2j*np.pi*((m[i]*np.arange(G)) % G)/G) for i in range(N+1))
    M = np.exp(np.mean(np.log(np.abs(f)+1e-300)))
    worst = max(worst, max(abs(c[i])/(comb(N, i)*M) for i in range(N+1)))
print('largest |c_n|/(binom(N,n) M(f)) over 600 random sparse sums: %.4f (must be <= 1)' % worst)
# with an infinite H^2 part the number of all frequencies is useless: f = z^{-1}(1 + ... ) example e^{-tz}/z
for T in (2., 5., 10., 20.):
    z = np.exp(2j*np.pi*t); f = np.exp(-T*z)/z
    print('t=%4.0f: f=e^{-tz}/z, n=1: |f^(0)|=t=%.1f, int log|f|=%.3f, int log^+|f|=%.3f' % (T, abs(np.mean(f)), np.mean(np.log(abs(f))), np.mean(np.maximum(np.log(abs(f)), 0))))
