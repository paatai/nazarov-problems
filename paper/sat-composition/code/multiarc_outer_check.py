"""Hostile-audit check (evidence only) of Theorem A for an asymmetric outer map whose set E has 7 arcs.

phi = exp(-w H[chi]),  chi = 0 on E (7 closed arcs), chi(tau) = 16 h (tau-a)^2 (b-tau)^2 / l^4 on each gap (a, b), l = b - a,
so chi is C^{1,1}, |phi| = exp(-w chi) on T, E = {chi = 0}, phi is analytic across int E and there
    beta(e^{is}) = |phi'| = 2 w int chi(xi) / |xi - e^{is}|^2 dm(xi)   (computed by Gauss-Legendre on the gaps).
Prediction of Theorem A (f = 1): S_n := sum_{k>=n} |hat{phi^n}(k)|^2 -> P(w) := m(E cap {beta > 1}).
Also, on the circle, the two halves of Theorem A:
    (i)  ||P_-(1_{E cap O} psi^n)||^2 -> 0,     (ii) ||P_+(1_{E minus O} psi^n)||^2 -> 0,     O = {beta > 1},
and ||P_+(1_E psi^n)||^2 -> P(w).  (Circle FFT of functions with jumps: aliasing ~ 1e-4, see the printed control.)
Single-threaded.
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np

TWO_PI = 2 * np.pi
GAPS = [(0.30, 0.95), (1.60, 1.85), (2.40, 2.52), (3.30, 3.90), (4.50, 4.62), (5.10, 5.40), (5.95, 6.05)]
KAPPA = [0.9, 0.4, 0.7, 0.3, 1.1, 0.5, 0.8]          # height h = kappa * l
HEIGHTS = [k * (b - a) for k, (a, b) in zip(KAPPA, GAPS)]


def chi_of(t):
    t = np.mod(t, TWO_PI)
    out = np.zeros_like(t)
    for (a, b), h in zip(GAPS, HEIGHTS):
        l = b - a
        m = (t > a) & (t < b)
        out[m] = 16 * h * (t[m] - a) ** 2 * (b - t[m]) ** 2 / l ** 4
    return out


def in_E(t):
    t = np.mod(t, TWO_PI)
    m = np.ones_like(t, dtype=bool)
    for (a, b) in GAPS:
        m &= ~((t > a) & (t < b))
    return m


def beta_E(s, w, nodes=256):
    """beta at points s of E by Gauss-Legendre over each gap."""
    x, wt = np.polynomial.legendre.leggauss(nodes)
    out = np.zeros_like(s)
    for (a, b), h in zip(GAPS, HEIGHTS):
        tau = 0.5 * (b - a) * x + 0.5 * (a + b)
        ww = 0.5 * (b - a) * wt
        ch = chi_of(tau)
        for i0 in range(0, len(s), 4096):
            ss = s[i0:i0 + 4096]
            den = 4 * np.sin((tau[None, :] - ss[:, None]) / 2) ** 2
            out[i0:i0 + 4096] += (ww * ch / den).sum(axis=1)
    return w / np.pi * out


M_CHI = 2 ** 22
t_chi = TWO_PI * np.arange(M_CHI) / M_CHI
CHAT = np.fft.fft(chi_of(t_chi)) / M_CHI      # Fourier coefficients of chi (aliasing ~ M^-3)
del t_chi


def H_on_circle(M, r):
    """H(r e^{it}) on an M-point grid, H = chat(0) + 2 sum_{k>=1} chat(k) (r e^{it})^k."""
    co = np.zeros(M, dtype=complex)
    K = min(M // 2, M_CHI // 2)
    co[0] = CHAT[0]
    k = np.arange(1, K)
    co[1:K] = 2 * CHAT[1:K] * r ** k
    return np.fft.ifft(co) * M


def S_n_rtrick(w, n, Hr, M, r):
    v = np.exp(-n * w * Hr)
    c = np.fft.fft(v) / M
    k = np.arange(n)
    low = np.sum(np.abs(c[:n] * r ** (-k.astype(float))) ** 2)
    return low


if __name__ == "__main__":
    print("gaps:", GAPS)
    print("heights:", ["%.3f" % h for h in HEIGHTS], " m(E) = %.5f" % (1 - sum(b - a for a, b in GAPS) / TWO_PI))
    # fine grid of E for the prediction
    NS = 2 ** 17
    s_all = TWO_PI * (np.arange(NS) + 0.5) / NS
    sE = s_all[in_E(s_all)]
    # control: quadrature vs boundary derivative from the series (rough)
    M = 2 ** 20
    L = 30.0
    r = 1.0 - L / M
    Hr = H_on_circle(M, r)
    Mc = 2 ** 22
    H1 = H_on_circle(Mc, 1.0)
    tc = TWO_PI * (np.arange(Mc) + 0.5) / Mc  # not used for H (grid points are k/Mc); see below
    tgrid = TWO_PI * np.arange(Mc) / Mc
    Egrid = in_E(tgrid)
    chit = np.imag(H1)                         # conjugate function chi~ on the grid
    for w in [0.8, 1.2, 2.0, 4.0, 8.0]:
        b = beta_E(sE, w)
        P = np.sum(b > 1) / NS
        b2 = beta_E(sE[::64], w, nodes=1024)
        print("\nw = %.2f: phi(0) = %.4f, beta on E in [%.3f, %.3f], P(w) = m(E cap {beta>1}) = %.5f, "
              "quadrature check max|b(256)-b(1024)| = %.1e" % (w, np.exp(-w * CHAT[0].real), b.min(), b.max(), P,
                                                              np.max(np.abs(b[::64] - b2))))
        # number of components of E cap {beta>1} and E minus it, on the grid
        mask = np.zeros(NS, dtype=bool)
        idx = np.where(in_E(s_all))[0]
        mask[idx[b > 1]] = True
        ncomp = np.sum(mask & ~np.roll(mask, 1))
        print("   E cap {beta>1} has %d components on the grid; E has %d arcs" % (ncomp, len(GAPS)))
        # beta on the circle grid (for O), by interpolation of the quadrature values on the E grid
        bE_grid = np.interp(tgrid, sE, b, period=TWO_PI)
        O = Egrid & (bE_grid > 1)
        Ebad = Egrid & ~(bE_grid > 1)
        for n in [256, 1024, 4096, 16384]:
            low = S_n_rtrick(w, n, Hr, M, r)
            chi_c = chi_of(tgrid)
            full = np.mean(np.exp(-2 * n * w * chi_c))
            off = np.mean(np.where(Egrid, 0.0, np.exp(-2 * n * w * chi_c)))
            S = full - low
            # circle computations: psi^n on E = exp(i n (-w chi~ - t))
            ph = np.exp(1j * n * (-w * chit - tgrid))
            u = np.where(O, ph, 0)
            v = np.where(Ebad, ph, 0)
            U = np.fft.fft(u) / Mc
            V = np.fft.fft(v) / Mc
            # nonnegative frequencies k = 0..Mc/2-1, negative k = Mc/2..Mc-1
            Pm_u = np.sum(np.abs(U[Mc // 2:]) ** 2)
            Pp_v = np.sum(np.abs(V[:Mc // 2]) ** 2)
            Pp_E = np.sum(np.abs(U[:Mc // 2] + V[:Mc // 2]) ** 2)
            print("   n=%5d: S_n=%.5f (S_n-P=%+.4f; off-E mass %.4f)  ||P+(1_E psi^n)||^2=%.5f (%+.4f)  "
                  "(i) ||P-(1_{E&O}psi^n)||^2=%.2e  (ii) ||P+(1_{E-O}psi^n)||^2=%.2e"
                  % (n, S, S - P, off, Pp_E, Pp_E - P, Pm_u, Pp_v))
