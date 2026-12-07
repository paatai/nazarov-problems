"""Limits of Theorem B for a centred ellipse with semi-axes a (along u=(cos phi, sin phi)) and b (along v), b = 1.
Lt_lim = (2/pi^2) int_{T(Q)} |z|^{-3/2} dz;  L_lim = Lt_lim + int_Q (E|X(xi)| - (2/pi) A(xi)) dxi, X = sum_n A(xi+n) cos(2 pi theta_n).
E|X| = (2/pi) int_0^inf (1 - prod J0(A_n t)) t^{-2} dt with the K largest amplitudes exact, the rest Gaussian (box |n|_inf <= N plus an
integral tail for the variance).  Midpoint grid on {0 < xi1 < 1/2} x (-1/2, 1/2), doubled (h even).  Evidence only.
Usage: python3 limit_rot.py phi A_list [ng]"""
import sys
import numpy as np
from scipy.special import j0


def Lt_lim(a, b, phi, nth=400000):
    c, s = np.cos(phi), np.sin(phi)
    Tinv = np.array([[c, -s], [s, c]]) @ np.diag([1 / a, 1 / b])
    th = (np.arange(nth) + 0.5) * (2 * np.pi / nth)
    w = Tinv @ np.stack([np.cos(th), np.sin(th)])
    R = 0.5 / np.max(np.abs(w), axis=0)
    return (2 / np.pi**2) * np.mean(2 * np.sqrt(R)) * 2 * np.pi


def E_abs(amps, var_small, K):
    idx = np.argpartition(amps, -K)[-K:]
    big = amps[idx]
    var_small = var_small + ((amps ** 2).sum() - (big ** 2).sum()) / 2
    s = np.sqrt((big ** 2).sum() / 2 + var_small)
    u = np.linspace(1e-6, 200.0, 20001)
    t = u / s
    phi = np.exp(-var_small * t * t / 2.0)
    for A in big:
        phi = phi * j0(A * t)
    return (2 / np.pi) * (np.trapezoid((1 - phi) / (t * t), t) + 1.0 / t[-1])


def L_lim(a, b, phi, ng=40, K=32):
    c, s = np.cos(phi), np.sin(phi)
    u = np.array([c, s]); v = np.array([-s, c])
    N = int(8 * a / b) + 20
    n1, n2 = np.meshgrid(np.arange(-N, N + 1), np.arange(-N, N + 1), indexing="ij")
    n1 = n1.ravel().astype(float); n2 = n2.ravel().astype(float)
    psi = np.linspace(0, 2 * np.pi, 20001)
    Ipsi = np.trapezoid((a * a * np.cos(psi) ** 2 + b * b * np.sin(psi) ** 2) ** (-1.5), psi)
    tail = (a * b / np.pi) ** 2 * Ipsi / (N + 0.5)          # approx sum_{|n|_inf > N} A^2 (integral over |eta| > N)
    xi1s = (np.arange(ng) + 0.5) / (2 * ng)
    xi2s = (np.arange(2 * ng) + 0.5) / (2 * ng) - 0.5
    acc = 0.0
    for x1 in xi1s:
        for x2 in xi2s:
            e1 = x1 + n1; e2 = x2 + n2
            h = np.sqrt(a * a * (e1 * u[0] + e2 * u[1]) ** 2 + b * b * (e1 * v[0] + e2 * v[1]) ** 2)
            amps = (a * b / np.pi) * h ** (-1.5)
            A0 = (a * b / np.pi) * np.sqrt(a * a * (x1 * u[0] + x2 * u[1]) ** 2 + b * b * (x1 * v[0] + x2 * v[1]) ** 2) ** (-1.5)
            acc += E_abs(amps, tail / 2, K) - (2 / np.pi) * A0
    integ = 2 * acc / (ng * 2 * ng) * 0.5     # mean over half-square times its area 1/2, doubled
    return integ + Lt_lim(a, b, phi)


if __name__ == "__main__":
    phi = float(sys.argv[1])
    As = [float(x) for x in sys.argv[2].split(",")]
    ng = int(sys.argv[3]) if len(sys.argv) > 3 else 40
    for A in As:
        lt = Lt_lim(A, 1.0, phi)
        ll = L_lim(A, 1.0, phi, ng=ng)
        print(f"phi={phi} A={A:6.1f} ng={ng} Lt_lim={lt:.4f} L_lim={ll:.4f} ratio={ll/lt:.4f}", flush=True)
