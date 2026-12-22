# Curated by Paata Ivanisvili
"""Sanity check (not part of any proof) for section 3 of blind_reconstruction_A.md.

Pseudo-spectral solution of  Theta_t + u.grad Theta + kappa*Lambda Theta = 0,
u = grad^perp Lambda^{-1} Theta on (R/2piZ)^2, datum cos(x2) - p + mean(p), p = slits
of depth d*w^2, half-width w^2 and half-length L*w around the points (pi*j, 0).

Printed: time, max|grad Theta|, the L2-norm of Theta - A cos(x2) divided by its a-priori
bound sqrt(2)*||p||_2, the coefficient A, and the oscillation of the crossing segment.
Usage: python3 sqg_slits.py N w d L kappa T
"""
import sys
import numpy as np


def bump(s):
    """smooth even cut-off: 1 on |s|<=1/2, 0 for |s|>=1."""
    a = np.clip(2.0 * (np.abs(s) - 0.5), 0.0, 1.0)
    out = np.zeros_like(a)
    inner = a <= 0.0
    mid = (a > 0.0) & (a < 1.0)
    out[inner] = 1.0
    f = np.exp(-1.0 / (1.0 - a[mid]))
    g = np.exp(-1.0 / a[mid])
    out[mid] = f / (f + g)
    return out


def main():
    N = int(sys.argv[1]); w = float(sys.argv[2]); d = float(sys.argv[3])
    L = float(sys.argv[4]); kappa = float(sys.argv[5]); T = float(sys.argv[6])
    x = 2 * np.pi * np.arange(N) / N
    X1, X2 = np.meshgrid(x, x, indexing="ij")
    wrap = lambda s, P: (s + P / 2) % P - P / 2
    p = d * w**2 * bump(wrap(X1, np.pi) / w**2) * bump(wrap(X2, 2 * np.pi) / (2 * L * w))
    th = np.cos(X2) - p + p.mean()
    k1 = np.fft.fftfreq(N, 1.0 / N)[:, None]
    k2 = np.fft.rfftfreq(N, 1.0 / N)[None, :]
    K = np.sqrt(k1**2 + k2**2)
    Kinv = np.where(K > 0, 1.0 / np.where(K > 0, K, 1.0), 0.0)
    mask = (np.abs(k1) < N / 3) & (np.abs(k2) < N / 3)
    ir = lambda f: np.fft.irfft2(f, s=(N, N))

    def rhs(h):
        u1 = ir(-1j * k2 * Kinv * h); u2 = ir(1j * k1 * Kinv * h)
        t1 = ir(1j * k1 * h); t2 = ir(1j * k2 * h)
        return -np.fft.rfft2(u1 * t1 + u2 * t2) * mask

    h = np.fft.rfft2(th) * mask
    cell = (2 * np.pi / N) ** 2
    pnorm = np.sqrt((p**2).sum() * cell)

    def report(t, h):
        g = np.sqrt(ir(1j * k1 * h) ** 2 + ir(1j * k2 * h) ** 2).max()
        f = ir(h)
        A = (f * np.cos(X2)).sum() * cell / (2 * np.pi**2)
        perp = np.sqrt(((f - A * np.cos(X2)) ** 2).sum() * cell)
        spec_tail = np.sqrt((np.abs(h[K > N / 4]) ** 2).sum() / (np.abs(h[K > 1.5]) ** 2).sum())
        print(f"t={t:7.3f} max|grad|={g:8.3f} perp/(sqrt2*|p|)={perp/(np.sqrt(2)*pnorm):.4f} "
              f"A={A:.6f} max={f.max():.4f} min={f.min():.4f} tail={spec_tail:.2e}", flush=True)
        return g

    dt = 0.35 * (2 * np.pi / N) / 1.3
    n = int(np.ceil(T / dt)); dt = T / n
    e1 = np.exp(-kappa * K * dt / 2); e2 = e1**2
    g0 = report(0.0, h); gmax = g0
    every = max(1, n // 24)
    for i in range(n):
        a = rhs(h)
        b = rhs(e1 * (h + dt / 2 * a))
        c = rhs(e1 * h + dt / 2 * b)
        q = rhs(e2 * h + dt * e1 * c)
        h = e2 * h + dt / 6 * (e2 * a + 2 * e1 * (b + c) + q)
        if (i + 1) % every == 0:
            gmax = max(gmax, report((i + 1) * dt, h))
    print(f"initial gradient {g0:.3f}, largest recorded gradient {gmax:.3f}, ratio {gmax/g0:.3f}")


main()
