"""Paper audit 2 (version 2): numerical checks of Lemmas 6.2, 6.3 and 6.5 as written in main.tex.

(1) Lemma 6.2: the identity used in its proof,
      int_I |sum c_k e_{mu_k}|^2 = sum |c_k|^2 + (1/(2 pi i)) sum_{k != l} (b_k conj(b_l) - b'_k conj(b'_l)) / (mu_k - mu_l),
    b_k = c_k e(mu_k/2), b'_k = c_k e(-mu_k/2); the Montgomery-Vaughan bound |sum_{k!=l} b_k conj(b_l)/(mu_k-mu_l)| <= pi sum|b_k|^2
    for gaps >= 1; and the largest eigenvalue of the Gram matrix sinc(mu_k - mu_l) (<= 2, approached by gamma*Z, gamma -> 1+).
(2) Lemma 6.3 for V(z) = (1+z)/(1+z+d) * exp(-a(1+z)) * z^q, by direct quadrature on I against the radial integral.
(3) Lemma 6.5: ||v_d - 1||_2^2 = d/(2+d) and |v_d| <= 1 on the circle.
Usage: OMP_NUM_THREADS=1 nice -n 10 timeout 600 python3 lemmas_check.py > lemmas_check.txt
"""
import numpy as np
import mpmath as mp

rng = np.random.default_rng(11)
sinc = np.sinc

print("(1) Lemma 6.2")
for trial in range(4):
    n = 300
    mu = np.cumsum(1 + rng.exponential([0.01, 0.3, 1.0, 0.05][trial], n))
    c = rng.normal(size=n) + 1j * rng.normal(size=n)
    G = sinc(mu[:, None] - mu[None, :])
    lhs = np.real(np.conj(c) @ G @ c)
    b, bp = c * np.exp(1j * np.pi * mu), c * np.exp(-1j * np.pi * mu)
    D = mu[:, None] - mu[None, :]
    np.fill_diagonal(D, np.inf)
    Hb = np.sum(b[:, None] * np.conj(b)[None, :] / D)
    Hbp = np.sum(bp[:, None] * np.conj(bp)[None, :] / D)
    rhs = np.sum(np.abs(c) ** 2) + np.real((Hb - Hbp) / (2j * np.pi))
    print(f"  trial {trial}: identity |lhs-rhs|/lhs = {abs(lhs-rhs)/lhs:.1e};  |H(b)|/(pi sum|b|^2) = "
          f"{abs(Hb)/(np.pi*np.sum(np.abs(b)**2)):.4f}, |H(b')|/(pi sum|b'|^2) = {abs(Hbp)/(np.pi*np.sum(np.abs(bp)**2)):.4f};"
          f"  lhs/sum|c|^2 = {lhs/np.sum(np.abs(c)**2):.4f}")
for gamma in (1.2, 1.05, 1.01, 1.002):
    for n in (200, 1500):
        mu = gamma * np.arange(n)
        ev = np.linalg.eigvalsh(sinc(mu[:, None] - mu[None, :])).max()
        print(f"  mu = {gamma}*{{0..{n-1}}}: largest Gram eigenvalue = {ev:.5f}  (limit 2/gamma = {2/gamma:.5f})")

print("\n(2) Lemma 6.3: int_I e_s V  vs  (sin(pi s)/pi) int_0^1 r^(s-1) V(-r) dr")
mp.mp.dps = 20
for (d, a, q) in ((0.05, 0.7, 0), (0.2, 0.0, 3), (0.01, 2.0, 1)):
    V = lambda z: (1 + z) / (1 + z + d) * mp.exp(-a * (1 + z)) * z ** q
    for s in (0.37, 1.5, 3.81, 10.5):
        pts = [-0.5, -0.5 + d / 4, -0.25, 0, 0.25, 0.5 - d / 4, 0.5]
        lhs = mp.quad(lambda t: mp.exp(2j * mp.pi * s * t) * V(mp.exp(2j * mp.pi * t)), pts)
        rhs = mp.sin(mp.pi * s) / mp.pi * mp.quad(lambda r: r ** (s - 1) * V(-r), [0, 1 - 10 * d, 1 - d, 1])
        print(f"  d={d}, a={a}, q={q}, s={s}: |lhs-rhs| = {mp.nstr(abs(lhs-rhs), 3)}, |lhs| = {mp.nstr(abs(lhs), 5)}")

print("\n(3) Lemma 6.5")
for d in (1.0, 0.1, 0.01, 0.001):
    NG = 2 ** 22
    z = np.exp(2j * np.pi * np.arange(NG) / NG)
    v = (1 + z) / (1 + z + d)
    print(f"  d={d}: ||v-1||_2^2 = {np.mean(np.abs(v-1)**2):.10f}, d/(2+d) = {d/(2+d):.10f}, max|v| = {np.abs(v).max():.12f}")
