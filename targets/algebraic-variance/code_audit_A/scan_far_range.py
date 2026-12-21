"""Middle and far range of Prop 5.1: min of det S_hat over pairs at rescaled distance >= r0.

Curated by Paata Ivanisvili.

Uses the covariance builders of two_point_nondeg.py (mpmath, 40 digits suffice away from the diagonal).
  (K) Kostlan on RP^2: separation angle theta in (0, pi/2] (RP^2 has diameter pi/2), rho = sqrt(n) theta.
  (T) O(d, 2d) on CP^1 x CP^1: separations (t1, t2) in [0, pi/2]^2 (RP^1 x RP^1), rho^2 = d t1^2 + 2d t2^2.
Prints min det S_hat over the grid points with rho >= r0, and the argmin.
"""

import sys

import mpmath as mp

import two_point_nondeg as tp

mp.mp.dps = 40


def scan_kostlan(n, r0, npts=400):
    best = None
    for k in range(1, npts + 1):
        th = (mp.pi / 2) * k / npts
        rho = mp.sqrt(n) * th
        if rho < r0:
            continue
        dS, _ = tp.schur_quantities(tp.kostlan_rp2(n, rho))
        if best is None or dS < best[0]:
            best = (dS, rho, th)
    return best


def scan_torus(d, r0, npts=60):
    n1, n2 = d, 2 * d
    best = None
    for i in range(npts + 1):
        for j in range(npts + 1):
            t1 = (mp.pi / 2) * i / npts
            t2 = (mp.pi / 2) * j / npts
            rho = mp.sqrt(n1 * t1 ** 2 + n2 * t2 ** 2)
            if rho < r0:
                continue
            al = mp.atan2(mp.sqrt(n2) * t2, mp.sqrt(n1) * t1)
            dS, _ = tp.schur_quantities(tp.torus_product(n1, n2, rho, al))
            if best is None or dS < best[0]:
                best = (dS, rho, t1, t2)
    return best


def main():
    out = []
    for r0 in ["0.5", "2"]:
        out.append("r0 = %s" % r0)
        out.append("(K) Kostlan RP^2:  n, min det S_hat over rho >= r0, at rho, theta")
        for n in [3, 4, 6, 10, 30, 100, 1000]:
            b = scan_kostlan(n, mp.mpf(r0))
            out.append("  n=%-6d min=%-14s rho=%-10s theta=%s" % (n, mp.nstr(b[0], 6), mp.nstr(b[1], 5), mp.nstr(b[2], 5)))
        out.append("(T) O(d,2d) torus:  d, min det S_hat over rho >= r0, at rho, (t1, t2)")
        for d in [2, 3, 4, 5, 10, 20, 50]:
            b = scan_torus(d, mp.mpf(r0))
            out.append("  d=%-6d min=%-14s rho=%-10s t=(%s, %s)" % (d, mp.nstr(b[0], 6), mp.nstr(b[1], 5),
                                                                   mp.nstr(b[2], 4), mp.nstr(b[3], 4)))
        out.append("")
    text = "\n".join(out)
    print(text)
    if len(sys.argv) > 1:
        with open(sys.argv[1], "w") as fh:
            fh.write(text + "\n")


if __name__ == "__main__":
    main()
