"""Paper audit 1: independent re-evaluation (evidence only) of stored polynomial witnesses of Table 3.

p(z) = sum_{k=1}^n c_k z^k (coefficients from ../code/sector_min_*.json), ratio mu_p(Sigma_eps)/||p||_1 with
Sigma_eps = {|arg w| < eps}.  On each circle |z| = r the set {|arg p| < eps} is bounded by sign changes of
T+(t) = Im(e^{-i eps} p) and T-(t) = Im(e^{i eps} p); membership <=> T+ < 0 and T- > 0 (eps <= pi/2).
Crossings are located by bisection inside the cells of a fine angular grid, and |p| is integrated piecewise by
4-point Gauss-Legendre; the radial integral uses Gauss-Legendre in r (weight r dr) at two resolutions.
This differs from the paper's scripts, which use an indicator sampled on grid points.
"""
import json
import sys

import numpy as np

D = "../code/"
GLX, GLW = np.polynomial.legendre.leggauss(4)
GLX = 0.5 * (GLX + 1)
GLW = 0.5 * GLW


def peval(c, Z):
    acc = np.zeros_like(Z)
    for ck in c[::-1]:
        acc = (acc + ck) * Z
    return acc


def ring(c, r, eps, M):
    h = 2 * np.pi / M
    t0 = (np.arange(M) + 0.29) * h
    rot_p, rot_m = np.exp(-1j * eps), np.exp(1j * eps)

    def q(t):
        return peval(c, r * np.exp(1j * t))

    def member(v):
        return ((v * rot_p).imag < 0) & ((v * rot_m).imag > 0)

    tn = t0[:, None] + GLX[None, :] * h
    vn = q(tn)
    tot = (np.abs(vn) * GLW).sum() * h
    te = np.append(t0, t0[0] + 2 * np.pi)
    ve = q(te)
    sp = np.sign((ve * rot_p).imag)
    sm = np.sign((ve * rot_m).imag)
    cross_p = sp[:-1] != sp[1:]
    cross_m = sm[:-1] != sm[1:]
    cross = cross_p | cross_m
    mem_edge = member(ve[:-1])
    plain = ~cross
    sec = ((np.abs(vn[plain]) * GLW).sum(axis=1) * mem_edge[plain]).sum() * h

    idx = np.nonzero(cross)[0]
    if len(idx):
        a = te[idx]
        b = te[idx + 1]
        bps = []
        for rot, cr in ((rot_p, cross_p), (rot_m, cross_m)):
            lo, hi = a.copy(), b.copy()
            flo = np.sign((q(lo) * rot).imag)
            for _ in range(48):
                mid = 0.5 * (lo + hi)
                fm = np.sign((q(mid) * rot).imag)
                same = fm == flo
                lo = np.where(same, mid, lo)
                hi = np.where(same, hi, mid)
            root = 0.5 * (lo + hi)
            bps.append(np.where(cr[idx], root, np.nan))
        pts = np.column_stack([a, bps[0], bps[1], b])
        pts = np.sort(np.where(np.isnan(pts), b[:, None], pts), axis=1)
        for k in range(3):
            lo, hi = pts[:, k], pts[:, k + 1]
            L = hi - lo
            mid = 0.5 * (lo + hi)
            m = member(q(mid)) & (L > 0)
            tg = lo[:, None] + GLX[None, :] * L[:, None]
            sec += ((np.abs(q(tg)) * GLW).sum(axis=1) * L * m).sum()
    return tot, sec


def ratio(c, eps_deg, nr, M):
    eps = np.radians(eps_deg)
    x, w = np.polynomial.legendre.leggauss(nr)
    rr = 0.5 * (x + 1)
    wr = 0.5 * w * rr
    T = S = 0.0
    for r, wgt in zip(rr, wr):
        tot, sec = ring(c, r, eps, M)
        T += wgt * tot
        S += wgt * sec
    return S / T, T


def main():
    cases = [("sector_min_eps90.json", 90, "0.3843 (n=24)"), ("sector_min_eps60.json", 60, "0.1690 (n=32)"),
             ("sector_min_eps45_hi2.json", 45, "0.0774 (n=128)"), ("sector_min_eps30_hi.json", 30, "0.0343 (n=96)")]
    print("ratio mu_p(Sigma_eps)/||p||_1 at beta = 0; crossings by bisection; GL in r")
    for fn, e, claim in cases:
        d = json.load(open(D + fn))
        assert abs(d["eps_deg"] - e) < 1e-12
        c = np.array(d["best_coeffs_re"]) + 1j * np.array(d["best_coeffs_im"])
        n = len(c)
        M = max(4096, 64 * n)
        for nr in (300, 600):
            rat, T = ratio(c, e, nr, M)
            print(f"  {fn:28s} deg {n:3d} eps {e:2d}  nr={nr:4d} M={M:5d}: ratio = {rat:.6f}  ||p||_1 = {T:.8f}  "
                  f"(Table 3: {claim})")
            sys.stdout.flush()


if __name__ == "__main__":
    main()
