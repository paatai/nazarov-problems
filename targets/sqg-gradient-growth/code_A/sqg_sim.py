"""Critical dissipative SQG on [0,2pi)^2:  theta_t + u.grad theta + Lambda theta = 0,  u = (-d2 psi, d1 psi),  psi = Lambda^{-1} theta.

Pseudo-spectral, 2/3 dealiasing, integrating-factor RK4 (exact treatment of Lambda), CFL time step.
Records R(t) = ||grad theta(t)||_inf / ||grad theta_0||_inf on the grid (grid max; slight underestimate of the true max).
Usage: python3 sqg_sim.py <datum> <M> <N> <smax>     (smax = final time in turnover units s = M t)
datum in {sep, cmt}:  sep = Theorem-3 datum f(x1)-f(x2), f = sin x + cos(2x)/4;  cmt = sin x1 sin x2 + cos x2.
Data are normalized so that ||theta_0||_inf = M (sup over a fine grid).
"""
import sys
import time
import numpy as np


def setup(N):
    k1 = np.fft.fftfreq(N, 1.0 / N)
    k2 = np.fft.rfftfreq(N, 1.0 / N)
    KX, KY = np.meshgrid(k1, k2, indexing="ij")
    K = np.sqrt(KX**2 + KY**2)
    Kinv = np.where(K > 0, 1.0 / np.where(K > 0, K, 1.0), 0.0)
    kmax = N // 3
    mask = (np.abs(KX) <= kmax) & (np.abs(KY) <= kmax)
    return KX, KY, K, Kinv, mask


def datum(name, N):
    x = np.arange(N) * 2 * np.pi / N
    X1, X2 = np.meshgrid(x, x, indexing="ij")
    if name == "sep":
        f = lambda s: np.sin(s) + 0.25 * np.cos(2 * s)
        th = f(X1) - f(X2)
        amp = 2.0  # exact sup of f(x1)-f(x2)
    elif name == "cmt":
        th = np.sin(X1) * np.sin(X2) + np.cos(X2)
        amp = None
    else:
        raise ValueError(name)
    if amp is None:
        xf = np.linspace(0, 2 * np.pi, 4001)
        A, B = np.meshgrid(xf, xf, indexing="ij")
        amp = np.max(np.abs(np.sin(A) * np.sin(B) + np.cos(B)))
    return th / amp


def run(name, M, N, smax, cfl=0.4, verbose=True, diag=False):
    """Returns (Rmax, s at Rmax, coarse history[, max relative spectral tail |theta_k|, 0.8 N/3 < |k|, up to the time of Rmax])."""
    KX, KY, K, Kinv, mask = setup(N)
    th0 = M * datum(name, N)
    th_hat = np.fft.rfft2(th0) * mask
    dx = 2 * np.pi / N

    def nonlin(h):
        psi = h * Kinv
        u1 = np.fft.irfft2(-1j * KY * psi, s=(N, N))
        u2 = np.fft.irfft2(1j * KX * psi, s=(N, N))
        g1 = np.fft.irfft2(1j * KX * h, s=(N, N))
        g2 = np.fft.irfft2(1j * KY * h, s=(N, N))
        nl = -np.fft.rfft2(u1 * g1 + u2 * g2) * mask
        return nl, np.sqrt(g1**2 + g2**2).max(), max(np.abs(u1).max(), np.abs(u2).max())

    t, tmax = 0.0, smax / M
    nl, G0, umax = nonlin(th_hat)
    hist = [(0.0, 1.0)]
    Rmax, tR = 1.0, 0.0
    tails = []
    step = 0
    while t < tmax:
        h = min(cfl * dx / max(umax, 1e-12), tmax - t, 0.5 / M)
        E, E2 = np.exp(-K * h), np.exp(-K * h / 2)
        k1 = nl
        k2, _, _ = nonlin(E2 * (th_hat + 0.5 * h * k1))
        k3, _, _ = nonlin(E2 * th_hat + 0.5 * h * k2)
        k4, _, _ = nonlin(E * th_hat + h * E2 * k3)
        th_hat = E * th_hat + (h / 6) * (E * k1 + 2 * E2 * (k2 + k3) + k4)
        t += h
        step += 1
        nl, Gt, umax = nonlin(th_hat)
        R = Gt / G0
        if R > Rmax:
            Rmax, tR = R, t
        if step % 50 == 0:
            hist.append((M * t, R))
            spec = np.abs(th_hat)
            tail = spec[(K > 0.8 * N / 3) & mask].max() / spec.max()
            tails.append((t, tail))
            if verbose:
                print("s=%7.3f  R=%.4f  Rmax=%.4f  tail=%.2e" % (M * t, R, Rmax, tail), flush=True)
    if diag:
        before = [tl for (tt, tl) in tails if tt <= tR]
        after = [tl for (tt, tl) in tails if tt > tR][:1]
        return Rmax, M * tR, hist, max(before + after + [0.0])
    return Rmax, M * tR, hist


if __name__ == "__main__":
    name, M, N, smax = sys.argv[1], float(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4])
    t0 = time.time()
    Rmax, sR, hist = run(name, M, N, smax)
    print("RESULT datum=%s M=%g N=%d smax=%g  Rmax=%.5f at s=%.4f  (wall %.0fs)" % (name, M, N, smax, Rmax, sR, time.time() - t0), flush=True)
