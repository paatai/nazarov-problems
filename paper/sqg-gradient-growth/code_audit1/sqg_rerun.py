"""Independent rerun of the growth ratios of Section 7 (paper audit 1; evidence only).

Integrates the rescaled equation  Theta_s + U.grad Theta + (1/M) Lambda Theta = 0,  U = grad^perp Lambda^{-1} Theta,
on [0, 2pi)^2 in turnover time s = M t (equivalent to the critical SQG equation for theta = M Theta(x, M t)).
Pseudo-spectral, 2/3 rule (keep |k_j| <= N/3), Lawson integrating-factor RK4 (exact factor exp(-|k| h / M)),
adaptive step h = CFL dx / max|U|.  R(s) = max_grid |grad Theta(s)| / max_grid |grad Theta(0)|  (grid maxima, as in the paper).
M = inf (written 'inv') gives the inviscid equation.

Usage: python3 sqg_rerun.py OUTFILE datum:M:N:smax [...]      datum in {A, saddle}
Single-threaded (scipy.fft with workers=1).
"""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[_v] = "1"
import sys
import time
import numpy as np
from scipy import fft as sfft


def make(N):
    k = np.fft.fftfreq(N, 1.0 / N)
    kr = np.fft.rfftfreq(N, 1.0 / N)
    K1, K2 = np.meshgrid(k, kr, indexing="ij")
    KK = np.hypot(K1, K2)
    Kinv = np.zeros_like(KK)
    Kinv[KK > 0] = 1.0 / KK[KK > 0]
    keep = ((np.abs(K1) <= N / 3) & (np.abs(K2) <= N / 3)).astype(float)
    return K1, K2, KK, Kinv, keep


def initial(datum, N):
    x = 2 * np.pi * np.arange(N) / N
    X1, X2 = np.meshgrid(x, x, indexing="ij")
    if datum == "A":
        f = lambda s: np.sin(s) + 0.25 * np.cos(2 * s)
        return 0.5 * (f(X1) - f(X2))                      # sup = 1 exactly
    if datum == "saddle":
        return (np.sin(X1) * np.sin(X2) + np.cos(X2)) / np.sqrt(2.0)   # sup = 1 exactly
    raise ValueError(datum)


def run(datum, M, N, smax, cfl=0.4):
    K1, K2, KK, Kinv, keep = make(N)
    irf = lambda a: sfft.irfft2(a, s=(N, N), workers=1)
    rf = lambda a: sfft.rfft2(a, workers=1)
    nu = 0.0 if M == np.inf else 1.0 / M
    th = rf(initial(datum, N)) * keep
    dx = 2 * np.pi / N
    i1K1, i1K2 = 1j * K1, 1j * K2

    def rhs(h):
        p = h * Kinv
        U1, U2 = irf(-i1K2 * p), irf(i1K1 * p)
        G1, G2 = irf(i1K1 * h), irf(i1K2 * h)
        return -rf(U1 * G1 + U2 * G2) * keep, np.sqrt((G1 * G1 + G2 * G2).max()), max(np.abs(U1).max(), np.abs(U2).max())

    N1, G0, umax = rhs(th)
    s, Rmax, sR, tail_max, step = 0.0, 1.0, 0.0, 0.0, 0
    hist = [(0.0, 1.0)]
    tailmask = (KK > 0.8 * N / 3) & (keep > 0)
    while s < smax - 1e-12:
        h = min(cfl * dx / umax, smax - s)
        E2 = np.exp(-nu * KK * h / 2)
        E = E2 * E2
        a = N1
        b = rhs(E2 * (th + 0.5 * h * a))[0]
        c = rhs(E2 * th + 0.5 * h * b)[0]
        d = rhs(E * th + h * E2 * c)[0]
        th = E * th + (h / 6) * (E * a + 2 * E2 * (b + c) + d)
        s += h
        step += 1
        N1, G, umax = rhs(th)
        R = G / G0
        if R > Rmax:
            Rmax, sR = R, s
        if step % 25 == 0:
            spec = np.abs(th)
            tail = spec[tailmask].max() / spec.max()
            if s <= sR + 1.0:
                tail_max = max(tail_max, tail)
            hist.append((s, R))
    hist.append((s, R))
    return Rmax, sR, tail_max, hist, step


if __name__ == "__main__":
    out = sys.argv[1]
    for spec in sys.argv[2:]:
        datum, Ms, Ns, sm = spec.split(":")
        M = np.inf if Ms == "inv" else float(Ms)
        t0 = time.time()
        Rmax, sR, tail, hist, nstep = run(datum, M, int(Ns), float(sm))
        with open(out, "a") as fh:
            fh.write("datum=%s M=%s N=%s smax=%s Rmax=%.5f s_at_max=%.3f tail=%.1e steps=%d wall=%.0fs\n"
                     % (datum, Ms, Ns, sm, Rmax, sR, tail, nstep, time.time() - t0))
            sub = hist[:: max(1, len(hist) // 30)] + [hist[-1]]
            fh.write("  hist(s,R): " + " ".join("%.2f,%.4f" % p for p in sub) + "\n")
