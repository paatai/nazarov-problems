"""Evidence only (constructor_B.md, section 11).  Periodic Bargmann-Fock samples; single-box statistics relevant to the missing lemma.

Field: F = q*W on the torus of side T = NG*H (q = sqrt(2/pi) e^{-|x|^2}, white noise W of cell mass N(0,H^2), FFT convolution);
covariance e^{-|x-y|^2/2} up to O(e^{-T^2/8}) and the Riemann-sum error.  Derivatives up to order 2 are convolutions with derivatives of q.

Measured (all per sample, aggregated over samples; nothing large is saved):
  (1) N(F;Q) for boxes Q of side s in {2,4,8}: sign clusters (4-connectivity for F>0, 8-connectivity for F<0) whose pixels all lie
      strictly inside the block of grid points of Q  (= components of Z(F) contained in Q, NS outer-boundary bijection);
  (2) density of components of diameter < delta (cluster bounding-box diagonal + one pixel as diameter proxy), for delta in {0.25,0.5,1,2};
  (3) critical points: grid cells where the winding number of grad F around the cell is nonzero (+1 extremum, -1 saddle);
      critical value by one Newton step from the cell corner, v = F - grad F^T H^{-1} grad F / 2;
      C(F;U) for unit boxes U, and E_eta(F;Q) (extrema with |value| <= eta) for boxes of side 2;
  (4) zeros of F on unit edges of Z^2 (sign changes along grid lines; pairs closer than H are missed).
"""
import sys
import time
import numpy as np
from scipy import ndimage
from multiprocessing import Pool

H = 0.05
NG = 2000  # divisible by 1/H = 20 so that unit edges and unit boxes tile the torus
T = NG * H
BOX_SIDES = (4, 8, 16)
DELTAS = (0.25, 0.5, 1.0, 2.0)
ETAS = (0.002, 0.005, 0.01, 0.02, 0.05, 0.1, 0.2)


def kernel_ffts():
    k = (np.arange(NG) + NG // 2) % NG - NG // 2
    X, Y = np.meshgrid(k * H, k * H, indexing="ij")
    q = np.sqrt(2 / np.pi) * np.exp(-(X**2 + Y**2))
    ks = {"F": q, "Fx": -2 * X * q, "Fy": -2 * Y * q, "Fxx": (4 * X**2 - 2) * q, "Fxy": 4 * X * Y * q, "Fyy": (4 * Y**2 - 2) * q}
    return {name: np.fft.rfft2(v).astype(np.complex64) for name, v in ks.items()}


KF = None


def init():
    global KF
    KF = kernel_ffts()


def wrap(d):
    return (d + np.pi) % (2 * np.pi) - np.pi


def one_sample(seed):
    rng = np.random.default_rng(seed)
    W = (rng.standard_normal((NG, NG)) * H).astype(np.float32)
    Wf = np.fft.rfft2(W)
    f = {name: np.fft.irfft2(Wf * kf, s=(NG, NG)) for name, kf in KF.items()}
    F = f["F"]
    out = {"varF": float(F.var())}

    # ---- (1),(2): sign clusters, global labelling; clusters touching the array edge are discarded
    pos = F > 0
    clusters = []  # (i0, i1, j0, j1) inclusive pixel bounding boxes of clusters not touching the array edge
    for mask, st in ((pos, ndimage.generate_binary_structure(2, 1)), (~pos, ndimage.generate_binary_structure(2, 2))):
        lab, n = ndimage.label(mask, structure=st)
        for sl in ndimage.find_objects(lab):
            i0, i1, j0, j1 = sl[0].start, sl[0].stop - 1, sl[1].start, sl[1].stop - 1
            if i0 > 0 and j0 > 0 and i1 < NG - 1 and j1 < NG - 1:
                clusters.append((i0, i1, j0, j1))
    cl = np.array(clusters, dtype=np.int64)
    ext_i = cl[:, 1] - cl[:, 0] + 1
    ext_j = cl[:, 3] - cl[:, 2] + 1
    diam = H * np.hypot(ext_i, ext_j)
    # Horvitz-Thompson weight: a cluster with pixel extents (a,b) avoids the array edge for a fraction ~ (NG-a-1)(NG-b-1)/NG^2 of translates
    wgt = NG**2 / np.maximum((NG - ext_i - 1) * (NG - ext_j - 1), 1)
    out["nu_ht"] = float(wgt.sum())
    out["n_small"] = {d: float(wgt[diam < d].sum()) for d in DELTAS}
    out["area"] = T * T
    out["boxN"] = {}
    for s in BOX_SIDES:
        n = int(round(s / H))
        nb = (NG - 1) // n
        a0 = cl[:, 0] // n
        inside = (cl[:, 0] > a0 * n) & (cl[:, 1] < a0 * n + n) & (a0 < nb)
        b0 = cl[:, 2] // n
        inside &= (cl[:, 2] > b0 * n) & (cl[:, 3] < b0 * n + n) & (b0 < nb)
        counts = np.bincount((a0 * nb + b0)[inside], minlength=nb * nb)
        out["boxN"][s] = np.bincount(counts)

    # ---- (3): critical points via winding numbers of grad F on cells (periodic)
    ang = np.arctan2(f["Fy"], f["Fx"])
    a00 = ang
    a10 = np.roll(ang, -1, axis=0)
    a11 = np.roll(a10, -1, axis=1)
    a01 = np.roll(ang, -1, axis=1)
    wind = wrap(a10 - a00) + wrap(a11 - a10) + wrap(a01 - a11) + wrap(a00 - a01)
    idx = np.rint(wind / (2 * np.pi)).astype(np.int8)
    ci, cj = np.nonzero(idx)
    gx, gy = f["Fx"][ci, cj], f["Fy"][ci, cj]
    hxx, hxy, hyy = f["Fxx"][ci, cj], f["Fxy"][ci, cj], f["Fyy"][ci, cj]
    det = hxx * hyy - hxy**2
    dx = -(hyy * gx - hxy * gy) / det
    dy = -(-hxy * gx + hxx * gy) / det
    val = F[ci, cj] + 0.5 * (gx * dx + gy * dy)
    out["n_crit"] = len(ci)
    out["n_extrema"] = int(np.sum(idx[ci, cj] > 0))
    out["index_mismatch"] = int(np.sum(np.sign(det) != idx[ci, cj]))
    out["newton_far"] = int(np.sum(np.hypot(dx, dy) > 2 * H))
    nu = int(round(1 / H))
    nbu = NG // nu
    cu = np.bincount((ci // nu) * nbu + (cj // nu), minlength=nbu * nbu)
    out["crit_unit"] = np.bincount(cu)
    ext = idx[ci, cj] > 0
    n2 = int(round(2 / H))
    nb2 = NG // n2
    box2 = (ci // n2) * nb2 + (cj // n2)
    out["crit_box2"] = np.bincount(np.bincount(box2, minlength=nb2 * nb2))
    out["E_eta_box2"] = {}
    out["X_eta_box2"] = {}
    out["mixed"] = {}
    for eta in ETAS:
        short = np.abs(val) <= eta
        ce = np.bincount(box2[short & ext], minlength=nb2 * nb2)
        cs = np.bincount(box2[short & ~ext], minlength=nb2 * nb2)
        out["E_eta_box2"][eta] = np.bincount(ce)
        out["X_eta_box2"][eta] = np.bincount(ce + cs)
        multi = (ce + cs) >= 2
        out["mixed"][eta] = (int(multi.sum()), int((multi & (ce >= 1) & (cs >= 1)).sum()))

    # ---- (4): zeros on unit edges (horizontal edges along grid rows j = multiple of nu, and vertical ones)
    zc = []
    for arr in (F[:, ::nu], F[::nu, :].T):  # arr[:, m] is a line x -> F(x, m) (resp. y -> F(m, y))
        sgn = np.signbit(arr)
        ch = sgn != np.roll(sgn, -1, axis=0)  # sign change between consecutive grid points along the line
        per_edge = ch.reshape(NG // nu, nu, -1).sum(axis=1)
        zc.append(per_edge.ravel())
    zc = np.concatenate(zc)
    out["edge_zeros"] = np.bincount(zc)
    return out


def merge_hist(a, b):
    m = max(len(a), len(b))
    return np.pad(a, (0, m - len(a))) + np.pad(b, (0, m - len(b)))


def tail_table(hist):
    """Returns mean, variance, survival function P(X>=k) (padded with zeros), number of observations, observed maximum."""
    hist = np.trim_zeros(np.asarray(hist, dtype=float), "b")
    kmax = len(hist) - 1
    hist = np.pad(hist, (0, 4))
    tot = hist.sum()
    ks = np.arange(len(hist))
    mean = float((ks * hist).sum() / tot)
    var = float(((ks - mean) ** 2 * hist).sum() / tot)
    surv = hist[::-1].cumsum()[::-1] / tot  # P(X >= k)
    return mean, var, surv, int(tot), kmax


def poisson_surv(mean, kmax):
    from math import exp, lgamma, log
    p = [exp(-mean + k * log(mean) - lgamma(k + 1)) if mean > 0 else float(k == 0) for k in range(kmax + 60)]
    return [sum(p[k:]) for k in range(kmax + 1)]


def extrema_density_near_zero(nmc=2_000_000, seed=1):
    """Kac-Rice: density of extrema with |F| <= eta is ~ (2 eta/sqrt(2 pi)) * E[(ac-b^2)_+]/(2 pi), (a,c,b) ~ N(0,2),N(0,2),N(0,1)."""
    r = np.random.default_rng(seed)
    a = r.standard_normal(nmc) * np.sqrt(2)
    c = r.standard_normal(nmc) * np.sqrt(2)
    b = r.standard_normal(nmc)
    return np.mean(np.maximum(a * c - b * b, 0.0)) / (2 * np.pi) * 2 / np.sqrt(2 * np.pi)


if __name__ == "__main__":
    nsamp = int(sys.argv[1]) if len(sys.argv) > 1 else 8
    nproc = int(sys.argv[2]) if len(sys.argv) > 2 else 6
    t0 = time.time()
    with Pool(nproc, initializer=init) as pool:
        res = pool.map(one_sample, [20261220 + 7919 * i for i in range(nsamp)])
    el = time.time() - t0
    A = nsamp * T * T
    print(f"samples={nsamp}, torus side T={T}, grid H={H}, total area={A:.0f}, time={el:.0f}s")
    print(f"mean Var F = {np.mean([r['varF'] for r in res]):.4f} (should be ~1)")

    def collect(key, sub=None):
        h = np.zeros(1)
        for r in res:
            h = merge_hist(h, r[key] if sub is None else r[key][sub])
        return h

    def tail_line(name, h, kmin=0):
        mean, var, surv, tot, kmax = tail_table(h)
        ps = poisson_surv(mean, len(surv) - 1)
        print(f"  {name}: n={tot}, mean={mean:.4f}, var/mean={var / mean:.3f}, observed max={kmax}")
        print("    k: P(>=k) [Poisson(mean)]  " + "  ".join(f"{k}:{surv[k]:.2e}[{ps[k]:.1e}]" for k in range(kmin, kmax + 1)))
        return mean

    print("\n(1) N(F;Q) = components of Z(F) contained in a box Q of side s")
    for s in BOX_SIDES:
        m = tail_line(f"s={s}", collect("boxN", s))
        print(f"    E N/s^2 = {m / s**2:.4f}")

    print("\n(2) density of components (edge-corrected), and of components of diameter < delta (proxy diam = H*sqrt(ext_i^2+ext_j^2))")
    area = sum(r["area"] for r in res)
    nu_hat = sum(r["nu_ht"] for r in res) / area
    print(f"  nu-hat = {nu_hat:.5f} per unit area")
    for d in DELTAS:
        ns = sum(r["n_small"][d] for r in res)
        print(f"  delta={d}: density={ns / area:.5f}, fraction of nu-hat: {ns / area / nu_hat:.3f}")

    print("\n(3) critical points")
    ncrit = sum(r["n_crit"] for r in res)
    next_ = sum(r["n_extrema"] for r in res)
    print(f"  density crit={ncrit / A:.4f} (BF theory 2/(sqrt3 pi)={2 / (np.sqrt(3) * np.pi):.4f}), extrema={next_ / A:.4f} "
          f"(theory 1/(sqrt3 pi)={1 / (np.sqrt(3) * np.pi):.4f}); index/det-sign mismatches={sum(r['index_mismatch'] for r in res)}, "
          f"Newton steps > 2H: {sum(r['newton_far'] for r in res)}")
    tail_line("C(F;U), unit boxes", collect("crit_unit"))
    tail_line("C(F;Q), boxes of side 2", collect("crit_box2"))
    dens0 = extrema_density_near_zero()
    for key, name in (("E_eta_box2", "E_eta (extrema)"), ("X_eta_box2", "X_eta (all critical points)")):
        extra = f"; Kac-Rice prediction for the mean = 4*eta*{dens0:.4f}" if key == "E_eta_box2" else ""
        print(f"  {name} with |value|<=eta, boxes of side 2{extra}")
        for eta in ETAS:
            mean, var, surv, tot, kmax = tail_table(collect(key, eta))
            ps = poisson_surv(mean, len(surv) - 1)
            kr = f" (KR {4 * eta * dens0:.5f})" if key == "E_eta_box2" else ""
            mixed = ""
            if key == "X_eta_box2":
                nm = sum(r["mixed"][eta][0] for r in res)
                nx = sum(r["mixed"][eta][1] for r in res)
                mixed = f"; boxes with >=2 containing both an extremum and a saddle: {nx}/{nm}"
            print(f"    eta={eta}: mean={mean:.5f}{kr}, #boxes>=1: {int(round(surv[1] * tot))}, >=2: {int(round(surv[2] * tot))} "
                  f"[Poisson {ps[2] * tot:.2f}], >=3: {int(round(surv[3] * tot))} [Poisson {ps[3] * tot:.3f}]; "
                  f"P(>=2|>=1)={surv[2] / max(surv[1], 1e-300):.4f} [Poisson {ps[2] / max(ps[1], 1e-300):.4f}]{mixed}")

    print("\n(4) zeros on unit edges of Z^2")
    m = tail_line("#(Z(F) cap e)", collect("edge_zeros"))
    print(f"    theory for the mean (Rice, unit segment): 1/pi={1 / np.pi:.4f}")
