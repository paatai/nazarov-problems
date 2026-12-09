"""(1) Fixed-point (period-1 Livsic) test: F(p_i) = sum_{j != i} int_{S_j E} K(p_i - y) dmu(y), p_i = fixed point of S_i.
For a rotation-free SSC self-similar set, T bounded => F is a Holder coboundary => F(p_i)=0 for every i.
(2) 1-parameter scans: four corners + centre (5 cells), four corners + 4 edge midpoints (8 cells)."""
import numpy as np
from ss_energy import points, KZ, KC
from scan_fourcorner import J_est


def F_at_fixed_points(ifs, L):
    out = []
    for i, (a, b, refl) in enumerate(ifs):
        p = b / (1 - a)
        tot = 0j
        for j, (aj, bj, rj) in enumerate(ifs):
            if j == i:
                continue
            pts, w = points(ifs, L - 1, 0.0)
            y = aj * pts + bj
            tot += np.sum(abs(aj) * w * KZ(p - y))
        out.append(tot)
    return np.array(out)


def fourcorner(rho=0.25):
    vs = np.array([1 + 1j, -1 + 1j, -1 - 1j, 1 - 1j])
    return [(rho + 0j, v * (1 - rho), False) for v in vs]


def five(rc):
    vs = np.array([1 + 1j, -1 + 1j, -1 - 1j, 1 - 1j])
    return [(rc + 0j, v * (1 - rc), False) for v in vs] + [(1 - 4 * rc + 0j, 0j, False)]


def eight(rm):
    rc = (1 - 4 * rm) / 4
    vc = np.array([1 + 1j, -1 + 1j, -1 - 1j, 1 - 1j])
    vm = np.array([1, 1j, -1, -1j])
    return [(rc + 0j, v * (1 - rc), False) for v in vc] + [(rm + 0j, v * (1 - rm), False) for v in vm]


if __name__ == "__main__":
    out = []
    for L in (5, 6, 7):
        Fv = F_at_fixed_points(fourcorner(), L)
        out.append("four-corner, level %d: F(p_i) = %s ; |F(p_0)| = %.6f, arg/pi = %.4f" %
                   (L, np.array2string(Fv, precision=5), abs(Fv[0]), np.angle(Fv[0]) / np.pi))
        print(out[-1], flush=True)
    # compare with the size of a typical one-cell field  |K| * mass ~ 1/dist
    out.append("five cells (4 corners ratio rc + centre ratio 1-4rc):")
    for rc in [0.2, 0.21, 0.22, 0.23, 0.24, 0.245, 0.25]:
        (jk, jc), (xk, xc) = J_est(five(rc), 5)
        out.append("  rc=%.3f  ratio J_K/J_C (extrap) = %.5f" % (rc, xk / xc)); print(out[-1], flush=True)
    out.append("eight cells (4 corners + 4 midpoints ratio rm):")
    for rm in [0.0, 0.005, 0.01, 0.02, 0.03, 0.05, 0.08, 0.1]:
        if rm == 0.0:
            (jk, jc), (xk, xc) = J_est(fourcorner(), 6)
        else:
            (jk, jc), (xk, xc) = J_est(eight(rm), 4)
        out.append("  rm=%.3f  ratio J_K/J_C (extrap) = %.5f" % (rm, xk / xc)); print(out[-1], flush=True)
    open('livsic_and_families.txt', 'w').write('\n'.join(out) + '\n')
