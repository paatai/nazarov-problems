"""Stadium {|y| <= r, |x| <= l + sqrt(r^2 - y^2)} in lattice units (flat horizontal sides of length 2l, two half-disc caps of radius r).
Mixed boundary (segments of rational slope + curved arcs): the case not covered by Theorems A and E.  Evidence only.
L by lebesgue_rows; Lt = int_Q |Dtilde| with Dtilde(xi) = int_{-pi/2}^{pi/2} cos(2 pi r xi2 sin p) sin(2 pi xi1 (l + r cos p)) / (pi xi1) r cos p dp
(Gauss-Legendre in p, evaluated as a matrix product), midpoint rule on [0,1/2]^2 times 4 (D is even in each variable)."""
import sys, time
import numpy as np
from lebesgue import lebesgue_rows


def rows_stadium(l, r):
    n = np.arange(-int(np.floor(r)), int(np.floor(r)) + 1)
    X = l + np.sqrt(np.clip(r * r - n * n, 0.0, None))
    rr = np.floor(X + 1e-12).astype(np.int64)
    return n, -rr, rr


def cont_stadium(l, r, osf=4, nodes=None):
    if nodes is None:
        nodes = int(1.6 * 2 * np.pi * r * 0.75 * np.pi / 2) + 200
    p, w = np.polynomial.legendre.leggauss(nodes)
    p = p * np.pi / 2; w = w * np.pi / 2
    M1 = int(osf * (l + r)) + 8; M2 = int(osf * r) + 8
    xi1 = (np.arange(M1) + 0.5) / (2 * M1)
    xi2 = (np.arange(M2) + 0.5) / (2 * M2)
    A = np.cos(2 * np.pi * r * np.outer(xi2, np.sin(p)))                       # (M2, K)
    B = (w * r * np.cos(p))[:, None] * np.sin(2 * np.pi * np.outer(l + r * np.cos(p), xi1)) / (np.pi * xi1)[None, :]
    D = A @ B                                                                    # (M2, M1)
    return np.abs(D).mean()   # mean over [0,1/2]^2 = integral over Q, by symmetry


if __name__ == "__main__":
    osf = float(sys.argv[1]) if len(sys.argv) > 1 else 4
    lams = [float(v) for v in sys.argv[2].split(",")] if len(sys.argv) > 2 else [20, 40, 80]
    l0s = [float(v) for v in sys.argv[3].split(",")] if len(sys.argv) > 3 else [0.0, 0.3, 1.0, 3.0]
    print(f"# stadium, r = lam + 0.37, l = l0*lam; osf={osf}")
    print("#   lam    l0         L         Lt     L/Lt   L/sqrt(lam)  Lt/sqrt(lam)  sec")
    for l0 in l0s:
        for lam in lams:
            t = time.time()
            r = lam + 0.37; l = l0 * lam
            n, lo, hi = rows_stadium(l, r)
            X = l + r
            L = lebesgue_rows(n, lo, hi, int(osf * (2 * X + 4)), int(osf * (2 * r + 4)), x1_half=True)
            Lt = cont_stadium(l, r, osf=osf)
            print(f"{lam:7.1f} {l0:5.2f} {L:10.4f} {Lt:10.4f} {L/Lt:7.4f} {L/np.sqrt(lam):10.4f} {Lt/np.sqrt(lam):10.4f} {time.time()-t:6.1f}", flush=True)
