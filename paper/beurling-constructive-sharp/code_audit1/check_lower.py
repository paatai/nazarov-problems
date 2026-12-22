# Curated by Paata Ivanisvili
# Numerical test of the construction in the proof of Theorem 5 (Section 8), as printed in the paper.
# Evidence only; the proof is checked by hand in the report.
import numpy as np
from math import lgamma

A, B = 2.0, 3.0
cA = 1 / (100 * B)


def run(name, lam, n0, L1, J=2 ** 17):
    n = np.arange(n0, 4000000)
    ln = lam(n)
    S = np.sum(np.minimum(np.minimum(ln, L1), n) / n.astype(float) ** 2) + L1 / 4e6
    assert ln[0] >= 5 and S <= cA, (ln[0], S, cA)
    n0p = (n0 + 1) // 2
    k = np.arange(n0p, J // 2)
    lamp = B * lam(np.maximum(k, n0))
    m_n = np.minimum(lamp, B * L1)
    Sp = np.sum(np.minimum(m_n, k) / k.astype(float) ** 2)
    M = np.ceil(2 * m_n + 3 * np.log(k)).astype(int)
    a = np.repeat(np.e / k, np.diff(np.concatenate([[0], M])))
    # Fourier coefficients of g (factors beyond J/2 are close to 1 and only finitely many are missing)
    freq = np.arange(0, J // 2)
    lg = np.zeros(J // 2)
    sg = np.ones(J // 2)
    for aj in a:
        v = np.sinc(aj * freq / np.pi)
        sg *= np.sign(v)
        lg += np.log(np.abs(v) + 1e-300)
    gh = sg * np.exp(lg) / (2 * np.pi)
    big = np.nonzero(lamp > B * L1)[0]
    N = k[big[0]] if len(big) else J // 2 - 1
    gh[N:] = 0
    c = np.zeros(J, dtype=float)
    c[:J // 2] = gh
    c[-(J // 2 - 1):] = gh[1:][::-1]
    x = 2 * np.pi * np.arange(J) / J
    g1 = np.fft.fft(c).real
    f0 = g1 / np.abs(g1).max()
    m = int(np.ceil(8 * B * L1))
    kk = m // 4
    y = np.cos(x / 2) ** 2
    q = np.zeros(J)
    with np.errstate(divide='ignore'):
        ly, l1y = np.log(y), np.log1p(-np.minimum(y, 1 - 1e-300))
    for j in range(kk, m + 1):
        t = lgamma(m + 1) - lgamma(j + 1) - lgamma(m - j + 1) + j * ly + ((m - j) * l1y if j < m else 0)
        q += np.exp(t)
    F = f0 * q
    f = F / np.abs(F).max()
    ch = np.abs(np.fft.fft(f)) / J
    worst = -np.inf
    tail = np.concatenate([2 * np.cumsum(ch[1:J // 2][::-1])[::-1], [0]])  # tail[i] = sum_{|k|>i}
    for nn in np.unique(np.geomspace(n0, J // 2 - 10, 400).astype(int)):
        ln_ = lam(np.array([nn]))[0]
        if ln_ > 25:
            break
        worst = max(worst, np.log(tail[nn] + 1e-300) + ln_)
    ratios = []
    for L in np.linspace(5, 30, 26):
        mes = 2 * np.pi * np.mean(np.abs(f) <= np.exp(-L))
        ratios.append(mes / np.exp(-L / L1))
    print('%-22s n0=%d L1=%.1f S(L1)=%.5f<=c(A)=%.5f S\'=%.4f<=0.1  1-||F||=%.1e  max(log tail_n + lambda_n)=%.2f (<=0)  min |L_L|/exp(-L/L1)=%.2f (>=1)'
          % (name, n0, L1, S, cA, Sp, 1 - np.abs(F).max(), worst, min(ratios)))


run('5 sqrt(n/n0)', lambda n: 5 * np.sqrt(n / 4000.0), 4000, 6.0)
run('n/800', lambda n: n / 800.0, 4000, 5.5)
run('constant 5', lambda n: np.full(np.shape(n), 5.0), 3500, 7.0)
