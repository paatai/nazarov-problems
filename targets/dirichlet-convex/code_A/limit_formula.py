"""Evaluate the predicted limits for the axis-parallel centred ellipse E_{a,b} (b = 1 here, a = A):
  Lt_lim = lim L~/sqrt(lambda) = (2/pi) int_Q A(xi) dxi,   A(eta) = (a b / pi) h(eta)^{-3/2},  h = sqrt(a^2 eta1^2 + b^2 eta2^2)
  L_lim  = lim L/sqrt(lambda)  = int_Q E| sum_n A(xi+n) cos(2 pi theta_n) | dxi.
E|X| = (2/pi) int_0^inf (1 - prod_n J0(A_n t)) / t^2 dt; the K largest amplitudes exactly, the rest Gaussianised.
The singular n=0 term is handled by integrating E|X| - (2/pi)A(xi) and adding Lt_lim.
Evidence only."""
import sys
import numpy as np
from scipy.special import j0
from lebesgue import G_table


def Lt_lim(a, b, nth=400000):
    # (2/pi) int_Q A = (2/pi^2) int_{[-a/2,a/2]x[-b/2,b/2]} |z|^{-3/2} dz = (2/pi^2) int 2 sqrt(R(th)) dth
    th = (np.arange(nth) + 0.5) * (2 * np.pi / nth)
    c, s = np.abs(np.cos(th)), np.abs(np.sin(th))
    with np.errstate(divide='ignore'):
        R = np.minimum(np.where(c > 0, (a / 2) / c, np.inf), np.where(s > 0, (b / 2) / s, np.inf))
    return (2 / np.pi**2) * np.mean(2 * np.sqrt(R)) * 2 * np.pi


def amplitudes(xi1, xi2, a, b, N1, N2):
    n1 = np.arange(-N1, N1 + 1)[:, None]
    n2 = np.arange(-N2, N2 + 1)[None, :]
    h = np.sqrt(a * a * (xi1 + n1) ** 2 + b * b * (xi2 + n2) ** 2)
    Am = (a * b / np.pi) * h ** (-1.5)
    return Am.ravel()


def tail_var(a, b, N1, N2):
    # sum over n outside the box of A^2 / 2, crude integral bound (small by choice of N1,N2)
    c = (a * b / np.pi) ** 2
    t1 = 2 * sum(2.0 / (b * a * a * k * k) for k in range(N1 + 1, N1 + 20000))
    t2 = (2 * N1 + 1) * 2 * (1.0 / (2 * b**3 * N2**2))
    return c * (t1 + t2) / 2


def E_abs(amps, extra_var, K=48):
    idx = np.argpartition(amps, -K)[-K:]
    big = amps[idx]
    var_small = ((amps ** 2).sum() - (big ** 2).sum()) / 2 + extra_var
    s = np.sqrt((amps ** 2).sum() / 2 + extra_var)
    # t grid in units of 1/s; integrand (1-phi)/t^2 ~ smooth; use u = t*s
    U = 400.0
    u = np.linspace(1e-6, U, 80001)
    t = u / s
    phi = np.exp(-var_small * t * t / 2.0)   # E cos(t Z) for variance var_small Gaussian: exp(-var t^2/2)
    for A in big:
        phi = phi * j0(A * t)
    f = (1 - phi) / (t * t)
    integral = np.trapezoid(f, t) + 1.0 / t[-1]   # tail: phi ~ 0 on average
    return (2 / np.pi) * integral


def L_lim(a, b, n_s=120, n2=48, N1=12, K=48):
    N2 = int(40 * a / b) + 60
    ev = tail_var(a, b, N1, N2)
    smax = np.log(0.5 / 1e-5)
    sgrid = np.linspace(0, smax, n_s)
    xi2s = (np.arange(n2) + 0.5) / (2 * n2)          # (0, 1/2), midpoint
    vals = np.zeros(n_s)
    for i, s_ in enumerate(sgrid):
        xi1 = 0.5 * np.exp(-s_)
        acc = 0.0
        for xi2 in xi2s:
            amps = amplitudes(xi1, xi2, a, b, N1, N2)
            A0 = (a * b / np.pi) * (a * a * xi1 * xi1 + b * b * xi2 * xi2) ** (-0.75)
            acc += E_abs(amps, ev, K) - (2 / np.pi) * A0
        vals[i] = acc / n2 * 0.5      # mean over xi2 in (0,1/2) times length 1/2
        # integrate over xi1 in (0,1/2): d xi1 = xi1 ds
    integ = np.trapezoid(vals * 0.5 * np.exp(-sgrid), sgrid)
    return 4 * integ + Lt_lim(a, b)   # symmetry: 4 quadrants


if __name__ == "__main__":
    As = [float(v) for v in sys.argv[1].split(",")]
    for A in As:
        lt = Lt_lim(A, 1.0)
        ll = L_lim(A, 1.0)
        print(f"A={A:7.1f}  Lt_lim={lt:.4f}  L_lim={ll:.4f}  ratio={ll/lt:.4f}", flush=True)
