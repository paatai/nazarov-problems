"""Hostile audit C: independent re-check of Cor. 4.9 (constructor_C.md; code_C/certify_gauge.py).

Same mesh and gauge as certify_gauge.py (built with the constructor's spiral_mesh / optimize_gauge, n=24, delta=0.02,
gauge optimized at the right end of each beta-interval).  Independent parts:
  (a) exact rational recomputation of the P1 gradients from the float nodes and nodal values -> rigorous bound on the
      float error of G (certify_gauge.py assumes 1e-10);
  (b) combinatorial tiling check: every triangle positively oriented in exact arithmetic, and the oriented boundary
      2-chain of the triangulation equals the boundary polygon (so, by the degree argument, the triangles tile P);
  (c) an independent interval bound of tau_g^2 over P for beta in each interval, using a DIFFERENT formula
      (the direct form of Lemma 4.5(c): 1 + tau^2 = (1 + beta^2 |X|^2)((1 - beta X.grad g)^2 + |grad g|^2)),
      with outward rounding by one ulp per operation (np.nextafter; IEEE ops are correctly rounded), own sub-boxes;
  (d) non-rigorous cross-check of the containment Sigma_beta in P: boundary radius of Sigma_beta by root finding on a
      fine (theta, beta) grid versus the radial function of the polygon P.
Run: OMP_NUM_THREADS=1 nice -n 10 python3 -B independent_certificate_check.py > independent_certificate_check_output.txt

Origin: targets/boundary-doubling-lipschitz/code_hostile_C/independent_certificate_check.py
(md5 136b61f1c6d6b610f4ba223e7c63a9ea); the only change is that the modules gauge_sector.py and spiral_pencil_fem.py
are imported from the directory of this file.
"""
import os
import sys
from fractions import Fraction

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np  # noqa: E402
from scipy.optimize import brentq  # noqa: E402

import gauge_sector as gs  # noqa: E402
import spiral_pencil_fem as spf  # noqa: E402

PSI = lambda x: 0.3 + 0.5 * np.cos(2 * x)
dn = lambda x: np.nextafter(x, -np.inf)
upr = lambda x: np.nextafter(x, np.inf)


def imul(alo, ahi, blo, bhi):
    p = np.stack([alo * blo, alo * bhi, ahi * blo, ahi * bhi])
    return dn(p.min(0)), upr(p.max(0))


def isq(lo, hi):
    a, b = lo * lo, hi * hi
    l = np.where((lo <= 0) & (hi >= 0), 0.0, dn(np.minimum(a, b)))
    return l, upr(np.maximum(a, b))


def exact_gradients(z, tri, g):
    err = 0.0
    Gf = np.einsum("ei,eid->ed", g[tri], gs.geometry(z, tri)[1])
    for e, (i, j, k) in enumerate(tri):
        P0 = [Fraction(float(c)) for c in z[i]]
        P1 = [Fraction(float(c)) for c in z[j]]
        P2 = [Fraction(float(c)) for c in z[k]]
        g0, g1, g2 = Fraction(float(g[i])), Fraction(float(g[j])), Fraction(float(g[k]))
        d1 = (P1[0] - P0[0], P1[1] - P0[1])
        d2 = (P2[0] - P0[0], P2[1] - P0[1])
        det = d1[0] * d2[1] - d1[1] * d2[0]
        assert det > 0, "triangle not positively oriented (exact arithmetic)"
        a, b = g1 - g0, g2 - g0
        Gx = (d2[1] * a - d1[1] * b) / det
        Gy = (-d2[0] * a + d1[0] * b) / det
        err = max(err, abs(float(Gx - Fraction(float(Gf[e, 0])))), abs(float(Gy - Fraction(float(Gf[e, 1])))))
    return Gf, err


def tiling_check(tri, bmask, z):
    from collections import Counter
    c = Counter()
    for (i, j, k) in tri:
        for (a, b) in ((i, j), (j, k), (k, i)):
            if c[(b, a)] > 0:
                c[(b, a)] -= 1
            else:
                c[(a, b)] += 1
    rem = sorted([e for e, m in c.items() for _ in range(m)])
    bidx = np.nonzero(bmask)[0]
    ang = np.arctan2(z[bidx, 1], z[bidx, 0]) % (2 * np.pi)
    bidx = bidx[np.argsort(ang)]
    poly = sorted([(int(bidx[s]), int(bidx[(s + 1) % len(bidx)])) for s in range(len(bidx))])
    return rem == poly, len(rem), len(poly)


def boxes(z, tri, m):
    p = z[tri]
    los, his = [], []
    # explicit list of sub-triangles of the standard m-subdivision (up and down triangles)
    subs = []
    for i in range(m):
        for j in range(m - i):
            subs.append(((i, j), (i + 1, j), (i, j + 1)))
            if i + j + 2 <= m:
                subs.append(((i + 1, j), (i + 1, j + 1), (i, j + 1)))
    assert len(subs) == m * m
    for s in subs:
        V = []
        for (i, j) in s:
            V.append(p[:, 0] + (i / m) * (p[:, 1] - p[:, 0]) + (j / m) * (p[:, 2] - p[:, 0]))
        V = np.stack(V, 1)
        los.append(V.min(1) - 1e-13)
        his.append(V.max(1) + 1e-13)
    return np.stack(los, 1), np.stack(his, 1)


def tau2_upper_direct(G, eG, lo, hi, b1, b2):
    z1lo, z1hi, z2lo, z2hi = lo[..., 0], hi[..., 0], lo[..., 1], hi[..., 1]
    s1 = isq(z1lo, z1hi)
    s2 = isq(z2lo, z2hi)
    r2lo, r2hi = dn(s1[0] + s2[0]), upr(s1[1] + s2[1])
    # x2 = 4 r2/(1+r2)^2: increasing on [0,1], decreasing on [1, inf), max 1
    def x2_up(r):
        den = dn(dn(1.0 + r) * dn(1.0 + r))
        return upr(upr(4.0 * r) / den)
    x2hi = np.where((r2lo <= 1) & (r2hi >= 1), 1.0, np.where(r2hi < 1, x2_up(r2hi), x2_up(r2lo)))
    G1lo, G1hi = (G[:, 0] - eG)[:, None], (G[:, 0] + eG)[:, None]
    G2lo, G2hi = (G[:, 1] - eG)[:, None], (G[:, 1] + eG)[:, None]
    # XG = G . Xe = -G1 z2 + G2 z1
    a = imul(G1lo, G1hi, -z2hi, -z2lo)
    c = imul(G2lo, G2hi, z1lo, z1hi)
    XGlo, XGhi = dn(a[0] + c[0]), upr(a[1] + c[1])
    bX = imul(np.full_like(XGlo, b1), np.full_like(XGhi, b2), XGlo, XGhi)
    Alo, Ahi = dn(1.0 - bX[1]), upr(1.0 - bX[0])
    A2hi = isq(Alo, Ahi)[1]
    Gm2 = upr(upr(np.maximum(G1lo ** 2, G1hi ** 2)) + upr(np.maximum(G2lo ** 2, G2hi ** 2)))
    s = upr(1.0 + r2hi)
    lam_inv2 = upr(s * s) / 4.0
    gg = upr(Gm2 * lam_inv2)
    one_plus = upr(1.0 + upr(upr(b2 * b2) * x2hi))
    return upr(upr(one_plus * upr(A2hi + gg)) - 1.0)


def radial_polygon(z, bmask, theta):
    bidx = np.nonzero(bmask)[0]
    ang = np.arctan2(z[bidx, 1], z[bidx, 0]) % (2 * np.pi)
    o = np.argsort(ang)
    P = z[bidx[o]]
    Q = np.roll(P, -1, axis=0)
    out = np.empty(len(theta))
    for k, th in enumerate(theta):
        d = np.array([np.cos(th), np.sin(th)])
        # ray t d hits segment P + s (Q - P): solve t d = P + s (Q-P)
        E = Q - P
        det = d[0] * (-E[:, 1]) - d[1] * (-E[:, 0])
        t = (P[:, 0] * (-E[:, 1]) - P[:, 1] * (-E[:, 0])) / det
        s = (d[0] * P[:, 1] - d[1] * P[:, 0]) / det
        ok = (s >= -1e-12) & (s <= 1 + 1e-12) & (t > 0)
        out[k] = t[ok].min()
    return out


def sigma_radius(theta, beta):
    f = lambda rho: 1 - rho ** 2 - 2 * rho * PSI(theta - beta * np.log(2 * rho / (1 + rho ** 2)))
    return brentq(f, 1e-6, 3.0, xtol=1e-14)


if __name__ == "__main__":
    print("Independent re-check of Cor. 4.9 (hostile audit C)\n")
    overall = True
    for (b1, b2, nsub, m) in [(0.99, 1.04, 5, 16), (1.04, 1.08, 4, 16), (1.08, 1.12, 4, 16), (1.12, 1.15, 6, 24)]:
        bmid = 0.5 * (b1 + b2)
        z0, tri, bmask = spf.spiral_mesh(PSI, bmid, 24)
        z = 1.02 * z0
        g, hist = gs.optimize_gauge(z, tri, b2)
        G, eG_exact = exact_gradients(z, tri, g)
        okt, nrem, npoly = tiling_check(tri, bmask, z)
        dets = []
        p = z[tri]
        d1, d2 = p[:, 1] - p[:, 0], p[:, 2] - p[:, 0]
        area = 0.5 * (d1[:, 0] * d2[:, 1] - d1[:, 1] * d2[:, 0])
        lo, hi = boxes(z, tri, m)
        eG = max(10 * eG_exact, 1e-14)
        Tsub = []
        for (c1, c2) in zip(np.linspace(b1, b2, nsub + 1)[:-1], np.linspace(b1, b2, nsub + 1)[1:]):
            Tsub.append(float(np.sqrt(max(tau2_upper_direct(G, eG, lo, hi, c1, c2).max(), 0.0))))
        Tcert = max(Tsub)
        # (d) containment cross-check on a fine grid
        th = np.linspace(0, 2 * np.pi, 4000, endpoint=False)
        rP = radial_polygon(z, bmask, th)
        worst = np.inf
        for bb in np.linspace(b1, b2, 21):
            rS = np.array([sigma_radius(t, bb) for t in th])
            worst = min(worst, (rP - rS).min())
        print(f"=== beta in [{b1}, {b2}]: final sampled max tau of the gauge (constructor optimizer) = {hist[-1][1]:.4f}")
        print(f"  (a) exact-rational gradient check: max |G_float - G_exact| = {eG_exact:.2e} (certify_gauge.py pads by 1e-10)")
        print(f"  (b) tiling: all {len(tri)} triangles positively oriented (exact); boundary chain = polygon: {okt} "
              f"({nrem} vs {npoly} edges); min triangle area {area.min():.2e}")
        print(f"  (c) independent interval bound (direct form, 1-ulp outward rounding, m={m} -> {m * m} sub-boxes/triangle, "
              f"{nsub} beta-subintervals): sup tau <= {Tcert:.4f}  [" + ", ".join(f"{t:.4f}" for t in Tsub) + "]")
        print(f"  (d) containment cross-check (4000 angles x 21 betas): min over grid of r_P - r_Sigma = {worst:.3e} (> 0 expected)")
        ok = okt and Tcert < 1 and worst > 0
        overall &= ok
        print(f"  independent verdict for this interval: {'OK' if ok else 'FAIL'}\n")
    print("OVERALL:", "Cor. 4.9 independently confirmed" if overall else "NOT confirmed")
