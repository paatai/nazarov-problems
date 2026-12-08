"""Hostile-audit check (evidence only) of Theorem A in a Cantor-like regime: E = complement of the 63 gaps of the first 6 steps
of a Smith-Volterra-Cantor construction on [0, 2 pi) (step k removes 2^{k-1} centred gaps of length 2 pi 4^{-k}), so E has 64
closed arcs, m(E) = 1/2 + 2^{-7}, and the smallest gaps have length 2 pi/4096.
phi = exp(-w H[chi]), chi = 16 h (t-a)^2 (b-t)^2 / l^4 on each gap (a, b), h = KAPPA * l, chi = 0 on E.  Then
    beta(e^{is}) = (w/pi) sum_gaps int chi(tau) / (4 sin^2((tau - s)/2)) dtau   on int E,
and beta >= (w/pi)(16 KAPPA/3) at every gap endpoint, so {beta > 1} meets E near every one of the 126 gap endpoints
while beta < 1 far from the gaps when w is small: E cap {beta > 1} and E minus it both have many small components.
Prediction of Theorem A (f = 1): S_n = sum_{k>=n} |hat{phi^n}(k)|^2 -> P(w) = m(E cap {beta > 1}); also the two halves
(i) ||P_-(1_{E cap O} psi^n)||^2 -> 0 and (ii) ||P_+(1_{E minus O} psi^n)||^2 -> 0 on the circle (FFT; aliasing ~ 1e-4).
Single-threaded.
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np

TWO_PI = 2 * np.pi
LEVELS = 6
KAPPA = 0.8


def svc_gaps(levels):
    intervals = [(0.0, TWO_PI)]
    gaps = []
    for k in range(1, levels + 1):
        g = TWO_PI * 4.0 ** (-k)
        new = []
        for (a, b) in intervals:
            c = 0.5 * (a + b)
            gaps.append((c - g / 2, c + g / 2))
            new += [(a, c - g / 2), (c + g / 2, b)]
        intervals = new
    return sorted(gaps)


GAPS = svc_gaps(LEVELS)
HEIGHTS = [KAPPA * (b - a) for (a, b) in GAPS]
GA = np.array([a for a, b in GAPS])
GB = np.array([b for a, b in GAPS])


def chi_of(t):
    t = np.mod(t, TWO_PI)
    out = np.zeros_like(t)
    j = np.searchsorted(GA, t, side="right") - 1
    ok = (j >= 0)
    jj = np.where(ok, j, 0)
    a, b = GA[jj], GB[jj]
    m = ok & (t > a) & (t < b)
    l = b - a
    h = KAPPA * l
    out[m] = (16 * h * (t - a) ** 2 * (b - t) ** 2 / l ** 4)[m]
    return out


def in_E(t):
    t = np.mod(t, TWO_PI)
    j = np.searchsorted(GA, t, side="right") - 1
    jj = np.where(j >= 0, j, 0)
    return ~((j >= 0) & (t > GA[jj]) & (t < GB[jj]))


def beta_E(s, w, nodes=48):
    x, wt = np.polynomial.legendre.leggauss(nodes)
    out = np.zeros_like(s)
    for (a, b) in GAPS:
        tau = 0.5 * (b - a) * x + 0.5 * (a + b)
        ww = 0.5 * (b - a) * wt * chi_of(tau)
        for i0 in range(0, len(s), 8192):
            ss = s[i0:i0 + 8192]
            den = 4 * np.sin((tau[None, :] - ss[:, None]) / 2) ** 2
            out[i0:i0 + 8192] += (ww / den).sum(axis=1)
    return w / np.pi * out


M_CHI = 2 ** 22
CHAT = np.fft.fft(chi_of(TWO_PI * np.arange(M_CHI) / M_CHI)) / M_CHI


def H_on_circle(M, r):
    co = np.zeros(M, dtype=complex)
    K = min(M // 2, M_CHI // 2)
    co[0] = CHAT[0]
    k = np.arange(1, K)
    co[1:K] = 2 * CHAT[1:K] * r ** k
    return np.fft.ifft(co) * M


if __name__ == "__main__":
    print("SVC gaps: %d, smallest %.2e, m(E) = %.6f, KAPPA = %.2f"
          % (len(GAPS), min(b - a for a, b in GAPS), 1 - sum(b - a for a, b in GAPS) / TWO_PI, KAPPA))
    NS = 2 ** 17
    s_all = TWO_PI * (np.arange(NS) + 0.5) / NS
    Emask = in_E(s_all)
    sE = s_all[Emask]
    M = 2 ** 20
    r = 1.0 - 30.0 / M
    Hr = H_on_circle(M, r)
    Mc = 2 ** 22
    tgrid = TWO_PI * np.arange(Mc) / Mc
    chit = np.imag(H_on_circle(Mc, 1.0))
    Egrid = in_E(tgrid)
    chi_c = chi_of(tgrid)
    for w in [0.5, 1.0]:
        b = beta_E(sE, w)
        b4 = beta_E(sE[::97], w, nodes=192)
        P = np.sum(b > 1) / NS
        mask = np.zeros(NS, dtype=bool)
        mask[np.where(Emask)[0][b > 1]] = True
        nO = np.sum(mask & ~np.roll(mask, 1))
        bad = Emask & ~mask
        nB = np.sum(bad & ~np.roll(bad, 1))
        print("\nw = %.2f: phi(0) = %.4f, beta on E in [%.3f, %.3f], quadrature check %.1e;"
              " P(w) = m(E cap {beta>1}) = %.5f; components: E cap O %d, E minus O %d"
              % (w, np.exp(-w * CHAT[0].real), b.min(), b.max(), np.max(np.abs(b[::97] - b4)), P, nO, nB))
        bE_grid = np.interp(tgrid, sE, b, period=TWO_PI)
        O = Egrid & (bE_grid > 1)
        Ebad = Egrid & ~(bE_grid > 1)
        for n in [256, 1024, 4096, 16384]:
            c = np.fft.fft(np.exp(-n * w * Hr)) / M
            k = np.arange(n)
            low = np.sum(np.abs(c[:n] * r ** (-k.astype(float))) ** 2)
            full = np.mean(np.exp(-2 * n * w * chi_c))
            off = np.mean(np.where(Egrid, 0.0, np.exp(-2 * n * w * chi_c)))
            S = full - low
            ph = np.exp(1j * n * (-w * chit - tgrid))
            U = np.fft.fft(np.where(O, ph, 0)) / Mc
            V = np.fft.fft(np.where(Ebad, ph, 0)) / Mc
            print("   n=%5d: S_n=%.5f (S_n-P=%+.4f; off-E mass %.4f)  (i) %.2e  (ii) %.2e  ||P+(1_E psi^n)||^2-P=%+.4f"
                  % (n, S, S - P, off, np.sum(np.abs(U[Mc // 2:]) ** 2), np.sum(np.abs(V[:Mc // 2]) ** 2),
                     np.sum(np.abs(U[:Mc // 2] + V[:Mc // 2]) ** 2) - P))
