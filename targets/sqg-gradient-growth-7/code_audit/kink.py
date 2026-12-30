# Curated by Paata Ivanisvili
# N165 audit, own test of Proposition 2.1 (kink) and of the stability inequality J(h) >= 0 (Lemma 3.1 without weight).
# Torus of periods 2D (x1) and 2P (x2); functions odd in x1 and in x2; in x2 the kink at 0 is followed by the reflected antikink at P.
import numpy as np
F = lambda s: np.sign(s) * np.minimum(1, np.maximum(abs(s) - 1, 0))
Phi = lambda s: np.where(abs(s) <= 1, 0, np.where(abs(s) <= 2, .5 * (abs(s) - 1) ** 2, abs(s) - 1.5))
def run(D, P, n1, n2, rng):
    x1 = (np.arange(n1) - n1 // 2) * 2 * D / n1; x2 = (np.arange(n2) - n2 // 2) * 2 * P / n2
    K = np.hypot(*np.meshgrid(np.pi / D * np.fft.fftfreq(n1, 1 / n1), np.pi / P * np.fft.fftfreq(n2, 1 / n2), indexing="ij"))
    inv = np.where(K > 0, 1 / np.where(K > 0, K, 1), 0)
    L = lambda f, m: np.real(np.fft.ifft2(np.fft.fft2(f) * m))
    sg = lambda x, per: np.where((abs(x) < 1e-9) | (abs(abs(x) - per) < 1e-9), 0, np.sign(x))
    S = sg(x1, D)[:, None] * sg(x2, P)[None, :]
    def sym(f):                                                                  # exact oddness in x1 and in x2
        f = .5 * (f - np.roll(f[::-1], 1, 0)); return .5 * (f - np.roll(f[:, ::-1], 1, 1))
    psi = sym(L(S, inv))
    for it in range(4000):
        new = sym(L(F(psi), inv)); d = abs(new - psi).max(); psi = new
        if d < 1e-11: break
    i0, j0 = n1 // 2, n2 // 2; h1 = 2 * D / n1; h2 = 2 * P / n2
    d1 = (psi[i0 + 1] - psi[i0 - 1]) / (2 * h1)                                   # phi_*(x2)
    q1 = slice(i0, i0 + n1 // 4 + 1); q2 = slice(j0, j0 + n2 // 4)               # 0<x1<D/2, 0<x2<P/2
    print("D=%g P=%g grid %dx%d: %d iterations, max psi %.3f, sup|psi_{n+1}-psi_n| %.1e" % (D, P, n1, n2, it, psi.max(), d))
    print("   strain sigma = %.4f; min d2 psi on H (|x2|<P/2) %.1e; min d1 psi on Q' %.1e; min phi_*' (|x2|<P/2) %.1e; Theta_*=1 somewhere: %s"
          % ((d1[j0 + 1] - d1[j0 - 1]) / (2 * h2), np.diff(psi[i0 + 1:i0 + n1 // 2, j0 - n2 // 4:j0 + n2 // 4], axis=1).min(), np.diff(psi[q1, q2], axis=0).min(), np.diff(d1[j0 - n2 // 4:j0 + n2 // 4]).min(), bool((F(psi) > .999).any())))
    worst = 9e9; dA = h1 * h2                                                     # J(h)/(1/2 int h Lambda h) for many h odd in x1
    X1, X2 = np.meshgrid(x1, x2, indexing="ij"); odd = lambda f: .5 * (f - np.roll(f[::-1], 1, 0))
    for k in range(400):
        kind = rng.integers(4)
        if kind == 0: h = np.roll(psi, rng.integers(-n2 // 16, n2 // 16 + 1), 1) - psi                              # translates: J should be ~0
        elif kind == 1: h = odd(np.exp(-((X1 - rng.uniform(0, D)) ** 2 + (X2 - rng.normal() * P / 6) ** 2) / rng.uniform(.3, D / 2) ** 2)) * rng.normal() * rng.choice([.1, 1, 5])
        elif kind == 2: h = rng.normal() * rng.choice([.3, 1, 4]) * np.sin(np.pi * X1 / D) * np.exp(-(X2 / rng.uniform(1, P / 3)) ** 2)
        else: h = -psi * np.exp(-((X2 - rng.normal() * 3) / rng.uniform(1, P / 3)) ** 2) * rng.uniform(.2, 2)
        q = .5 * (h * L(h, K)).sum() * dA; J = q - (Phi(psi + h) - Phi(psi) - F(psi) * h).sum() * dA
        if q > 1e-9: worst = min(worst, J / q)
    print("   min J(h)/(1/2 int h Lambda h) over 400 trial functions: %.4f" % worst, flush=True)
rng = np.random.default_rng(11)
run(16, 80, 256, 1280, rng); run(32, 128, 384, 1536, rng)
