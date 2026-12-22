# Curated by Paata Ivanisvili
# Numerical checks of formulas in main.tex. Evidence only; no proof depends on them.
#   1  Section 4.3: Sigma_N, and the constants in (1.3)
#   2  Section 4.6: the estimates (i), (ii), (iii) for the critical process
#   3  Section 4.7: periodicity of |sigma(z)| exp(-pi|z|^2/(2H^2)), and positivity of the kernel
#      C_H^2 K_S(z,w) - delta sigma(z) conj(sigma(w)) exp(delta z conj(w))
#   4  Section 8.4: the constant in the density of the zeros, formula (8.4)
import numpy as np
from math import lgamma, log, pi, sqrt
from scipy.special import gammaln, gammainc, logsumexp

def lf(n):
    return lgamma(n + 1)

print('1. (log Sigma_N - N log N - N(log 2pi - 1))/N')
for N in (10, 100, 1000, 4000):
    k = np.arange(0, N - 1)
    a = N - N * log(N) + gammaln(k + 1) + np.log(gammainc(k + 1, N))
    b = (k + 1 - N) * log(N) - np.log(N - 1 - k)
    S = sum(lf(j) for j in range(N)) + N * N / 2 + lf(N - 1) + np.logaddexp(a, b).sum()
    print('   N=%5d  %.5f' % (N, (S - N * log(N) - N * (log(2 * pi) - 1)) / N))
g = 0.5772156649015329
print('   (log 2pi - 1 - gamma)/pi = %.6f,  (log 2pi - gamma)/pi = %.6f' % ((log(2 * pi) - 1 - g) / pi, (log(2 * pi) - g) / pi))

print('2. critical process: (value - main term)/log N')
for N in (10, 50, 200, 1000, 5000):
    n = N - 1
    k = np.arange(0, N)
    lg = gammaln(k + 1)
    A = N - N * log(N)
    a = A + lg + np.log(gammainc(k + 1, N))
    p = k - N + 1
    b = np.where(p == 0, log(log(4.0)), 0.0)
    m = p != 0
    b[m] = p[m] * log(N) + np.log1p(-np.exp(p[m] * log(4.0))) - np.log(-p[m])
    lh = np.logaddexp(a, b)                      # log(h'_k/pi)
    S = sum(lf(j) for j in range(N)) + N * N / 2 + lf(n) + lh[:n].sum()
    i1 = (S - N * log(N) - N * (log(2 * pi) - 1)) / log(N)
    i2 = (lh[n] + logsumexp(lg - lh) - (N * log(N) - N)) / log(N)
    i3 = []
    for y in (0.01 * N, 0.5 * N, 0.9 * N, N):
        ts = np.linspace(N, 4 * N, 2001)
        if y < N:
            ts = np.concatenate([np.linspace(y, N, 2001), ts[1:]])
        def total(t):
            if t <= N:
                return np.exp(A + lg[:n] + np.log(np.maximum(gammainc(k[:n] + 1, t), 1e-300)) - lh[:n]).sum()
            q = k[:n] - N + 1
            tail = q * log(N) + np.log(-np.expm1(q * np.log(t / N))) - np.log(-q) if t > N else -np.inf
            return np.exp(np.logaddexp(A + lg[:n] + np.log(gammainc(k[:n] + 1, N)), tail) - lh[:n]).sum()
        v = np.array([total(t) for t in ts]) / ts
        I = float(np.sum((v[1:] + v[:-1]) / 2 * np.diff(ts)))
        i3.append((0.5 * (n * log(4 * N) - I) - y / 2 - 0.5 * (N * log(N) - N)) / log(N))
    print('   N=%5d  (i) %.3f (bounded below)  (ii) %.3f (bounded above)  (iii) %s (bounded below)' % (N, i1, i2, ' '.join('%.3f' % x for x in i3)))

print('3. the sigma function of the lattice H Z^2')
rng = np.random.default_rng(1)
def theta1(u, q):
    j = np.arange(0, 12)
    return 2 * sum((-1) ** i * q ** ((i + 0.5) ** 2) * np.sin((2 * i + 1) * u) for i in j)
q = np.exp(-pi)
th1p = 2 * sum((-1) ** i * q ** ((i + 0.5) ** 2) * (2 * i + 1) for i in range(12))
for H in (3.0, 4.0):
    sig = lambda z: H / (pi * th1p) * np.exp(pi * z ** 2 / (2 * H ** 2)) * theta1(pi * z / H, q)
    kap = lambda z: abs(sig(z)) * np.exp(-pi * abs(z) ** 2 / (2 * H ** 2))
    z = rng.uniform(0, H, 200) + 1j * rng.uniform(0, H, 200)
    err = max(np.max(abs(kap(z + H * (a + 1j * b)) / kap(z) - 1)) for a in (-1, 0, 1, 2) for b in (-1, 0, 1, 2))
    x = np.linspace(0, H, 401)
    CH = kap(x[:, None] + 1j * x[None, :]).max()
    delta = 1 - pi / H ** 2
    S = np.array([H * (a + 1j * b) for a in range(-1, 2) for b in range(-1, 2)])
    K = lambda u, v: np.exp(u[:, None] * v[None, :].conj() - abs(u[:, None]) ** 2 / 2 - abs(v[None, :]) ** 2 / 2)
    low = []
    for _ in range(50):
        w = rng.uniform(-1.3 * H, 1.3 * H, 25) + 1j * rng.uniform(-1.3 * H, 1.3 * H, 25)
        KS = K(w, w) - K(w, S) @ np.linalg.solve(K(S, S), K(S, w))
        s = sig(w) * np.exp(-abs(w) ** 2 / 2)
        M = CH ** 2 * KS - delta * s[:, None] * s[None, :].conj() * np.exp(delta * w[:, None] * w[None, :].conj())
        low.append(np.linalg.eigvalsh((M + M.conj().T) / 2)[0])
    print('   H=%.0f  relative error of the periodicity %.1e,  C_H=%.4f,  smallest eigenvalue %.1e' % (H, err, CH, min(low)))

print('4. (log of the constant + r^4 kappa_beta)/(r^2 log r), should stay bounded')
for beta in (2.0, 3.0, 5.0):
    out = []
    for r in (10, 30, 100):
        N = round(beta * r * r)
        b = N / r ** 2
        c = -lf(N) - N * log(pi) + N * (N + 1) * log(r) + sum(lf(k) for k in range(N)) - N * lf(N)
        out.append((c + r ** 4 * b * b * (0.5 * log(b) - 0.25)) / (r * r * log(r)))
    print('   beta=%.0f  %s' % (beta, ' '.join('%.3f' % x for x in out)))
