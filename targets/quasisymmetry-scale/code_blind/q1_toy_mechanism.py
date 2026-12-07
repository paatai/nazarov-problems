"""Sanity check of the Q1 mechanism at the wavelength scale (evidence only, toy function).

Toy entire function  Psi(w) = exp(A (e^w - 1)) - 1  (Psi(0)=0).  On |w| <= rho < 3*pi/2 it has the properties used in
the proof (|Psi+1| <= e^{-A} for |Im w| >= pi/2; |Psi+1| <= 1 for Re w <= 0; huge in the half-strip), like the NPS function.

u := Re T_n f,  f(zeta) = Phi_n(rho zeta/delta),  delta = tan(r/2), r = c/n, Phi_n = Taylor polynomial of degree n of Psi.
For an entire g the path integral  g(W) + (1/W) int_gamma g(w) K_n(x, w/W) dw  is path independent and equals T_n g when g is
a polynomial of degree <= n; with g = Psi + 1 instead of Phi_n + 1 the difference is bounded by (1+2K_c) * Taylor tail, and the
Cauchy bound below shows the tail is < exp(-40000) for the parameters used, so the computed values are those of a genuine
u in H_n up to quadrature error.

We evaluate u on a grid of the disc B(N, c/n) (in W = rho zeta/delta coordinates), using the bent path of the proof,
and report: max of u off the half-strip {Re W > 0, |Im W| <= pi/2} and outside {|W| < m} for several m, and the
positive area fraction.
"""
import numpy as np

A = 50.0
rho = 3.0
n = 100000


def K_and_P(n, x, t, mmax=80):
    """K_n(x,t) for arrays x (P,1), t (P,Q); also P_n(cos theta) = 2F1(-n,n+1;1;x) for x (P,1)."""
    term = -(n * (n + 1.0)) * x * np.ones_like(t)          # m = 1 term of K (times (1-t)^0)
    K = term.copy()
    pterm = -(n * (n + 1.0)) * x                           # m = 1 term of P_n: (-n)(n+1)x/(1!)^2
    P = 1.0 + pterm
    for m in range(2, mmax):
        fac = (-n + m - 1.0) * (n + m) * x
        term = term * fac * (1 - t) / (m * (m - 1.0))
        pterm = pterm * fac / (m * m)
        K = K + term
        P = P + pterm
        if np.max(np.abs(term)) < 1e-18 and np.max(np.abs(pterm)) < 1e-18:
            break
    return K, P


def gl_panels(L, nodes=24):
    """composite Gauss-Legendre on [0,1] for a leg of length L, graded near tau=0 (w=0)."""
    br = [0.0]
    for b in (0.002, 0.005, 0.01, 0.02, 0.04, 0.08, 0.15, 0.3, 0.6, 1.2, 2.0, 3.0, 4.0, 6.0):
        if b < L:
            br.append(b / L)
    br.append(1.0)
    xg, wg = np.polynomial.legendre.leggauss(nodes)
    T, Wt = [], []
    for a, b in zip(br[:-1], br[1:]):
        T.append(0.5 * (b - a) * xg + 0.5 * (a + b))
        Wt.append(0.5 * (b - a) * wg)
    return np.concatenate(T), np.concatenate(Wt)


def g(w):
    return np.exp(A * (np.exp(w) - 1.0))                  # = Psi + 1


def u_values(c, Wpts):
    delta = np.tan(c / (2.0 * n))
    zeta = delta * Wpts / rho
    x = (np.abs(zeta) ** 2 / (1 + np.abs(zeta) ** 2))
    out = np.empty(len(Wpts))
    for idx, (W, xx) in enumerate(zip(Wpts, x)):
        legs = []
        if W.real <= 0:
            legs.append((0.0, W))
        else:
            s = 1.0 if W.imag >= 0 else -1.0
            legs.append((0.0, 1j * s * np.pi / 2))
            legs.append((1j * s * np.pi / 2, W))
        integral = 0.0 + 0.0j
        for a, b in legs:
            tau, wt = gl_panels(abs(b - a))
            w = a + tau * (b - a)
            K, _ = K_and_P(n, np.array([[xx]]), (w / W)[None, :])
            integral += np.sum(g(w) * K[0] * wt) * (b - a) / W
        _, P = K_and_P(n, np.array([[xx]]), np.zeros((1, 1)))
        out[idx] = (g(W) + integral).real - P[0, 0]
    return out


if __name__ == "__main__":
    # Cauchy bound for the Taylor tail of exp(A(e^w-1)) at radius rho: |a_k| <= exp(A(e^s-1))/s^k, take s = 6
    s = 6.0
    log_tail = A * (np.exp(s) - 1) + (n + 1) * np.log(rho / s) - np.log(1 - rho / s)
    print("log of Taylor-tail bound on |w|<=%.1f for n=%d: %.0f" % (rho, n, log_tail))
    for c in (1.5, 2.0, 2.3):
        h = 2 * rho / 120
        X, Y = np.meshgrid(np.arange(-rho + h / 2, rho, h), np.arange(-rho + h / 2, rho, h))
        Wg = (X + 1j * Y).ravel()
        Wg = Wg[np.abs(Wg) <= rho]
        half = (Wg.real > 0) & (np.abs(Wg.imag) <= np.pi / 2)
        off = ~half
        u_off = u_values(c, Wg[off])
        frac_half = half.mean()
        print("c=%.1f (J0(c)/2=%.4f): grid pts=%d, half-strip area fraction=%.4f" % (c, 0.5 * np.interp(c, [1.5, 2.0, 2.3], [0.5118, 0.2239, 0.0555]), len(Wg), frac_half))
        for m in (0.0, 0.25, 0.5, 1.0):
            sel = np.abs(Wg[off]) >= m
            print("    off half-strip, |W|>=%.2f: max u = %+.4f, positive fraction of disc = %.4f"
                  % (m, u_off[sel].max(), (u_off[sel] > 0).sum() / len(Wg)))
