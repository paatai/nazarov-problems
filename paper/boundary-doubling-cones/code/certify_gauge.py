"""Computer-assisted certificate for the corollary on psi = 0.3 + 0.5 cos(2x) in Section 10 of the paper (Theorem U').

Profile psi = 0.3 + 0.5 cos(2x) (m_X = 1, so Theorem U needs |beta| < 1).  For a beta-interval [b1, b2]:
  (1) mesh P = (1+delta) * (ring mesh of Sigma_{beta_mid}) in the stereographic chart (spiral_pencil_fem.spiral_mesh);
  (1') tiling: every triangle is positively oriented in exact rational arithmetic, and the oriented boundary chain of the
      triangulation (edges not cancelled by an oppositely oriented edge) is exactly the boundary polygon of P, whose
      nodes, sorted by angle, have positive consecutive cross products (so the polygon is star-shaped about 0); by the
      degree argument the closed triangles cover the closed polygon P;
  (2) containment: Sigma_beta is a subset of P for every beta in [b1, b2].  Sigma_beta = {F > 0} is star-shaped about z = 0
      (F decreasing along rays, since beta max|psi'| < 2), and P is star-shaped, so it suffices that F <= 0 on the boundary
      of P.  F is sampled on the boundary edges and on a beta grid; the gaps are covered by explicit Lipschitz bounds;
  (3) gauge: P1 function g on P optimized at beta = b2 (gauge_sector.optimize_gauge);
  (3') gradients: the P1 gradients G are recomputed in exact rational arithmetic from the floating-point nodes and nodal
      values, and the script checks that the floating-point error is below the padding eG = 1e-10 used in (4);
  (4) bound: on every triangle grad g is constant; each triangle is split into m^2 sub-triangles, and on the padded
      bounding box of each, tau_g^2 is bounded above by interval arithmetic, with beta itself an interval:
         tau^2 = (1 + beta^2 x2) (|q|^2 (1+r2)^2/4 + beta^2 (q.Xe)^2),   q = G - beta f Xe,   Xe = (-z2, z1),
         r2 = |z|^2,  x2 = 4 r2/(1+r2)^2,  f = 4/((1+r2)^2 + 4 beta^2 r2).
      All interval operations are rounded outward by a relative padding of 1e-12 (much larger than the float64 error).
If max tau^2 < 1 on P for all beta in [b1, b2], then tan(theta_g) < 1 and Theorem U' applies for every such beta.

Origin: targets/boundary-doubling-lipschitz/code_C/certify_gauge.py (md5 2ccd5fc3959c17cabc6b5cf900c42e19), with the code
fixes of the hostile audit (audit_hostile_C.md, m3 and m4): the tiling check (1') and the exact gradient check (3') follow
tiling_check and exact_gradients of code_hostile_C/independent_certificate_check.py, and the right end of the interval
[1.12, 1.15] is np.nextafter(1.15, 2.0), the smallest double above 1.15, so that the interval contains 1.15.

Run (single core):  OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 nice -n 10 python3 -u -B certify_gauge.py > certify_gauge_output.txt
"""
import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

import sys
from collections import Counter
from fractions import Fraction

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np  # noqa: E402

import gauge_sector as gs  # noqa: E402
import spiral_pencil_fem as spf  # noqa: E402

A0, A1 = 0.3, 0.5
PSI = lambda x: A0 + A1 * np.cos(2 * x)
PSI_ABS_MAX = A0 + A1
DPSI_ABS_MAX = 2 * A1
PAD = 1e-12
EG = 1e-10


def down(x):
    return x - PAD * (np.abs(x) + 1e-300)


def up(x):
    return x + PAD * (np.abs(x) + 1e-300)


def imul(alo, ahi, blo, bhi):
    c = np.stack([alo * blo, alo * bhi, ahi * blo, ahi * bhi])
    return down(c.min(0)), up(c.max(0))


def isq_hi(lo, hi):
    return up(np.maximum(lo * lo, hi * hi))


def isq(lo, hi):
    l2 = np.where((lo <= 0) & (hi >= 0), 0.0, np.minimum(lo * lo, hi * hi))
    return down(l2), up(np.maximum(lo * lo, hi * hi))


def boundary_F(z, beta):
    rho = np.hypot(z[..., 0], z[..., 1])
    th = np.arctan2(z[..., 1], z[..., 0])
    return 1 - rho ** 2 - 2 * rho * PSI(th - beta * np.log(2 * rho / (1 + rho ** 2))), rho


def boundary_polygon(z, bmask):
    """boundary node indices sorted by angle; asserts positive consecutive cross products (star-shaped about 0)."""
    bidx = np.nonzero(bmask)[0]
    ang = np.arctan2(z[bidx, 1], z[bidx, 0]) % (2 * np.pi)
    bidx = bidx[np.argsort(ang)]
    P0 = z[bidx]
    P1 = np.roll(P0, -1, axis=0)
    cross = P0[:, 0] * P1[:, 1] - P0[:, 1] * P1[:, 0]
    assert cross.min() > 0, "boundary of P is not star-shaped about 0"
    return bidx


def tiling_check(z, tri, bmask):
    """exact orientation of all triangles, and oriented boundary chain of the triangulation == boundary polygon."""
    for (i, j, k) in tri:
        P0 = [Fraction(float(c)) for c in z[i]]
        P1 = [Fraction(float(c)) for c in z[j]]
        P2 = [Fraction(float(c)) for c in z[k]]
        det = (P1[0] - P0[0]) * (P2[1] - P0[1]) - (P1[1] - P0[1]) * (P2[0] - P0[0])
        assert det > 0, "triangle not positively oriented (exact arithmetic)"
    c = Counter()
    for (i, j, k) in tri:
        for (a, b) in ((i, j), (j, k), (k, i)):
            if c[(b, a)] > 0:
                c[(b, a)] -= 1
            else:
                c[(a, b)] += 1
    rem = sorted([e for e, m in c.items() for _ in range(m)])
    bidx = boundary_polygon(z, bmask)
    poly = sorted([(int(bidx[s]), int(bidx[(s + 1) % len(bidx)])) for s in range(len(bidx))])
    return rem == poly, len(rem), len(poly)


def exact_gradient_error(z, tri, g, G):
    """max |G - G_exact| over all triangles, G_exact the exact P1 gradient of the float nodal data."""
    err = 0.0
    for e, (i, j, k) in enumerate(tri):
        P0 = [Fraction(float(c)) for c in z[i]]
        P1 = [Fraction(float(c)) for c in z[j]]
        P2 = [Fraction(float(c)) for c in z[k]]
        g0, g1, g2 = Fraction(float(g[i])), Fraction(float(g[j])), Fraction(float(g[k]))
        d1 = (P1[0] - P0[0], P1[1] - P0[1])
        d2 = (P2[0] - P0[0], P2[1] - P0[1])
        det = d1[0] * d2[1] - d1[1] * d2[0]
        a, b = g1 - g0, g2 - g0
        Gx = (d2[1] * a - d1[1] * b) / det
        Gy = (-d2[0] * a + d1[0] * b) / det
        err = max(err, abs(float(Gx - Fraction(float(G[e, 0])))), abs(float(Gy - Fraction(float(G[e, 1])))))
    return err


def containment(z, bmask, b1, b2, h=2e-5, nbeta=41):
    """max of F over the boundary of P and beta in [b1, b2], with the Lipschitz remainder."""
    bidx = boundary_polygon(z, bmask)
    P0 = z[bidx]
    P1 = np.roll(P0, -1, axis=0)
    L = np.hypot(*(P1 - P0).T)
    nseg = int(np.ceil(L.max() / h))
    s = (np.arange(nseg + 1) / nseg)[None, :, None]
    pts = P0[:, None, :] * (1 - s) + P1[:, None, :] * s
    hs = L.max() / nseg
    betas = np.linspace(b1, b2, nbeta)
    dbeta = (b2 - b1) / (nbeta - 1)
    Fmax = -np.inf
    for b in betas:
        F, rho = boundary_F(pts, b)
        Fmax = max(Fmax, F.max())
    rmin, rmax = rho.min() - hs, rho.max() + hs
    # |grad_z F| <= |d_rho F| + |d_theta F|/rho <= 2 rho + 2|psi| + 2|beta||psi'| + 2|psi'|  (rho l'(rho) = (1-rho^2)/(1+rho^2)),
    # |d_beta F| <= 2 rho |psi'| |l(rho)|, l = log(2rho/(1+rho^2)), |l| maximal at an end of [rmin, rmax]
    ell_max = max(abs(np.log(2 * rmin / (1 + rmin ** 2))), abs(np.log(2 * rmax / (1 + rmax ** 2))))
    Lz = 2 * rmax + 2 * PSI_ABS_MAX + 2 * max(abs(b1), abs(b2)) * DPSI_ABS_MAX + 2 * DPSI_ABS_MAX
    Lb = 2 * rmax * DPSI_ABS_MAX * ell_max
    bound = Fmax + Lz * hs / 2 + Lb * dbeta / 2
    return bound, Fmax, Lz, Lb, hs, dbeta, rmin, rmax


def sub_boxes(z, tri, m):
    """padded bounding boxes of the m^2 sub-triangles of every triangle; returns (e, m^2, 2) lo/hi arrays."""
    p = z[tri]
    ij = [(i, j) for i in range(m) for j in range(m - i)]
    ij2 = [(i, j) for i in range(1, m) for j in range(1, m - i + 1)]
    los, his = [], []
    for (i, j) in ij:
        b = np.array([[i, j], [i + 1, j], [i, j + 1]], float) / m
        v = p[:, 0][:, None] + b[None, :, 0:1] * (p[:, 1] - p[:, 0])[:, None] + b[None, :, 1:2] * (p[:, 2] - p[:, 0])[:, None]
        los.append(v.min(1))
        his.append(v.max(1))
    for (i, j) in ij2:
        b = np.array([[i, j], [i - 1, j], [i, j - 1]], float) / m
        v = p[:, 0][:, None] + b[None, :, 0:1] * (p[:, 1] - p[:, 0])[:, None] + b[None, :, 1:2] * (p[:, 2] - p[:, 0])[:, None]
        los.append(v.min(1))
        his.append(v.max(1))
    lo = np.stack(los, 1)
    hi = np.stack(his, 1)
    w = 1e-12 * (1 + np.abs(lo) + np.abs(hi))
    return lo - w, hi + w


def tau2_upper(G, lo, hi, b1, b2):
    """upper bound of tau^2 over the boxes [lo, hi] (e, s, 2) for beta in [b1, b2] (0 < b1 <= b2), G (e, 2) +- EG."""
    z1lo, z1hi = lo[..., 0], hi[..., 0]
    z2lo, z2hi = lo[..., 1], hi[..., 1]
    s1lo, s1hi = isq(z1lo, z1hi)
    s2lo, s2hi = isq(z2lo, z2hi)
    r2lo, r2hi = down(s1lo + s2lo), up(s1hi + s2hi)
    x2 = lambda r: 4 * r / (1 + r) ** 2
    x2hi = np.where((r2lo <= 1) & (r2hi >= 1), 1.0, np.maximum(x2(r2lo), x2(r2hi)))
    x2hi = up(x2hi)
    fhi = up(4 / down((1 + r2lo) ** 2 + 4 * b1 ** 2 * r2lo))
    flo = down(4 / up((1 + r2hi) ** 2 + 4 * b2 ** 2 * r2hi))
    bflo, bfhi = down(b1 * flo), up(b2 * fhi)
    G1lo, G1hi = (G[:, 0] - EG)[:, None], (G[:, 0] + EG)[:, None]
    G2lo, G2hi = (G[:, 1] - EG)[:, None], (G[:, 1] + EG)[:, None]
    t1lo, t1hi = imul(bflo, bfhi, z2lo, z2hi)
    q1lo, q1hi = down(G1lo + t1lo), up(G1hi + t1hi)
    t2lo, t2hi = imul(bflo, bfhi, z1lo, z1hi)
    q2lo, q2hi = down(G2lo - t2hi), up(G2hi - t2lo)
    a_lo, a_hi = imul(q1lo, q1hi, -z2hi, -z2lo)
    c_lo, c_hi = imul(q2lo, q2hi, z1lo, z1hi)
    qXlo, qXhi = down(a_lo + c_lo), up(a_hi + c_hi)
    qq = up(isq_hi(q1lo, q1hi) + isq_hi(q2lo, q2hi))
    br = up(qq * up((1 + r2hi) ** 2) / 4 + up(b2 ** 2 * isq_hi(qXlo, qXhi)))
    return up(up(1 + b2 ** 2 * x2hi) * br)


def certify(b1, b2, n=24, delta=0.02, m=16, nsub=1):
    bmid = 0.5 * (b1 + b2)
    z0, tri, bmask = spf.spiral_mesh(PSI, bmid, n)
    z = (1 + delta) * z0
    print(f"=== beta in [{b1:.4f}, {b2:.4f}] (right end {b2!r}): mesh n={n} rings at beta={bmid:.4f}, "
          f"scaled by 1+delta={1 + delta}, {len(z)} nodes, {len(tri)} triangles")
    okt, nrem, npoly = tiling_check(z, tri, bmask)
    print(f"  tiling: all triangles positively oriented (exact); boundary chain = polygon: {okt} "
          f"({nrem} unmatched edges, {npoly} polygon edges)")
    cb, Fmax, Lz, Lb, hs, db, rmin, rmax = containment(z, bmask, b1, b2)
    print(f"  containment: max F on boundary of P (sampled, beta grid) = {Fmax:.3e}; Lipschitz remainders: "
          f"L_z={Lz:.2f} * {hs:.1e}/2, L_beta={Lb:.3f} * {db:.1e}/2; certified max F <= {cb:.3e}  "
          f"-> Sigma_beta in P: {cb < 0}  (boundary rho in [{rmin:.4f}, {rmax:.4f}]; "
          f"beta*max|psi'| = {max(abs(b1), abs(b2)) * DPSI_ABS_MAX:.2f} < 2: {max(abs(b1), abs(b2)) * DPSI_ABS_MAX < 2})")
    g, hist = gs.optimize_gauge(z, tri, b2)
    print("  gauge optimized at beta=b2; continuation (k: sampled max tau): "
          + "  ".join(f"{k}: {t:.4f}" for (k, t, it) in hist))
    area, gr, lam2, Xe, x2 = gs.geometry(z, tri)
    G = np.einsum("ei,eid->ed", g[tri], gr)
    eg = exact_gradient_error(z, tri, g, G)
    print(f"  gradients: max |G_float - G_exact| = {eg:.2e} (padding {EG:.0e}): {eg < EG}")
    lo, hi = sub_boxes(z, tri, m)
    edges = np.linspace(b1, b2, nsub + 1)
    edges[-1] = b2
    T_sub = []
    rng = np.random.default_rng(0)
    worst_gap = np.inf
    for (c1, c2) in zip(edges[:-1], edges[1:]):
        tu = tau2_upper(G, lo, hi, c1, c2)
        T_sub.append(np.sqrt(tu.max()))
        # self-test of the enclosure: point values at random points of random boxes and random beta
        ne, ns = tu.shape
        ei = rng.integers(0, ne, 200000)
        si = rng.integers(0, ns, 200000)
        zz = lo[ei, si] + rng.random((200000, 2)) * (hi[ei, si] - lo[ei, si])
        bb = c1 + rng.random(200000) * (c2 - c1)
        r2 = (zz ** 2).sum(1)
        f = 4 / ((1 + r2) ** 2 + 4 * bb ** 2 * r2)
        Xz = np.stack([-zz[:, 1], zz[:, 0]], 1)
        q = G[ei] - (bb * f)[:, None] * Xz
        t2p = (1 + bb ** 2 * 4 * r2 / (1 + r2) ** 2) * ((q ** 2).sum(1) * (1 + r2) ** 2 / 4 + bb ** 2 * (q * Xz).sum(1) ** 2)
        worst_gap = min(worst_gap, (tu[ei, si] - t2p).min())
    assert worst_gap >= 0, "interval enclosure violated"
    t_samp = np.sqrt(gs.tau2(G, b2, lam2, Xe, x2)[0].max())
    T_cert = max(T_sub)
    print(f"  sampled max tau at beta=b2: {t_samp:.4f};  certified sup over P: tau <= {T_cert:.4f} "
          f"(m={m}: {lo.shape[1]} boxes per triangle; {nsub} beta-subintervals: "
          + ", ".join(f"{t:.4f}" for t in T_sub) + ")")
    print(f"  self-test: 2e5 random (box point, beta) per subinterval; min(upper bound - point value of tau^2) = {worst_gap:.2e} >= 0")
    ok = okt and (eg < EG) and (cb < 0) and (T_cert < 1)
    print(f"  CERTIFIED tan(theta_g) < 1 for all beta in [{b1:.4f}, {b2:.4f}]: {ok}")
    print()
    return ok, T_cert


if __name__ == "__main__":
    print("Computer-assisted certificate for Theorem U': psi = 0.3 + 0.5 cos(2x) (Theorem U covers |beta| < 1)")
    print(f"Python {sys.version.split()[0]}, NumPy {np.__version__}\n")
    results = []
    for (b1, b2, nsub) in [(0.99, 1.04, 5), (1.04, 1.08, 4), (1.08, 1.12, 4), (1.12, np.nextafter(1.15, 2.0), 3),
                           (1.15, 1.17, 2)]:
        ok, T = certify(b1, b2, nsub=nsub)
        results.append((b1, b2, ok, T))
    print("Summary: " + "; ".join(f"[{a:.2f},{b:.2f}]: tau<={T:.4f} {'OK' if ok else 'FAIL'}" for (a, b, ok, T) in results))
