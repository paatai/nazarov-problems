"""Evidence for D7 Step 3: on the chosen coset a' + U Z^2 the dithered set R_N becomes Z^2 ∩ (convex set).

N = 10^6, theta = 2^(1/3). phi(x) = min(1 + x1/W, 1 + x2/W, 1 + (N-1-x1)/W, 1 + (N-1-x2)/W) (concave, >= 1 on [0,N-1]^2),
W = N/4. We enumerate all m with a' + U m in B_N = [-N/2, 3N/2)^2, test membership in R_N from the definition
{k.alpha} < theta(k) (phases in mpmath when close to the threshold), then check (i) the phase never wraps on the coset,
(ii) every column {m2 : (m1, m2) in R'} is an interval, (iii) R' = Z^2 ∩ conv(R') (lattice convexity).
"""
import numpy as np
from mpmath import mp, mpf, cbrt, nint, frac
from scipy.spatial import ConvexHull, Delaunay
import check_D7 as c7

mp.dps = 50
th = c7.theta
alpha = c7.alpha


def main(N=10 ** 6, c_al=0.10558):
    Lam = max(1.0, (2.0 / c_al) ** (2.0 / 3.0))
    T = mpf(Lam) * cbrt(mpf(96) * N)
    mins = c7.successive_minima(T)
    ks = [v for _, v in mins]
    pairs = [(0, 1), (0, 2), (1, 2)]
    dets = [abs(ks[i][0] * ks[j][1] - ks[i][1] * ks[j][0]) for i, j in pairs]
    i, j = pairs[int(np.argmax(dets))]
    u, up = ks[i], ks[j]
    D = max(dets)
    # a' = (n q, 0) with {a'.alpha} in [1/4, 1/2]
    a = None
    for n in range(1, 10 ** 5):
        if mpf(1) / 4 <= frac(n * alpha[0]) <= mpf(1) / 2:
            a = (n, 0)
            break
    U = np.array([[u[0], up[0]], [u[1], up[1]]], dtype=np.int64)
    Uinv = np.linalg.inv(U.astype(float))
    W = N / 4.0
    # parallelogram X = U^{-1}(B_N - a'): bounding box of its vertices
    corners = np.array([[-N / 2, -N / 2], [3 * N / 2, -N / 2], [-N / 2, 3 * N / 2], [3 * N / 2, 3 * N / 2]]) - np.array(a)
    xv = corners @ Uinv.T
    lo = np.floor(xv.min(axis=0)).astype(int) - 1
    hi = np.ceil(xv.max(axis=0)).astype(int) + 1
    m1, m2 = np.meshgrid(np.arange(lo[0], hi[0] + 1), np.arange(lo[1], hi[1] + 1), indexing="ij")
    m = np.stack([m1.ravel(), m2.ravel()], axis=1).astype(np.int64)
    k = a + m @ U.T
    inbox = (k[:, 0] >= -N / 2) & (k[:, 0] < 3 * N / 2) & (k[:, 1] >= -N / 2) & (k[:, 1] < 3 * N / 2)
    m, k = m[inbox], k[inbox]
    x1, x2 = k[:, 0].astype(float), k[:, 1].astype(float)
    phi = np.minimum.reduce([1 + x1 / W, 1 + x2 / W, 1 + (N - 1 - x1) / W, 1 + (N - 1 - x2) / W])
    vt = np.clip(phi, 0, 1)
    a1, a2 = float(alpha[0]), float(alpha[1])
    ph = np.mod(x1 * a1 + x2 * a2, 1.0)
    # exact phase via the affine formula on the coset
    eps = [u[0] * alpha[0] + u[1] * alpha[1] - u[2], up[0] * alpha[0] + up[1] * alpha[1] - up[2]]
    base = frac(a[0] * alpha[0] + a[1] * alpha[1])
    ell = float(base) + m[:, 0] * float(eps[0]) + m[:, 1] * float(eps[1])
    print(f"N={N}: u={u[:2]}, u'={up[:2]}, D={D}, a'={a}, {{a'.alpha}}={float(base):.4f}, coset points in box: {len(m)}")
    print(f"  ell range on coset: [{ell.min():.6f}, {ell.max():.6f}] (no wrap iff inside [0,1)); "
          f"max |{{k.alpha}} - ell| (double) = {np.max(np.abs(ph - ell)):.2e}")
    member = ell < vt
    close = np.abs(ell - vt) < 1e-9
    print(f"  |R'| = {member.sum()}, points within 1e-9 of threshold: {close.sum()}")
    Rm = m[member]
    # (ii) columns are intervals
    bad = 0
    for c1 in np.unique(Rm[:, 0]):
        col = np.sort(Rm[Rm[:, 0] == c1, 1])
        if col[-1] - col[0] + 1 != len(col):
            bad += 1
    print(f"  columns of R' that are not intervals: {bad} (of {len(np.unique(Rm[:, 0]))})")
    # (iii) lattice convexity: every lattice point of the hull of R' (within the coset box) is in R'
    hull = Delaunay(Rm.astype(float))
    inside = hull.find_simplex(m.astype(float), tol=1e-9) >= 0
    extra = inside & ~member
    print(f"  lattice points of conv(R') not in R': {extra.sum()}")
    # inradius / span in m-space
    H = ConvexHull(Rm.astype(float))
    print(f"  conv(R') area {H.volume:.0f}, guaranteed P-inradius rho = {(N-1)/(2*np.sqrt(2)*Lam*float(T)):.1f}")


if __name__ == "__main__":
    main()
