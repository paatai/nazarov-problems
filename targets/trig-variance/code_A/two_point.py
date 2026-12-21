"""Two-point non-degeneracy on the rescaled torus M = R^2/(2 pi L Z)^2, m = 2.

k_L(w) = D^{-1} sum_{k in Lambda_L} e^{i k.w/L}; U = (F, grad F); A = Cov U(p) = diag(1, kappa, kappa);
B(w) = Cov(U(p), U(p+w)) = [[k, grad k^T], [-grad k, -Hess k]]; Bt = A^{-1/2} B A^{-1/2};
St = I - Bt^T Bt (normalized conditional covariance), eigenvalues s1 <= s2 <= s3.
Checks (section 8 of constructor_A.md):
  near   : min_{0<|w|<=1} s2(w)/|w|^2 (polar sampling, direct sums)
  middle/far : min_{|w|>=1} s1(w) over the FFT grid of Q_L = [-pi L, pi L]^2
  decay  : max_w |w|_inf * max_{|alpha|<=2} |d^alpha k_L(w)|   (Lemma 8.4 constant)
  far    : max_{|w|>=R} ||Bt(w)||
  small-K: at grid points with |w|>=1 and |k_L(w)| < 0.02: max |grad k|/sqrt(kappa), max ||Hess k||/kappa, min s1
  time integral: max_w J(w) min(|w|,1), J(w) = int_0^1 prod_i (1-t^2+t^2 s_i)^{-1/2} dt
  final integrand: int_{Q_L} |k_L| J dw  versus  L^2 ||K_L||_{L^1([-pi,pi]^2)} = int_{Q_L} |k_L| dw.
"""

import sys

import numpy as np

ALPHAS = [(0, 0), (1, 0), (0, 1), (2, 0), (1, 1), (0, 2)]


def freqs(L, cutoff):
    r = np.arange(-L, L + 1)
    K1, K2 = np.meshgrid(r, r, indexing="ij")
    mask = np.ones_like(K1, bool) if cutoff == "cube" else (K1 ** 2 + K2 ** 2 <= L * L)
    return K1[mask].astype(float), K2[mask].astype(float)


def derivs_direct(L, cutoff, W):
    """W: (N, 2) points; returns dict alpha -> (N,) real values of d^alpha k_L."""
    k1, k2 = freqs(L, cutoff)
    D = k1.size
    ph = np.exp(1j * (np.outer(W[:, 0], k1) + np.outer(W[:, 1], k2)) / L)
    out = {}
    for a in ALPHAS:
        wgt = (1j * k1 / L) ** a[0] * (1j * k2 / L) ** a[1] / D
        out[a] = (ph @ wgt).real
    return out


def derivs_fft(L, cutoff, ng):
    k1, k2 = freqs(L, cutoff)
    D = k1.size
    out = {}
    for a in ALPHAS:
        G = np.zeros((ng, ng), dtype=np.complex128)
        G[k1.astype(int) % ng, k2.astype(int) % ng] = (1j * k1 / L) ** a[0] * (1j * k2 / L) ** a[1] / D
        out[a] = (np.fft.ifft2(G) * ng * ng).real
    x = 2 * np.pi * L * (np.arange(ng) / ng)
    x = np.where(x > np.pi * L, x - 2 * np.pi * L, x)          # representatives in [-pi L, pi L)
    W1, W2 = np.meshgrid(x, x, indexing="ij")
    return out, W1, W2


def kappa(L, cutoff):
    k1, _ = freqs(L, cutoff)
    return float(np.mean((k1 / L) ** 2))


def St_eigs(d, kap):
    k, k1, k2, k11, k12, k22 = (np.ravel(d[a]) for a in ALPHAS)
    n = k.size
    B = np.empty((n, 3, 3))
    B[:, 0, 0] = k
    B[:, 0, 1], B[:, 0, 2] = k1, k2
    B[:, 1, 0], B[:, 2, 0] = -k1, -k2
    B[:, 1, 1], B[:, 1, 2], B[:, 2, 1], B[:, 2, 2] = -k11, -k12, -k12, -k22
    s = np.array([1.0, kap ** -0.5, kap ** -0.5])
    Bt = B * s[None, :, None] * s[None, None, :]
    St = np.eye(3)[None] - np.einsum("nji,njk->nik", Bt, Bt)
    ev = np.linalg.eigvalsh(St)
    nrm = np.linalg.norm(Bt, ord=2, axis=(1, 2))
    return ev, nrm


def time_integral(ev, nodes=400):
    # t = sin(theta): J = int_0^{pi/2} cos(theta) prod_i (cos^2 + s_i sin^2)^{-1/2} d theta
    x, wq = np.polynomial.legendre.leggauss(nodes)
    th = (x + 1) * np.pi / 4
    wq = wq * np.pi / 4
    c2, s2 = np.cos(th) ** 2, np.sin(th) ** 2
    ev = np.clip(ev, 0.0, None)
    f = np.cos(th)[None, :] * np.prod((c2[None, None, :] + ev[:, :, None] * s2[None, None, :]) ** -0.5, axis=1)
    return f @ wq


def run(L, cutoff, ngfac=8):
    kap = kappa(L, cutoff)
    r = np.geomspace(1e-3, 1.0, 40)
    ph = np.linspace(0, np.pi / 2, 13)
    R, P = np.meshgrid(r, ph, indexing="ij")
    W = np.stack([(R * np.cos(P)).ravel(), (R * np.sin(P)).ravel()], axis=1)
    ev_n, _ = St_eigs(derivs_direct(L, cutoff, W), kap)
    near = np.min(ev_n[:, 1] / (W ** 2).sum(1))
    ng = ngfac * L
    d, W1, W2 = derivs_fft(L, cutoff, ng)
    rad = np.hypot(W1, W2).ravel()
    sup = np.maximum(np.abs(W1), np.abs(W2)).ravel()
    ev, nrm = St_eigs(d, kap)
    far = rad >= 1.0
    mid_far_min_s1 = ev[far, 0].min()
    dec = max(np.max(sup[rad > 0] * np.abs(np.ravel(d[a]))[rad > 0]) for a in ALPHAS)
    Bfar = {R0: (nrm[rad >= R0].max() if np.any(rad >= R0) else float("nan")) for R0 in (5, 10, 20, 40)}
    small = far & (np.abs(np.ravel(d[(0, 0)])) < 0.02)
    grad = np.hypot(np.ravel(d[(1, 0)]), np.ravel(d[(0, 1)]))[small] / np.sqrt(kap)
    hess = np.sqrt(np.ravel(d[(2, 0)]) ** 2 + 2 * np.ravel(d[(1, 1)]) ** 2 + np.ravel(d[(0, 2)]) ** 2)[small] / kap
    Jg = time_integral(ev)
    Jn = time_integral(ev_n)
    J_scaled = max(np.max(Jn * np.sqrt((W ** 2).sum(1))), np.max(Jg[rad > 0] * np.minimum(rad[rad > 0], 1)))
    cell = (2 * np.pi * L / ng) ** 2
    kabs = np.abs(np.ravel(d[(0, 0)]))
    int_kJ = np.sum((kabs * Jg)[rad > 0]) * cell
    int_k = np.sum(kabs) * cell
    s1_ranges = {R0: (ev[rad >= R0, 0].min() if np.any(rad >= R0) else float("nan")) for R0 in (2, 5)}
    min_s2_far = ev[far, 1].min()
    sel = (r >= 0.03) & (r <= 0.3)
    s1_exp = np.polyfit(np.log(r[sel]), np.log(ev_n[:, 0].reshape(R.shape)[sel].min(1)), 1)[0]
    return dict(L=L, cutoff=cutoff, kappa=kap, near_min_s2_over_w2=near, near_s1_exponent=s1_exp,
                min_s1_far=mid_far_min_s1, min_s2_far=min_s2_far, min_s1_beyond=s1_ranges,
                decay_const=dec, Bt_norm_far=Bfar, smallK_points=int(small.sum()),
                smallK_max_grad=float(grad.max()) if grad.size else None,
                smallK_max_hess=float(hess.max()) if hess.size else None,
                smallK_min_s1=float(ev[small, 0].min()) if small.any() else None,
                max_J_times_min_w_1=J_scaled, int_absk_J=int_kJ, int_absk=int_k)


if __name__ == "__main__":
    cut = sys.argv[1] if len(sys.argv) > 1 else "cube"
    Ls = [int(a) for a in sys.argv[2:]] or [2, 3, 4, 8, 16, 32, 64]
    for L in Ls:
        res = run(L, cut)
        print({k: (round(v, 5) if isinstance(v, float) else ({kk: round(vv, 4) for kk, vv in v.items()} if isinstance(v, dict) else v)) for k, v in res.items()}, flush=True)
