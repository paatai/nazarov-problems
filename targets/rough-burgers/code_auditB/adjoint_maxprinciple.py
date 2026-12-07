"""Lemma 6.1 check: phi_s = b phi_x - Lambda phi on T (s = T - t), smooth b(x, s).

Checks (i) max|phi(s)| is non-increasing and (ii) max|phi_x(s)| <= exp(kappa s) max|phi_x(0)|,
kappa = max b_x over the slab.  Pseudo-spectral, 2/3 dealiasing, integrating-factor RK4.
Evidence only.
"""
import numpy as np

N = 512
x = np.arange(N) / N
k = np.fft.fftfreq(N, 1.0 / N)
lam = 2 * np.pi * np.abs(k)
ik = 2j * np.pi * k
mask = np.abs(k) < N / 3


def b_field(s, seed):
    rng = np.random.default_rng(seed)
    out = np.zeros_like(x)
    for m in range(1, 6):
        a, c = rng.normal(size=2) / m
        w = rng.normal()
        out += a * np.cos(2 * np.pi * m * x + w * s) + c * np.sin(2 * np.pi * m * x - 0.7 * w * s)
    return 1.0 * out


def b_x(s, seed):
    bh = np.fft.fft(b_field(s, seed))
    return np.real(np.fft.ifft(ik * bh))


def rhs_hat(ph, s, seed):
    phx = np.real(np.fft.ifft(ik * ph))
    return np.fft.fft(b_field(s, seed) * phx) * mask


def run(seed, S=0.3, dt=1e-4):
    rng = np.random.default_rng(100 + seed)
    phi0 = np.zeros(N)
    for m in range(1, 8):
        phi0 += rng.normal() / m**2 * np.cos(2 * np.pi * m * x + rng.uniform(0, 6.3))
    ph = np.fft.fft(phi0) * mask
    nsteps = int(round(S / dt))
    kappa = max(b_x(j * dt, seed).max() for j in range(0, nsteps + 1, 10))
    sup0 = np.abs(phi0).max()
    grad0 = np.abs(np.real(np.fft.ifft(ik * ph))).max()
    E = np.exp(-lam * dt / 2)
    worst_sup, worst_grad, prev = 0.0, 0.0, sup0
    for j in range(nsteps):
        s = j * dt
        k1 = rhs_hat(ph, s, seed)
        k2 = rhs_hat(E * (ph + dt / 2 * k1), s + dt / 2, seed)
        k3 = rhs_hat(E * ph + dt / 2 * k2, s + dt / 2, seed)
        k4 = rhs_hat(E * E * ph + dt * E * k3, s + dt, seed)
        ph = E * E * ph + dt / 6 * (E * E * k1 + 2 * E * (k2 + k3) + k4)
        if (j + 1) % 50 == 0:
            phi = np.real(np.fft.ifft(ph))
            g = np.abs(np.real(np.fft.ifft(ik * ph))).max()
            sup = np.abs(phi).max()
            worst_sup = max(worst_sup, sup - prev)
            prev = sup
            worst_grad = max(worst_grad, g / (np.exp(kappa * (s + dt)) * grad0))
    return kappa, sup0, prev, worst_sup, worst_grad


if __name__ == "__main__":
    print("seed  kappa   sup|phi(0)|  sup|phi(S)|  max increase of sup|phi|  max ratio grad/(e^{kappa s} grad0)")
    for seed in range(4):
        kappa, s0, s1, ws, wg = run(seed)
        print(f"{seed:4d} {kappa:7.3f} {s0:12.6f} {s1:12.6f} {ws:24.2e} {wg:22.6f}")
