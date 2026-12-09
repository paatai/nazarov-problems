"""N x N grid IFS (N^2 maps of ratio 1/N^2) and 'lattice points in a disc' IFS (M maps of ratio 1/M):
does J_K/J_C -> 0 as the top-level configuration approaches the reflectionless template m_2|disc (Jaye-Nazarov)?
Also records the lower AD-density proxy  (min over x in E, r = spacing/2) mu(B(x,r))/r ~ 1/(spacing*M)."""
import numpy as np
from ss_energy import points, Q_value, KZ, KC


def J_rich(ifs, L):
    Q = []
    for l in (L - 2, L - 1, L):
        p, w = points(ifs, l, 0.0)
        Q.append([Q_value(p, w, k)[0] for k in (KZ, KC)])
    Q = np.array(Q)
    J1 = 3 * (Q[1] - Q[0]); J2 = 3 * (Q[2] - Q[1])
    m = len(ifs)
    return J2, J2 + (J2 - J1) / (m - 1)


def grid(N):
    rho = 1.0 / N**2
    xs = np.linspace(-1, 1, N)
    vs = np.array([x + 1j * y for x in xs for y in xs])
    return [(rho + 0j, v * (1 - rho), False) for v in vs], (2 / (N - 1))


def disc_lattice(R):
    pts = [x + 1j * y for x in range(-R, R + 1) for y in range(-R, R + 1) if x * x + y * y <= R * R + 1e-9]
    vs = np.array(pts) / R
    M = len(vs)
    rho = 1.0 / M
    return [(rho + 0j, v * (1 - rho), False) for v in vs], 1.0 / R


if __name__ == "__main__":
    out = []
    for N, L in [(2, 7), (3, 4), (4, 3)]:
        ifs, sp = grid(N)
        (jk, jc), (xk, xc) = J_rich(ifs, L)
        s = "grid %dx%d (M=%d, ratio 1/%d): J_K/J_C = %.6f (extrap %.6f); top spacing/cell size = %.1f" % (
            N, N, N * N, N * N, jk / jc, xk / xc, sp / (2.0 / N**2))
        out.append(s); print(s, flush=True)
    for R, L in [(1, 5), (2, 3)]:
        ifs, sp = disc_lattice(R)
        (jk, jc), (xk, xc) = J_rich(ifs, L)
        s = "disc lattice R=%d (M=%d maps, ratio 1/%d): J_K/J_C = %.6f (extrap %.6f)" % (R, len(ifs), len(ifs), jk / jc, xk / xc)
        out.append(s); print(s, flush=True)
    open('grid_family.txt', 'w').write('\n'.join(out) + '\n')
