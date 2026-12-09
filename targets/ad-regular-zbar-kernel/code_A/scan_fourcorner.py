"""Scan deformations of the four-corner set: J_K / J_C (energy per scale), Richardson-extrapolated in L.
Errors decay like m^{-L}; extrapolation J_inf ~ J_L + (J_L - J_{L-1})/(m-1)."""
import numpy as np
import sys
from ss_energy import points, Q_value, KZ, KC


def J_est(ifs, L, x0=0.3 + 0.1j):
    Q = []
    for l in (L - 2, L - 1, L):
        p, w = points(ifs, l, x0)
        Q.append([Q_value(p, w, k)[0] for k in (KZ, KC)])
    Q = np.array(Q)
    J1 = 3 * (Q[1] - Q[0]); J2 = 3 * (Q[2] - Q[1])
    m = len(ifs)
    Jx = J2 + (J2 - J1) / (m - 1)
    return J2, Jx


def ifs_general(cells):
    """cells: list of (ratio, rot, centre v): S(z) = v + ratio e^{i rot} z  (attractor in a neighbourhood of 0)"""
    return [(r * np.exp(1j * a), v, False) for (r, a, v) in cells]


def fourcorner(lam=1.0, alpha=0.0, rho=0.25, alt=False):
    vs = np.array([1 + 1j * lam, -1 + 1j * lam, -1 - 1j * lam, 1 - 1j * lam])
    rots = [alpha, -alpha, alpha, -alpha] if alt else [alpha] * 4
    # S(z) = v(1-rho) + rho e^{i a} z keeps corners near v
    return [(rho * np.exp(1j * a), v * (1 - rho), False) for v, a in zip(vs, rots)]


def fivecell(rc):
    r0 = 1 - 4 * rc
    vs = np.array([1 + 1j, -1 + 1j, -1 - 1j, 1 - 1j])
    return [(rc + 0j, v * (1 - rc), False) for v in vs] + [(r0 + 0j, 0j, False)]


if __name__ == "__main__":
    L = int(sys.argv[1]) if len(sys.argv) > 1 else 6
    out = []
    def rep(name, ifs):
        (jk, jc), (xk, xc) = J_est(ifs, L)
        s = "%-34s J_K=%.6f J_C=%.6f ratio=%.5f | extrap J_K=%.6f ratio=%.5f" % (name, jk, jc, jk / jc, xk, xk / xc)
        out.append(s); print(s, flush=True)
    rep("square", fourcorner())
    for lam in [0.5, 0.7, 0.85, 0.95, 1.05, 1.2, 1.5]:
        rep("rectangle lam=%.2f" % lam, fourcorner(lam=lam))
    for a in [5, 10, 20, 30, 45, 60, 90]:
        rep("rot alpha=%ddeg" % a, fourcorner(alpha=np.deg2rad(a)))
    for a in [10, 20, 30, 45]:
        rep("alt rot alpha=+-%ddeg" % a, fourcorner(alpha=np.deg2rad(a), alt=True))
    open('scan_fourcorner_L%d.txt' % L, 'w').write('\n'.join(out) + '\n')
