# Curated by Paata Ivanisvili
"""Sanity check (not part of any proof) for section 3 of blind_reconstruction_A.md.

Pseudo-spectral solution of Theta_t + u.grad Theta + kappa*Lambda Theta = 0 on (R/2piZ)^2,
u = grad^perp psi, psi = Lambda^{-1} Theta, with the datum
        Theta_0 = cos(x2) * (1 - sum_j chi((x1 - pi*j)/W)).
Printed at several times:
  grad   max |grad Theta|
  stab   ||Theta - A cos x2||^2 / (2 ||Theta_0^perp||^2)      (section 3.2: must be <= 1)
  A      coefficient of cos x2
  psi0   psi(O,t), O = (0,0)
  ident  -(1/2pi) * int_S u . grad(alpha) dx, S = {|x2| <= pi/2}, alpha = arg sin((x1+i x2)/2)
         (identity (3.6): must be equal to psi0)
  u(O), u2 on {x2 = pi/2}: must vanish (symmetries)
Usage: python3 slit_winding.py N W kappa T
"""
import sys
import numpy as np


def bump(s):
    a = np.clip(2.0 * (np.abs(s) - 0.5), 0.0, 1.0)
    out = np.zeros_like(a)
    out[a <= 0.0] = 1.0
    mid = (a > 0.0) & (a < 1.0)
    f = np.exp(-1.0 / (1.0 - a[mid]))
    g = np.exp(-1.0 / a[mid])
    out[mid] = f / (f + g)
    return out


def main():
    N = int(sys.argv[1]); W = float(sys.argv[2]); kappa = float(sys.argv[3]); T = float(sys.argv[4])
    x = 2 * np.pi * np.arange(N) / N
    X1, X2 = np.meshgrid(x, x, indexing="ij")
    wrap = lambda s, P: (s + P / 2) % P - P / 2
    th = np.cos(X2) * (1.0 - bump(wrap(X1, np.pi) / W))
    k1 = np.fft.fftfreq(N, 1.0 / N)[:, None]
    k2 = np.fft.rfftfreq(N, 1.0 / N)[None, :]
    K = np.sqrt(k1**2 + k2**2)
    Kinv = np.where(K > 0, 1.0 / np.where(K > 0, K, 1.0), 0.0)
    mask = (np.abs(k1) < N / 3) & (np.abs(k2) < N / 3)
    ir = lambda f: np.fft.irfft2(f, s=(N, N))
    cell = (2 * np.pi / N) ** 2

    y2 = wrap(X2, 2 * np.pi)
    den = 2 * (np.cosh(y2) - np.cos(X1))
    den[0, 0] = 1.0
    d1g = np.sin(X1) / den
    d2g = np.sinh(y2) / den
    d1g[0, 0] = d2g[0, 0] = 0.0
    q = N // 4
    weight = (np.abs(y2) < np.pi / 2 - 1e-9) * 1.0 + 0.5 * (np.abs(np.abs(y2) - np.pi / 2) <= 1e-9)

    def rhs(h):
        u1 = ir(-1j * k2 * Kinv * h); u2 = ir(1j * k1 * Kinv * h)
        return -np.fft.rfft2(u1 * ir(1j * k1 * h) + u2 * ir(1j * k2 * h)) * mask

    def perp2(f):
        A = (f * np.cos(X2)).sum() * cell / (2 * np.pi**2)
        return A, ((f - A * np.cos(X2)) ** 2).sum() * cell

    h = np.fft.rfft2(th) * mask
    _, p0 = perp2(ir(h))

    def report(t, h):
        grad = np.sqrt(ir(1j * k1 * h) ** 2 + ir(1j * k2 * h) ** 2).max()
        f = ir(h)
        A, p = perp2(f)
        psi0 = ir(Kinv * h)[0, 0]
        u1 = ir(-1j * k2 * Kinv * h); u2 = ir(1j * k1 * Kinv * h)
        ident = ((u1 * d2g - u2 * d1g) * weight).sum() * cell / (2 * np.pi)
        tail = np.sqrt((np.abs(h[K > N / 4]) ** 2).sum() / (np.abs(h[K > 1.5]) ** 2).sum())
        print(f"t={t:7.3f} grad={grad:7.3f} stab={p/(2*p0):.4f} A={A:.5f} psi0={psi0:.5f} "
              f"ident={ident:.5f} |u(O)|={abs(u1[0,0])+abs(u2[0,0]):.1e} "
              f"u2wall={np.abs(u2[:, q]).max():.1e} tail={tail:.1e}", flush=True)
        return grad

    dt = 0.35 * (2 * np.pi / N) / 1.3
    n = int(np.ceil(T / dt)); dt = T / n
    e1 = np.exp(-kappa * K * dt / 2); e2 = e1**2
    g0 = report(0.0, h); gm = g0
    every = max(1, n // 16)
    for i in range(n):
        a = rhs(h)
        b = rhs(e1 * (h + dt / 2 * a))
        c = rhs(e1 * h + dt / 2 * b)
        d = rhs(e2 * h + dt * e1 * c)
        h = e2 * h + dt / 6 * (e2 * a + 2 * e1 * (b + c) + d)
        if (i + 1) % every == 0:
            gm = max(gm, report((i + 1) * dt, h))
    print(f"initial gradient {g0:.3f}, largest recorded {gm:.3f}, ratio {gm/g0:.3f}")


main()
