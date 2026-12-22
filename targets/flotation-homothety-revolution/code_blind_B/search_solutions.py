"""Curated by Paata Ivanisvili.

Numerical search for origin-symmetric planar bodies K with K_delta = lambda K (evidence only, not used in the proof).

K is given by its radius of curvature rho(theta) = exp(sum_{j=1}^J alpha_j cos 2j theta + beta_j sin 2j theta).
K_delta = lambda K for some delta  <=>  for every theta the chord of K on the line <x,e(theta)> = lambda h(theta) is
bisected by lambda x(theta).  Residual: r(theta) = <(a+b)/2, e_perp(theta)> - lambda h'(theta).

Gauge: alpha_1 = beta_1 = 0 (this removes the action of the linear group near a normalised body; the only ellipses left
are discs).  Least squares from random starts far away from the disc; every zero of the residual that is found is
compared with the disc.
"""
import sys
import numpy as np
from scipy.optimize import least_squares

N = 256
TH = 2 * np.pi * np.arange(N) / N
K_FREQ = np.fft.fftfreq(N, 1.0 / N)


def support(par, J, gauge=True):
    """Fourier coefficients of h from log rho."""
    logrho = np.zeros(N)
    first = 2 if gauge else 1
    idx = 0
    for j in range(first, J + 1):
        logrho += par[idx] * np.cos(2 * j * TH) + par[idx + 1] * np.sin(2 * j * TH)
        idx += 2
    rho = np.exp(logrho - logrho.mean())
    c = np.fft.fft(rho) / N
    den = 1.0 - K_FREQ ** 2
    mask = np.abs(den) > 0.5
    hc = np.zeros(N, complex)
    hc[mask] = c[mask] / den[mask]
    hc[np.abs(K_FREQ) == N // 2] = 0
    return hc


def evaluate(hc, phi, kmax=60):
    """h, h' and rho at the points phi (only even frequencies up to kmax)."""
    ks = np.arange(2, kmax + 1, 2)
    e = np.exp(1j * np.outer(phi, ks))
    ck = hc[ks]
    h = hc[0].real + 2 * (e @ ck).real
    hp = 2 * (e @ (1j * ks * ck)).real
    rho = hc[0].real + 2 * (e @ ((1 - ks ** 2) * ck)).real
    return h, hp, rho


def chord_end(hc, theta, level, sign, iters=60):
    """phi in (theta, theta+pi) (sign=+1) or (theta-pi, theta) with <x(phi), e(theta)> = level."""
    lo = np.zeros_like(theta)
    hi = np.full_like(theta, np.pi)
    for _ in range(iters):
        mid = 0.5 * (lo + hi)
        h, hp, _ = evaluate(hc, theta + sign * mid)
        val = h * np.cos(mid) - sign * hp * np.sin(mid)
        big = val > level
        lo = np.where(big, mid, lo)
        hi = np.where(big, hi, mid)
        if np.max(hi - lo) < 1e-15:
            break
    d = 0.5 * (lo + hi)
    h, hp, _ = evaluate(hc, theta + sign * d)
    tang = sign * h * np.sin(d) + hp * np.cos(d)
    return d, tang


def residual(par, J, lam, M=48, gauge=True):
    hc = support(par, J, gauge)
    theta = np.pi * np.arange(M) / M
    h, hp, _ = evaluate(hc, theta)
    _, tb = chord_end(hc, theta, lam * h, +1.0)
    _, ta = chord_end(hc, theta, lam * h, -1.0)
    return (0.5 * (ta + tb) - lam * hp) / hc[0].real


def main():
    rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 0)
    J = 6
    starts = int(sys.argv[2]) if len(sys.argv) > 2 else 12
    print("J =", J, "modes 4..", 2 * J, "; columns: lambda, start size, start residual, final residual, final |par|")
    for lam in (0.05, 0.15, 0.3, 0.5, 0.7, 0.9):
        best_far = np.inf
        zeros_far = 0
        zeros_disc = 0
        for s in range(starts):
            p0 = rng.normal(size=2 * (J - 1)) * rng.choice([0.2, 0.6, 1.2])
            r0 = residual(p0, J, lam)
            sol = least_squares(residual, p0, args=(J, lam), method="lm", max_nfev=400)
            res = np.max(np.abs(sol.fun))
            size = np.linalg.norm(sol.x)
            if res < 1e-9 and size < 1e-4:
                zeros_disc += 1
            elif res < 1e-9:
                zeros_far += 1
                print("   FAR ZERO", lam, res, sol.x)
            else:
                best_far = min(best_far, res)
        print("lambda=%.2f: %d starts -> %d converge to the disc, %d other zeros, smallest residual of the other stops %.2e"
              % (lam, starts, zeros_disc, zeros_far, best_far), flush=True)


if __name__ == "__main__":
    main()
