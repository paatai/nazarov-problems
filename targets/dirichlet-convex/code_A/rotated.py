"""Rotated ellipses: semi-axes X (along u=(cos phi, sin phi)) and Y (along v), centre c (lattice units).
Usage: python3 rotated.py osf Y A_list phi_list [cx cy]"""
import sys, time
import numpy as np
from lebesgue import lebesgue_rows, G_table


def rows_rot_ellipse(X, Y, phi, cx=0.0, cy=0.0):
    c, s = np.cos(phi), np.sin(phi)
    al = c * c / X**2 + s * s / Y**2
    be = c * s * (1 / X**2 - 1 / Y**2)
    ga = s * s / X**2 + c * c / Y**2
    nmax = np.sqrt(al / (al * ga - be * be))
    n = np.arange(int(np.ceil(cy - nmax)), int(np.floor(cy + nmax)) + 1)
    y = n - cy
    disc = be * be * y * y - al * (ga * y * y - 1)
    disc = np.clip(disc, 0, None)
    lo = (-be * y - np.sqrt(disc)) / al + cx
    hi = (-be * y + np.sqrt(disc)) / al + cx
    l = np.ceil(lo - 1e-12).astype(np.int64)
    r = np.floor(hi + 1e-12).astype(np.int64)
    return n, l, r


def cont_rot_ellipse(X, Y, phi, nth=400000):
    c, s = np.cos(phi), np.sin(phi)
    # zeta = T xi, T = diag(X,Y) R^T, R = [[c,-s],[s,c]] columns u,v; T^{-1} = R diag(1/X,1/Y)
    Tinv = np.array([[c, -s], [s, c]]) @ np.diag([1 / X, 1 / Y])
    th = (np.arange(nth) + 0.5) * (2 * np.pi / nth)
    e = np.stack([np.cos(th), np.sin(th)])
    w = Tinv @ e
    R = 0.5 / np.max(np.abs(w), axis=0)
    rr, G = G_table(R.max())
    return np.interp(R, rr, G).mean() * 2 * np.pi


if __name__ == "__main__":
    osf = float(sys.argv[1]); Y = float(sys.argv[2])
    As = [float(v) for v in sys.argv[3].split(",")]
    phis = [float(v) for v in sys.argv[4].split(",")]
    cx = float(sys.argv[5]) if len(sys.argv) > 5 else 0.0
    cy = float(sys.argv[6]) if len(sys.argv) > 6 else 0.0
    print(f"# osf={osf} Y={Y} centre=({cx},{cy})")
    print("#    phi       A          L         Lt    L/Lt  L/sqrtY Lt/sqrtY  sec")
    for phi in phis:
        for A in As:
            X = A * Y
            t = time.time()
            n, l, r = rows_rot_ellipse(X, Y, phi, cx, cy)
            width = (r - l).max() + 1
            span = max(np.abs(l).max(), np.abs(r).max())
            M1 = int(osf * (2 * span + 4)); M2 = int(osf * (len(n) + 4))
            # |D(-x)| = |D(x)| always (real coefficients), so half range in x1 is fine
            L = lebesgue_rows(n, l, r, M1, M2, x1_half=True)
            Lt = cont_rot_ellipse(X, Y, phi)
            print(f"{phi:8.5f} {A:7.1f} {L:10.4f} {Lt:10.4f} {L/Lt:7.4f} {L/np.sqrt(Y):7.4f} {Lt/np.sqrt(Y):7.4f} {time.time()-t:5.1f}", flush=True)
