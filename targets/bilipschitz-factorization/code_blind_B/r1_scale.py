"""R1 evidence: local scale factor of the principal solution Phi of Phi_zbar = mu_F 1_D Phi_z at z*, for several N.

The NPS map is h = A o Phi with A a Riemann map of Phi(D) onto D (S1 of [P]); by Koebe, |A'| is bounded above and below near
Phi(z*) by constants depending only on K and s, so a uniform lower bound for
    lam(Phi) = delta^{-1} max_{|z-z*|<=delta} |Phi(z) - Phi(z*)|
is equivalent to one for lambda_delta of R1. Periodic spectral method on [-P,P)^2 (Beurling multiplier conj(k)/k), Neumann
iteration sigma <- mu (1 + B sigma); Phi = z + mean(sigma) zbar + periodic solution of d_zbar g = sigma - mean(sigma).
Same setting as r2_check.py (lambda=-4, phi = 1.2 I0(2|z|), z* = 0.5). Evidence only (periodization error of a few per cent).
Also reports |D Phi| at the gap point z* + delta divided by lam(Phi) (R3 mechanism: grows with N for alpha = 0, where
b = m(z*) e^{-2 i alpha} < 0).
"""
import sys
import time
import numpy as np
import scipy.fft as sfft
from scipy.special import i0, i1
from r2_check import Ej_table, phi, psi_z, mfun, ZS, LAM

P = 2.0
n = int(sys.argv[1]) if len(sys.argv) > 1 else 2048
hgrid = 2 * P / n
x = -P + hgrid * np.arange(n)
Xg, Yg = np.meshgrid(x, x, indexing="ij")
Z = Xg + 1j * Yg
kx = 2 * np.pi * sfft.fftfreq(n, d=hgrid)
KX, KY = np.meshgrid(kx, kx, indexing="ij")
Kc = KX + 1j * KY
with np.errstate(invalid="ignore", divide="ignore"):
    Bmult = np.where(Kc != 0, np.conj(Kc) / Kc, 0)
    Cinv = np.where(Kc != 0, 2 / (1j * Kc), 0)  # inverse of d_zbar on mean-zero periodic functions
inD = np.abs(Z) < 1
i0s = int(round((ZS + P) / hgrid))
j0s = int(round(P / hgrid))
assert abs(x[i0s] - ZS) < 1e-12 and abs(x[j0s]) < 1e-12


def uz_phase(N, alpha, delta):
    """conj(u_z)/u_z on the grid (only the phase matters), computed in scaled form."""
    w = Z - ZS
    r = np.abs(w)
    t = r**2
    # E_j depends on t only; interpolate from a fine table in t
    tgrid = np.linspace(0, (1 + abs(ZS)) ** 2, 4001)
    E, Ed = Ej_table(N, np.maximum(tgrid, 1e-14))
    zeta = w / delta
    # scale: divide by max(1,|zeta|)^{N-1} to avoid overflow, keep exact phase
    sc = np.maximum(1.0, np.abs(zeta))
    zs = zeta / sc  # |zs| <= 1
    Sz = np.zeros_like(Z)
    Szb = np.zeros_like(Z)
    Ssum = np.zeros_like(Z)
    for j in range(1, N + 1):
        Ej = np.interp(t, tgrid, E[j])
        Edj = np.interp(t, tgrid, Ed[j])
        a = zs ** (j - 1) * sc ** (j - N)  # zeta^{j-1}/sc^{N-1}
        Sz += a * (Ej + (t / j) * Edj)
        Szb += (1.0 / j) * a * w**2 * Edj
        Ssum += (1.0 / j) * a * zeta * Ej * delta  # (delta/j) zeta^j / sc^{N-1}
    # 2 phi u_z e^{-i alpha} delta sc^{-(N-1)} = Sz + e^{-2i alpha} conj(Szb) - 2 psi_z Re(e^{i alpha} Ssum) e^{-i alpha} ...
    F_scaled = np.real(np.exp(1j * alpha) * Ssum) * 2  # 2F delta / sc^{N-1}... times e^{0}
    Y = np.exp(1j * alpha) * Sz + np.exp(-1j * alpha) * np.conj(Szb) - psi_z(Z) * F_scaled
    with np.errstate(invalid="ignore", divide="ignore"):
        phase = np.where(np.abs(Y) > 0, np.conj(Y) / Y, 0)
    return phase


def solve(N, alpha, delta, tol=1e-6, maxit=300):
    mu = np.where(inD, mfun(Z) * uz_phase(N, alpha, delta), 0)
    sigma = mu.copy()
    for it in range(maxit):
        Bs = sfft.ifft2(Bmult * sfft.fft2(sigma, workers=2), workers=2)
        new = mu * (1 + Bs)
        err = np.abs(new - sigma).max()
        sigma = new
        if err < tol:
            break
    m0 = sigma.mean()
    g = sfft.ifft2(Cinv * sfft.fft2(sigma - m0, workers=2), workers=2)
    Phi = Z + m0 * np.conj(Z) + g
    Bs = sfft.ifft2(Bmult * sfft.fft2(sigma, workers=2), workers=2)
    Phiz = 1 + Bs
    return Phi, Phiz, sigma, it, err


def main():
    print("n=%d, P=%g, grid step=%.5f, m(z*)=%.4f, sup|m| on D=%.4f" % (n, P, hgrid, float(mfun(np.array(ZS))), np.abs(mfun(Z[inD])).max()), flush=True)
    print("%4s %6s %6s %9s %9s %9s %11s %5s" % ("N", "alpha", "delta", "lam", "minrad", "|DPhi|gap", "|DPhi|/lam", "it"), flush=True)
    for delta in [0.2, 0.1, 0.05]:
        for N in [1, 2, 4, 8, 16]:
            for alpha in [0.0, np.pi / 2]:
                t0 = time.time()
                Phi, Phiz, sigma, it, err = solve(N, alpha, delta)
                d = np.abs(Z - ZS)
                disc = d <= delta + 1e-12
                circ = np.abs(d - delta) < 0.6 * hgrid
                diffs = np.abs(Phi - Phi[i0s, j0s])
                lam = diffs[disc].max() / delta
                minrad = diffs[circ].min() / delta
                ig = int(round((ZS + delta + P) / hgrid))
                DPhi_gap = np.abs(Phiz[ig, j0s]) + np.abs(sigma[ig, j0s])
                print("%4d %6.3f %6.3f %9.4f %9.4f %9.4f %11.4f %5d  (%.0fs)" % (N, alpha, delta, lam, minrad, DPhi_gap, DPhi_gap / lam, it, time.time() - t0), flush=True)


if __name__ == "__main__":
    main()
