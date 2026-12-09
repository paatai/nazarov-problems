"""Numerical checks of the bilinear form B on odd spherical polynomials (constructor_A.md, sections 2-4 and 7).

B(a,b)(u) = int_{C_u} d_u a d_u b - (1/2pi) int_{C_u} d_u a int_{C_u} d_u b,   V_a = B(a,a).

Modes:
  top    : for random odd a (top degree k) and b (top degree l), k != l allowed:
           proj_n B(a,b) = 0 for n > k+l, and proj_{k+l} B(a,b) = beta_{k,l} proj_{k+l}(a_k b_l).
  kappa L: kappa_L = min { ||B(a,b)||_{L2(S^2)} : a, b in O_L = sum_{k=3,5,..,L} H_k, ||a|| = ||b|| = 1 }
           (L2-normalized), and the same with ||grad a|| = ||grad b|| = 1 (gradient-normalized),
           by alternating minimization (for fixed a, min over b is the smallest singular value of b -> B(a,b)).
  fixed L: a = a_3 in H_3 fixed (21 samples incl. a zonal one); smallest singular value of b -> B(a_3, b) on
           O_L with b normalized in L2, H^{1/2}, H^1: quantitative injectivity of the linear map B(a_3, .).
Basis: real orthonormal spherical harmonics (scipy), exact derivative formula (checked by finite differences).
Quadratures are exact for the polynomial degrees involved (Gauss-Legendre x uniform azimuth; n_th points on C_u).
All runs single-threaded (OMP/MKL threads = 1), nice 10.
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1"); os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1")
import sys, time
import numpy as np
from scipy.special import sph_harm_y, eval_legendre


def quad(N, half=False):
    """Product rule on S^2 exact for polynomials of degree <= N."""
    n_gl = N // 2 + 1
    if half and n_gl % 2:
        n_gl += 1
    n_az = N + 1
    ct, wt = np.polynomial.legendre.leggauss(n_gl)
    if half:
        keep = ct > 0
        ct, wt = ct[keep], 2 * wt[keep]
    az = np.arange(n_az) * 2 * np.pi / n_az
    st = np.sqrt(1 - ct**2)
    U = np.stack([np.outer(st, np.cos(az)), np.outer(st, np.sin(az)), np.outer(ct, np.ones(n_az))], -1).reshape(-1, 3)
    W = np.outer(wt, np.full(n_az, 2 * np.pi / n_az)).reshape(-1)
    return U, W


def circle_points(U, n_th):
    a = np.where(np.abs(U[:, 0:1]) < 0.9, np.array([[1.0, 0, 0]]), np.array([[0, 1.0, 0]]))
    e1 = a - U * np.sum(a * U, 1, keepdims=True); e1 /= np.linalg.norm(e1, axis=1, keepdims=True)
    e2 = np.cross(U, e1)
    al = np.arange(n_th) * 2 * np.pi / n_th
    return np.cos(al)[None, :, None] * e1[:, None, :] + np.sin(al)[None, :, None] * e2[:, None, :]


_ROT = np.linalg.qr(np.random.default_rng(12345).normal(size=(3, 3)))[0]   # generic frame: no point on a pole


def real_sh(k, P, T=None):
    """L2-orthonormal real spherical harmonics of degree k at unit points P (..., 3): Y_k^0, sqrt2 Re Y_k^m,
    sqrt2 Im Y_k^m (m = 1..k), in the rotated frame _ROT.  If T (tangent vectors at P) is given, also returns
    the directional derivatives d_T Y, from
      d_theta Y_k^m = m cot(theta) Y_k^m + sqrt((k-m)(k+m+1)) e^{-i phi} Y_k^{m+1},  d_phi Y_k^m = i m Y_k^m."""
    P = P @ _ROT.T
    th = np.arccos(np.clip(P[..., 2], -1, 1)); ph = np.arctan2(P[..., 1], P[..., 0])
    st, ct = np.sin(th), np.cos(th)
    if T is not None:
        T = T @ _ROT.T
        Tth = T[..., 0] * ct * np.cos(ph) + T[..., 1] * ct * np.sin(ph) - T[..., 2] * st
        Tph = -T[..., 0] * np.sin(ph) + T[..., 1] * np.cos(ph)
    Ys = [sph_harm_y(k, m, th, ph) for m in range(k + 1)]
    vals, ders = [], []
    for m in range(k + 1):
        Y = Ys[m]
        c = 1.0 if m == 0 else np.sqrt(2.0)
        parts = [Y.real] if m == 0 else [Y.real, Y.imag]
        vals += [c * p for p in parts]
        if T is not None:
            dth = m * ct / st * Y + (np.sqrt((k - m) * (k + m + 1.0)) * np.exp(-1j * ph) * Ys[m + 1] if m < k else 0)
            d = dth * Tth + 1j * m * Y / st * Tph
            ders += [c * d.real] if m == 0 else [c * d.real, c * d.imag]
    return (np.array(vals), np.array(ders)) if T is not None else np.array(vals)


def check_derivative_formula(kmax=25, seed=7):
    """finite-difference check of real_sh derivatives (central differences along great circles)."""
    rng = np.random.default_rng(seed)
    P = rng.normal(size=(50, 3)); P /= np.linalg.norm(P, axis=1, keepdims=True)
    T = rng.normal(size=(50, 3)); T -= P * np.sum(P * T, 1, keepdims=True); T /= np.linalg.norm(T, axis=1, keepdims=True)
    h = 1e-5
    worst = 0.0
    for k in (1, 2, 3, 8, 15, kmax):
        v, d = real_sh(k, P, T)
        fd = (real_sh(k, np.cos(h) * P + np.sin(h) * T) - real_sh(k, np.cos(h) * P - np.sin(h) * T)) / (2 * h)
        worst = max(worst, np.max(np.abs(fd - d)) / max(1.0, np.max(np.abs(d))))
    return worst


class Basis:
    """L2-orthonormal real basis of sum_{k in degs} H_k, with d_u-derivatives on the great circles C_u."""

    def __init__(self, degs, U, n_th):
        self.degs = list(degs)
        TH = circle_points(U, n_th)
        Ub = np.broadcast_to(U[:, None, :], TH.shape)
        G, deg_of = [], []
        for k in self.degs:
            _, d = real_sh(k, TH, Ub)
            G.append(d); deg_of += [k] * (2 * k + 1)
        G = np.concatenate(G, 0)
        self.deg = np.array(deg_of)
        self.Gc = G - G.mean(2, keepdims=True)
        self.n_th = n_th
        self.U = U

    def values(self, Upts):
        return np.concatenate([real_sh(k, Upts) for k in self.degs], 0)


def Bmat(Gc, a, n_th):
    """Matrix of b -> B(a,b)(u_q): shape (Nu, D)."""
    A = np.tensordot(a, Gc, axes=(0, 0))                      # (Nu, n_th), already mean-free
    return (2 * np.pi / n_th) * np.einsum('qa,jqa->qj', A, Gc)


def proj_coefs(F, U, W, n):
    th = np.arccos(np.clip(U[:, 2], -1, 1)); ph = np.arctan2(U[:, 1], U[:, 0])
    return np.array([np.sum(W * F * np.conj(sph_harm_y(n, m, th, ph))) for m in range(-n, n + 1)])


def beta(k, l):
    return 2 * np.pi * k * l * (eval_legendre(k + l - 2, 0) - eval_legendre(k - 1, 0) * eval_legendre(l - 1, 0))


def mode_top(seed=0):
    rng = np.random.default_rng(seed)
    for (da, db) in [((3, 5, 7), (3, 5)), ((5, 9), (3, 7)), ((3,), (3, 5, 7, 9)), ((3, 5, 7), (3, 5, 7))]:
        k, l = max(da), max(db)
        degs = sorted(set(da) | set(db))
        nmax = k + l + 4
        U, W = quad(2 * nmax + 2)
        n_th = 2 * max(degs) + 2
        Bs = Basis(degs, U, n_th)
        a = np.where(np.isin(Bs.deg, da), rng.normal(size=len(Bs.deg)), 0.0)
        b = np.where(np.isin(Bs.deg, db), rng.normal(size=len(Bs.deg)), 0.0)
        Bab = Bmat(Bs.Gc, a, n_th) @ b
        vals = Bs.values(U)
        ak = (a * (Bs.deg == k)) @ vals; bl = (b * (Bs.deg == l)) @ vals
        prod = ak * bl
        above = max(np.max(np.abs(proj_coefs(Bab, U, W, n))) for n in range(k + l + 1, nmax + 1))
        top = proj_coefs(Bab, U, W, k + l); ptop = proj_coefs(prod, U, W, k + l)
        rel = np.linalg.norm(top - beta(k, l) * ptop) / np.linalg.norm(top)
        print(f"top: a in {da}, b in {db}: |proj_n B| for n>k+l: {above:.1e}; |proj_(k+l) B| = {np.linalg.norm(top):.4f}; "
              f"beta_({k},{l}) = {beta(k,l):+.5f}; rel. err. vs beta proj(a_k b_l): {rel:.1e}")
    # polarization identity V_phi - V_psi = B(phi - psi, phi + psi)
    U, W = quad(16); n_th = 12
    Bs = Basis((3, 5), U, n_th)
    p, q = rng.normal(size=len(Bs.deg)), rng.normal(size=len(Bs.deg))
    Vp = Bmat(Bs.Gc, p, n_th) @ p; Vq = Bmat(Bs.Gc, q, n_th) @ q
    pol = Bmat(Bs.Gc, p - q, n_th) @ (p + q)
    print(f"polarization: max |V_p - V_q - B(p-q,p+q)| = {np.max(np.abs(Vp - Vq - pol)):.1e} (scale {np.max(np.abs(Vp)):.2f})")
    # integrated identity  int_{S^2} V_p = sum_k lambda_k ||p_k||^2,  lambda_k = pi k(k+1) - 2 pi k^2 P_{k-1}(0)^2
    U, W = quad(30); n_th = 18
    degs = (1, 2, 3, 4, 5, 7)
    Bs = Basis(degs, U, n_th)
    p = rng.normal(size=len(Bs.deg))
    Vp = Bmat(Bs.Gc, p, n_th) @ p
    lam = {k: np.pi * k * (k + 1) - 2 * np.pi * k**2 * eval_legendre(k - 1, 0)**2 for k in degs}
    pred = sum(lam[k] * np.sum(p[Bs.deg == k]**2) for k in degs)
    print(f"integrated identity: int V_p = {np.sum(W * Vp):.10f}, sum_k lambda_k |p_k|^2 = {pred:.10f}; lambda_k = "
          + ", ".join(f"{k}: {lam[k]/np.pi:.4f} pi" for k in degs))


def alt_min(Gc, sw, n_th, D, scale, rng, iters=200, a0=None):
    a = rng.normal(size=D) if a0 is None else a0.copy()
    a /= np.linalg.norm(a)
    hist = []
    for it in range(iters):
        M = sw[:, None] * Bmat(Gc, a * scale, n_th) * scale[None, :]
        _, S, Vt = np.linalg.svd(M, full_matrices=False)
        b = Vt[-1]; val_b = S[-1]
        M = sw[:, None] * Bmat(Gc, b * scale, n_th) * scale[None, :]
        _, S, Vt = np.linalg.svd(M, full_matrices=False)
        a_new = Vt[-1]; val = S[-1]
        hist.append(val)
        if np.linalg.norm(np.abs(a_new) - np.abs(a)) < 1e-10 or (it > 5 and hist[-6] - val < 1e-12 * max(val, 1e-300)):
            a = a_new
            break
        a = a_new
    return val, a, b


def degree_share(c, deg):
    tot = np.sum(c**2)
    return {int(k): round(float(np.sum(c[deg == k]**2) / tot), 3) for k in np.unique(deg)}


def mode_kappa(L, starts=6, seed=0):
    t0 = time.time()
    degs = list(range(3, L + 1, 2))
    U, W = quad(4 * L + 2, half=True)
    n_th = 2 * L + 2
    Bs = Basis(degs, U, n_th)
    D = len(Bs.deg); sw = np.sqrt(W)
    rng = np.random.default_rng(seed)
    out = {}
    for name, scale in (("L2", np.ones(D)), ("grad", 1 / np.sqrt(Bs.deg * (Bs.deg + 1.0)))):
        best = (np.inf, None, None)
        for s_ in range(starts):
            val, a, b = alt_min(Bs.Gc, sw, n_th, D, scale, rng)
            if val < best[0]:
                best = (val, a, b)
        out[name] = best
        print(f"kappa L={L} ({name}-normalized): min ||B(a,b)||_L2 = {best[0]:.5f}; degree shares a: "
              f"{degree_share(best[1], Bs.deg)}, b: {degree_share(best[2], Bs.deg)}", flush=True)
    print(f"   [L={L}: D={D}, Nu={len(U)}, n_th={n_th}, {time.time()-t0:.0f}s]", flush=True)
    return out


def mode_fixed(L, samples=20, seed=1):
    """a_3 in H_3 (unit L2 norm) fixed; smallest singular value of b -> B(a_3, b) on O_L with b normalized in
    L2, H^{1/2} and H^1 (multipliers 1, (l(l+1))^{1/4}, (l(l+1))^{1/2}); min over `samples` random a_3 and the
    zonal a_3 = Y_3^0.  Also reports the degree profile of the worst b (H^{1/2} normalization)."""
    degs = list(range(3, L + 1, 2))
    U, W = quad(4 * L + 2, half=True)
    n_th = 2 * L + 2
    Bs = Basis(degs, U, n_th)
    D = len(Bs.deg); sw = np.sqrt(W)
    rng = np.random.default_rng(seed)
    idx3 = np.where(Bs.deg == 3)[0]
    lam = Bs.deg * (Bs.deg + 1.0)
    scales = {"L2": np.ones(D), "H1/2": lam**-0.25, "H1": lam**-0.5}
    cands = [rng.normal(size=len(idx3)) for _ in range(samples)]
    z = np.zeros(len(idx3)); z[0] = 1.0; cands.append(z)      # first H_3 basis function is the zonal one
    res = {k: (np.inf, None) for k in scales}
    for c in cands:
        a = np.zeros(D); a[idx3] = c / np.linalg.norm(c)
        M0 = sw[:, None] * Bmat(Bs.Gc, a, n_th)
        for k, sc in scales.items():
            _, S, Vt = np.linalg.svd(M0 * sc[None, :], full_matrices=False)
            if S[-1] < res[k][0]:
                res[k] = (S[-1], Vt[-1])
    msg = "; ".join(f"{k}: {v[0]:.5f}" for k, v in res.items())
    print(f"fixed a_3, b in O_{L}: min sigma_min over {len(cands)} a_3's -- {msg}; worst b (H1/2) degree shares "
          f"{degree_share(res['H1/2'][1], Bs.deg)}", flush=True)


def mode_pair(L, starts=12, seed=3):
    """gradient-normalized alternating minimization with more starts; saves the best pair (coefficients in the
    real_sh basis, frame _ROT) to pair_L{L}.txt and reports the split B = T1 - T2,
    T1(u) = int_{C_u} d_u a d_u b,  T2(u) = (1/2pi) Da(u) Db(u),  Da(u) = int_{C_u} d_u a."""
    t0 = time.time()
    degs = list(range(3, L + 1, 2))
    U, W = quad(4 * L + 2, half=True)
    n_th = 2 * L + 2
    Bs = Basis(degs, U, n_th)
    D = len(Bs.deg); sw = np.sqrt(W)
    scale = 1 / np.sqrt(Bs.deg * (Bs.deg + 1.0))
    rng = np.random.default_rng(seed)
    vals = []
    best = (np.inf, None, None)
    for s_ in range(starts):
        val, ca, cb = alt_min(Bs.Gc, sw, n_th, D, scale, rng, iters=400)
        vals.append(val)
        if val < best[0]:
            best = (val, ca, cb)
    val, ca, cb = best
    a, b = ca * scale, cb * scale
    TH = circle_points(U, n_th); Ub = np.broadcast_to(U[:, None, :], TH.shape)
    G = np.concatenate([real_sh(k, TH, Ub)[1] for k in degs], 0)
    Au, Bu = np.tensordot(a, G, axes=(0, 0)), np.tensordot(b, G, axes=(0, 0))
    T1 = (2 * np.pi / n_th) * np.sum(Au * Bu, 1)
    T2 = (2 * np.pi / n_th) ** 2 * np.sum(Au, 1) * np.sum(Bu, 1) / (2 * np.pi)
    nrm = lambda F: np.sqrt(np.sum(W * F**2))
    Va = Bmat(Bs.Gc, a, n_th) @ a; Vb = Bmat(Bs.Gc, b, n_th) @ b
    Ur = np.random.default_rng(5).normal(size=(300, 3)); Ur /= np.linalg.norm(Ur, axis=1, keepdims=True)
    Bs2 = Basis(degs, Ur, 4 * L + 8)
    chk = np.max(np.abs(Bmat(Bs2.Gc, a, 4 * L + 8) @ b))
    np.savetxt(f"pair_L{L}.txt", np.stack([Bs.deg, a, b], 1), fmt=["%d", "%.17e", "%.17e"],
               header=f"degree, coefficients of a and b in the real_sh basis (frame _ROT); ||grad a|| = ||grad b|| = 1; "
                      f"||B(a,b)||_L2 = {val:.3e}")
    print(f"pair L={L}: values over {starts} starts: {np.array2string(np.sort(np.array(vals)), precision=2)}", flush=True)
    print(f"   best ||B(a,b)|| = {val:.3e} (max over 300 random u, finer circle rule: {chk:.3e}); ||T1|| = {nrm(T1):.3e}, "
          f"||T2|| = {nrm(T2):.3e}; ||V_a|| = {nrm(Va):.3f}, ||V_b|| = {nrm(Vb):.3f}; ||a||_L2 = {np.linalg.norm(a):.3f}, "
          f"||b||_L2 = {np.linalg.norm(b):.3f}; shares a {degree_share(ca, Bs.deg)}, b {degree_share(cb, Bs.deg)} "
          f"[{time.time()-t0:.0f}s]", flush=True)


def sanity(L=25):
    U, W = quad(2 * L + 2)
    V = np.concatenate([real_sh(k, U) for k in range(L + 1)], 0)
    orth = np.max(np.abs((V * W) @ V.T - np.eye(len(V))))
    print(f"sanity: orthonormality of real_sh, degrees <= {L}: {orth:.1e}; derivative formula vs finite "
          f"differences (rel.): {check_derivative_formula():.1e}", flush=True)


if __name__ == "__main__":
    mode = sys.argv[1]
    sanity()
    if mode == "top":
        mode_top()
    elif mode == "kappa":
        for L in [int(v) for v in sys.argv[2:]]:
            mode_kappa(L)
    elif mode == "fixed":
        for L in [int(v) for v in sys.argv[2:]]:
            mode_fixed(L)
    elif mode == "pair":
        for L in [int(v) for v in sys.argv[2:]]:
            mode_pair(L)
