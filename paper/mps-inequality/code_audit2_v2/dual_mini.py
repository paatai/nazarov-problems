"""Paper audit 2 (version 2): a third, compact implementation of the dual function T of Proposition 6.7,
written from the formulas of Lemma 6.4, Lemma 6.5 and Proposition 6.7 of main.tex.

Grid of NG points on the circle; h_j = |f_j|^natural by FFT (keep the mean, double the positive frequencies);
g_j = exp(-eta sum_{r>j} h_r); phi_j = (1+z)/(1+z+delta_j), delta_j = eps^2 2^-j; T = sum_j f_j g_j phi_j.
Pairings int_I e_mu T = sum_k That(k) sinc(mu + k) with sinc(x) = sin(pi x)/(pi x), directly from the coefficients.
Usage: OMP_NUM_THREADS=1 nice -n 10 timeout 600 python3 dual_mini.py > dual_mini.txt
"""
import numpy as np
from scipy.signal import fftconvolve

KAPPA = 2 + np.sqrt(2)


def dual(G, R, u, eta, eps, NG):
    t = np.arange(NG) / NG
    z = np.exp(2j * np.pi * t)
    jj = np.floor(np.log2(R)).astype(int)
    levels = sorted(set(jj))
    f, h = {}, {}
    for j in levels:
        F = np.zeros(NG, complex)
        sel = jj == j
        np.add.at(F, (-G[sel]) % NG, u[sel] / R[sel])
        f[j] = np.fft.ifft(F) * NG
        c = np.fft.fft(np.abs(f[j])) / NG
        H = np.zeros(NG, complex)
        H[0] = c[0]
        H[1:NG // 2] = 2 * c[1:NG // 2]
        h[j] = np.fft.ifft(H) * NG
    T = np.zeros(NG, complex)
    tail = np.zeros(NG, complex)
    for j in reversed(levels):
        g = np.exp(-eta * tail)
        phi = 1.0 if eps == 0 else (1 + z) / (1 + z + eps ** 2 * 2.0 ** (-j))
        T += f[j] * g * phi
        tail += h[j]
    return T, np.fft.fft(T) / NG


def coeffs_from(That, kmin, NG):
    """c[q] = That(kmin + q) for kmin + q in [kmin, NG/2)."""
    ks = np.arange(kmin, NG // 2)
    return That[ks % NG]


def up_leak(That, nm, theta, L, NG):
    c = coeffs_from(That, -nm, NG)
    Q = len(c)
    b = np.sinc(theta + np.arange(L + Q))
    conv = fftconvolve(b, c[::-1])
    X = conv[np.arange(1, L + 1) + Q - 1]
    return np.sum(np.abs(X))


def pair_points(That, nm, sig, NG, chunk=8192):
    c = coeffs_from(That, -nm, NG)
    ks = np.arange(-nm, NG // 2)
    out = np.zeros(len(sig), complex)
    for s0 in range(0, len(ks), chunk):
        kk, cc = ks[s0:s0 + chunk], c[s0:s0 + chunk]
        out += np.sinc(sig[:, None] + kk[None, :]) @ cc
    return out


def report(name, G, R, u, eta, eps, NG, theta_up=None, L_up=None, sig=None):
    T, That = dual(G, R, u, eta, eps, NG)
    E = 1 / (1 - np.exp(-eta))
    own = np.max(R * np.abs(That[(-G) % NG] - u / R))
    s = f"{name}: sup={np.abs(T).max():.3f} (E={E:.2f}) own={own:.4f} (bound {4*KAPPA*eta+2*np.sqrt(2)*eps:.3f})"
    if theta_up is not None:
        Lup = (1 / eps ** 2 + 2 * np.log(1 / eps) + 2.47) / np.pi * abs(np.sin(np.pi * theta_up))
        s += f" up(theta={theta_up}, {L_up} pts)={up_leak(That, G.max(), theta_up, L_up, NG):.4f} (bound {Lup:.3f})"
    if sig is not None:
        Y = pair_points(That, G.max(), sig, NG)
        T0 = np.array([np.sum(u / R * np.sinc(sg - G)) for sg in sig])
        Ld = 0.8420 + 2 * KAPPA * (KAPPA * eta + eps / np.sqrt(2))
        s += (f" down({len(sig)} pts)={np.sum(np.abs(Y)):.4f} (bound {Ld:.3f}); T0 part {np.sum(np.abs(T0)):.4f},"
              f" D part {np.sum(np.abs(Y - T0)):.4f}")
    print(s, flush=True)


if __name__ == "__main__":
    print("Checks of Remark 6.11 with an independent implementation")
    G = np.arange(1, 65)
    report("alt, eta=0.0171, eps=0.122, run {1..64}, l=0", G, np.arange(1, 65.0), (-1.0) ** G + 0j,
           0.0171, 0.122, 2 ** 17, theta_up=0.5, L_up=2 ** 15)
    G = np.arange(1, 513)
    report("u=1, eta=0.0171, eps=0.122, run {1..512}, l=0", G, np.arange(1, 513.0), np.ones(512, complex),
           0.0171, 0.122, 2 ** 18)
    G = np.arange(0, 16384)
    report("alt, eta=0.0335, eps=0, run {0..16383}, l=500, 500 pts in 1/2+Z below", G, 500 + np.arange(1, 16385.0),
           (-1.0) ** G + 0j, 0.0335, 0.0, 2 ** 19, sig=-0.5 - np.arange(1, 501.0))
    print("\nRandom unimodular phases, eta=0.03, eps=0.25, run {1..64}, l=0, frequencies 1/2+Z above (Remark 6.11 says"
          " 'upward leakage at most 0.117 for runs of length at least 32')")
    for seed in range(6):
        rng = np.random.default_rng(100 + seed)
        G = np.arange(1, 65)
        u = np.exp(2j * np.pi * rng.random(64))
        report(f"  seed {100+seed}", G, np.arange(1, 65.0), u, 0.03, 0.25, 2 ** 17, theta_up=0.5, L_up=2 ** 15)
    print("\nSame, run {1..32} with 32 and with 2^15 frequencies above")
    for seed in range(3):
        rng = np.random.default_rng(200 + seed)
        G = np.arange(1, 33)
        u = np.exp(2j * np.pi * rng.random(32))
        report(f"  seed {200+seed}, 32 above", G, np.arange(1, 33.0), u, 0.03, 0.25, 2 ** 17, theta_up=0.5, L_up=32)
        report(f"  seed {200+seed}, 2^15 above", G, np.arange(1, 33.0), u, 0.03, 0.25, 2 ** 17, theta_up=0.5,
               L_up=2 ** 15)
