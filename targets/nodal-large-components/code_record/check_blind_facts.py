# Curated by Paata Ivanisvili
"""Third reading of blind_reconstruction_A.md: independent tests of the ingredients that constructor_A.md does not contain. Evidence only.

(1) Lemma 2.2, facts (a), (b): y = sqrt(sin t) h(t), h the colatitude part of a spherical harmonic of degree n and order m.
    (a) int_0^{9M/n} y^2 >= c (M/n) int_0^pi y^2 for |m|<=M, 9M/n<=pi/2;   (b) int_0^s y^2 <= C s int_0^pi y^2 for s<=pi/4.
(2) Lemma 2.2 on the sphere as a whole: norm of T = average over z in B(o,l) of pi(g_z) P_M pi(g_z)^{-1}; T is diagonal in the order j,
    with entries avg_z sum_{|m|<=M} |d^n_{jm}(|z|/n)|^2 (Wigner d-matrix, from the exponential of J_y). Claim: norm * l / M bounded.
(3) Lemma 2.2 in the plane: norm of the convolution operator on the circle with kernel (2J_1(l|xi|)/(l|xi|)) D_M, by its Fourier coefficients.
(4) Section 7: the two recursions imply Phi_{Kr} <= (1-delta/2) Phi_r: random search for a violation.
Run: nice -n 10 python3 check_blind_facts.py > check_blind_facts.out"""
import numpy as np
from scipy.special import j1, sph_harm_y
from scipy.linalg import eigh

rng = np.random.default_rng(3)
mina, maxb = 9e9, 0
for n in (20, 60, 150, 300):
    t = (np.arange(40000) + .5) * np.pi / 40000
    dt = np.pi / 40000
    for m in list(range(0, min(n, 40) + 1)) + [n // 2, n - 1, n]:
        y2 = np.sin(t) * np.abs(sph_harm_y(n, m, t, 0.0)) ** 2
        tot = y2.sum() * dt
        F = np.cumsum(y2) * dt / tot
        for M in {max(m, 1), max(m, 1) + 1, 2 * max(m, 1), 5 * max(m, 1)}:
            if 9 * M / n <= np.pi / 2:
                mina = min(mina, F[min(int(9 * M / n / dt), len(F) - 1)] / (M / n))
        k = t <= np.pi / 4
        maxb = max(maxb, (F[k] / t[k]).max())
print("(1) min of (a)-ratio: %.3f (must stay > 0); max of (b)-ratio: %.3f (must stay bounded)" % (mina, maxb))

for n in (40, 100):
    d = 2 * n + 1
    mm = np.arange(-n, n + 1)
    off = 0.5 * np.sqrt(n * (n + 1) - mm[:-1] * (mm[:-1] + 1.0))
    Jy = np.zeros((d, d), complex)
    Jy[np.arange(1, d), np.arange(d - 1)] = -1j * off
    Jy[np.arange(d - 1), np.arange(1, d)] = 1j * off
    w, V = eigh(Jy)
    for M in (1, 3, 8):
        for l in (8, 20, n / 2):
            rad = l * np.sqrt((np.arange(200) + .5) / 200)              # uniform in the (nearly flat) disc
            wt = np.sin(rad / n) / (rad / n); wt /= wt.sum()
            sel = np.abs(mm) <= M
            e = np.zeros(d)
            for r, q in zip(rad, wt):
                D = (V * np.exp(-1j * w * r / n)) @ V.conj().T
                e += q * (np.abs(D[:, sel]) ** 2).sum(1)
            print("(2) sphere n=%3d M=%d l=%5.1f: norm %.4f, norm*l/M = %.3f" % (n, M, l, e.max(), e.max() * l / M))
for M in (1, 5, 20, 80):
    for l in (10, 40, 160, 640):
        N = 1 << 15
        th = np.arange(N) * 2 * np.pi / N
        x = l * 2 * np.abs(np.sin(th / 2))
        J = np.where(x > 1e-9, 2 * j1(np.maximum(x, 1e-9)) / np.maximum(x, 1e-9), 1.0)
        D = 1 + 2 * sum(np.cos(m * th) for m in range(1, M + 1))
        ev = np.fft.fft(J * D).real / N
        if l in (10, 640): print("(3) plane M=%2d l=%3d: norm %.4f, norm*l/M = %.3f" % (M, l, np.abs(ev).max(), np.abs(ev).max() * l / M))

worst = 0
for _ in range(400000):
    C6 = np.exp(rng.uniform(0, 5)); dl = rng.uniform(0, 1 / 16)
    A, L = np.exp(rng.uniform(-6, 2)), np.exp(rng.uniform(-10, 2))
    L = min(L, A)
    if rng.random() < .5: L2 = (1 - dl) * L
    elif L <= A / (4 * C6): L2 = L
    else: continue
    A2 = C6 * L + A / 4
    es = dl / (2 * C6)
    worst = max(worst, (L2 + es * A2) / ((1 - dl / 2) * (L + es * A)))
print("(4) max of Phi_{Kr}/((1-delta/2) Phi_r) over random admissible data: %.6f (must be <= 1)" % worst)
