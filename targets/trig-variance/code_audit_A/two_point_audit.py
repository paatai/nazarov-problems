"""Independent checks of the two-point quantities of constructor_A §§5, 8 (m = 2; audit code, not derived from code_A).

Rescaled torus M = R^2 / (2 pi L Z)^2, w = q - p. Y(u) = D^{-1/2} (1, sqrt2 cos(k.u/L), sqrt2 sin(k.u/L))_{k in Lambda^+}.
U(p) = (f, grad f)(p) = M(p) xi. Sigma_1 = Gram matrix of the rows of [M(0); M(w)]; S = Cov(U(w) | U(0)) is computed from a QR
factorization of [M(0)^T, M(w)^T] (no subtraction of nearly equal matrices), and S~ = A^{-1/2} S A^{-1/2}.

Parts:
 A  basis Gram matrix versus the kernel formula (5.1) and F1 (kappa_L)
 B  sigma~_1 at special points (half periods, axes) for L = 1, 2, 3: Lemma 8.1 and its failure for the ball at L = 1
 C  near diagonal: min sigma~_2/|w|^2 over directions and 0.02 <= |w| <= 1; log-slope of sigma~_1 (Lemma 8.3, Remark)
 D  Lemma 8.4 constant  max |w|_inf |d^alpha k_L(w)| over |alpha| <= 2 (FFT grid on Q_L plus a fine grid near 0)
 E  far and middle range on an FFT grid of step pi/8: min sigma~_1 for |w| >= 2, >= 5; max ||B~|| for |w| >= 40;
    max of J0(w) min(|w|,1), J0(w) = int_0^1 prod_i (1 - t^2 + t^2 sigma~_i)^{-1/2} dt (Lemma 7.4, Cor. 8.7)
 F  off-grid minima of sigma~_1 on the annuli 2 <= |w| <= 3 and 5 <= |w| <= 6 (direct two-point routine)
 G  off-grid check of the [numerical] remark after Remark 8.8: min sigma~_1 on 1 <= |w| <= 2, min sigma~_2 on 1 <= |w| <= 5
"""
import sys
import numpy as np

np.set_printoptions(linewidth=160)


def lattice(L, cutoff):
    r = np.arange(-L, L + 1)
    K = np.array([(a, b) for a in r for b in r], dtype=float)
    if cutoff == "ball":
        K = K[(K ** 2).sum(1) <= L * L + 1e-9]
    return K


def half(K):
    keep = (K[:, 0] > 0) | ((K[:, 0] == 0) & (K[:, 1] > 0))
    return K[keep]


def Mmat(Kp, D, L, u):
    """(3 x D) matrix with rows Y(u), d1 Y(u), d2 Y(u)."""
    ph = Kp @ u / L
    c, s = np.cos(ph), np.sin(ph)
    sq = np.sqrt(2.0)
    Y = np.concatenate([[1.0], sq * c, sq * s])
    rows = [Y]
    for j in range(2):
        kj = Kp[:, j] / L
        rows.append(np.concatenate([[0.0], -sq * kj * s, sq * kj * c]))
    return np.array(rows) / np.sqrt(D)


def two_point(Kp, D, L, w, kappa):
    M0 = Mmat(Kp, D, L, np.zeros(2))
    Mw = Mmat(Kp, D, L, np.asarray(w, float))
    G = np.vstack([M0, Mw]).T                      # D x 6
    R = np.linalg.qr(G, mode="r")
    R22 = R[3:6, 3:6]
    S = R22.T @ R22                                # Cov(U(w) | U(0))
    a = np.array([1.0, kappa, kappa]) ** -0.5
    St = a[:, None] * S * a[None, :]
    return np.linalg.eigvalsh(St), M0, Mw


def kernel_derivs(K, L, w):
    """k_L, grad k_L, Hessian k_L at w from the spectral sum over the full set Lambda_L."""
    lam = K / L
    ph = lam @ w
    D = len(K)
    k = np.cos(ph).sum() / D
    g = -(lam * np.sin(ph)[:, None]).sum(0) / D
    H = -(lam[:, :, None] * lam[:, None, :] * np.cos(ph)[:, None, None]).sum(0) / D
    return k, g, H


def J0(sig, nodes=40):
    """int_0^1 prod (1-t^2+t^2 s_i)^{-1/2} dt, via t = 1-u^2 and composite Gauss-Legendre in u (vectorized over rows)."""
    sig = np.atleast_2d(sig)
    x, wts = np.polynomial.legendre.leggauss(nodes)
    cuts = [0, 1e-3, 1e-2, 3e-2, 1e-1, 3e-1, 1.0]
    total = np.zeros(sig.shape[0])
    for a, b in zip(cuts[:-1], cuts[1:]):
        u = 0.5 * (b - a) * x + 0.5 * (b + a)
        t = 1 - u ** 2
        f = np.ones((sig.shape[0], u.size))
        for i in range(sig.shape[1]):
            f = f / np.sqrt(1 - t[None, :] ** 2 + t[None, :] ** 2 * np.clip(sig[:, i:i + 1], 0, None))
        total += (f * (2 * u)[None, :] * wts[None, :]).sum(1) * 0.5 * (b - a)
    return total


def part_A(out):
    out.append("== A. basis Gram matrix vs kernel formula (5.1); kappa_L (F1)")
    rng = np.random.default_rng(5)
    for cutoff in ("cube", "ball"):
        for L in (1, 2, 3, 4, 8):
            K = lattice(L, cutoff)
            Kp = half(K)
            D = len(K)
            kappa = (K[:, 0] ** 2).sum() / (D * L * L)
            M0 = Mmat(Kp, D, L, np.zeros(2))
            Agram = M0 @ M0.T
            errA = np.abs(Agram - np.diag([1, kappa, kappa])).max()
            errB = 0.0
            for _ in range(20):
                w = rng.uniform(-np.pi * L, np.pi * L, 2)
                Mw = Mmat(Kp, D, L, w)
                Bgram = M0 @ Mw.T
                k, g, H = kernel_derivs(K, L, w)
                Bform = np.block([[np.array([[k]]), g[None, :]], [-g[:, None], -H]])
                errB = max(errB, np.abs(Bgram - Bform).max())
            extra = f" (L+1)/(3L)={(L + 1) / (3 * L):.6f}" if cutoff == "cube" else ""
            out.append(f"{cutoff} L={L} D={D} kappa_L={kappa:.6f}{extra} max|A_gram-diag(1,k,k)|={errA:.1e} max|B_gram-B_(5.1)|={errB:.1e}")


def part_B(out):
    out.append("== B. sigma~_1 at special points w = L*theta (Lemma 8.1: > 0 for L >= 2; ball L = 1 has D = 5 < 6)")
    thetas = [(np.pi, 0), (0, np.pi), (np.pi, np.pi), (np.pi / 2, 0), (2 * np.pi / 3, 0), (np.pi, np.pi / 2), (np.pi / 2, np.pi / 2),
              (0.3, 0.0), (2.0, 1.0)]
    for cutoff in ("cube", "ball"):
        for L in (1, 2, 3):
            K = lattice(L, cutoff)
            Kp = half(K)
            D = len(K)
            kappa = (K[:, 0] ** 2).sum() / (D * L * L)
            vals = []
            for th in thetas:
                ev, _, _ = two_point(Kp, D, L, L * np.array(th), kappa)
                vals.append(ev[0])
            out.append(f"{cutoff} L={L} D={D} sigma1 at theta in [(pi,0),(0,pi),(pi,pi),(pi/2,0),(2pi/3,0),(pi,pi/2),(pi/2,pi/2),(0.3,0),(2,1)]: "
                       + " ".join(f"{v:.2e}" for v in vals))


def part_C(out):
    out.append("== C. near diagonal: min over directions and 0.02<=|w|<=1 of sigma~_2/|w|^2; log-slope of sigma~_1 on [0.05,0.2]")
    angles = np.linspace(0, np.pi / 4, 9)
    radii = np.geomspace(0.02, 1.0, 25)
    for cutoff in ("cube", "ball"):
        for L in (2, 4, 8, 16, 32, 64):
            K = lattice(L, cutoff)
            Kp = half(K)
            D = len(K)
            kappa = (K[:, 0] ** 2).sum() / (D * L * L)
            ratio = np.inf
            slopes = []
            for a in angles:
                e = np.array([np.cos(a), np.sin(a)])
                s1 = []
                for r in radii:
                    ev, _, _ = two_point(Kp, D, L, r * e, kappa)
                    ratio = min(ratio, ev[1] / r ** 2)
                    s1.append(ev[0])
                s1 = np.array(s1)
                sel = (radii >= 0.05) & (radii <= 0.2)
                slopes.append(np.polyfit(np.log(radii[sel]), np.log(s1[sel]), 1)[0])
            out.append(f"{cutoff} L={L}: min sigma2/|w|^2 = {ratio:.4f}; log-slope of sigma1: min {min(slopes):.3f} max {max(slopes):.3f}")


def grid_derivs(L, cutoff, n):
    """k_L and derivatives up to order 2 on the grid w = L*2*pi*j/n, j in Z_n^2, by FFT. Returns dict and coordinate arrays."""
    K = lattice(L, cutoff).astype(int)
    D = len(K)
    lam = K / L
    out = {}
    idx = (K[:, 0] % n, K[:, 1] % n)
    for alpha in [(0, 0), (1, 0), (0, 1), (2, 0), (1, 1), (0, 2)]:
        coef = (1j * lam[:, 0]) ** alpha[0] * (1j * lam[:, 1]) ** alpha[1] / D
        A = np.zeros((n, n), dtype=complex)
        np.add.at(A, idx, coef)
        out[alpha] = np.real(np.fft.ifft2(A) * n * n)
    j = np.arange(n)
    jj = np.where(j > n // 2, j - n, j)                # representative in Q_L
    W1, W2 = np.meshgrid(2 * np.pi * L * jj / n, 2 * np.pi * L * jj / n, indexing="ij")
    return out, W1, W2, (K[:, 0] ** 2).sum() / (D * L * L)


def part_D(out):
    out.append("== D. Lemma 8.4: max over w of |w|_inf * max_{|alpha|<=2} |d^alpha k_L(w)| (FFT grid step pi/8 on Q_L, plus fine grid |w|_inf<=6)")
    for cutoff in ("cube", "ball"):
        res = []
        for L in (1, 2, 4, 8, 16, 32, 64):
            n = 16 * L
            der, W1, W2, kappa = grid_derivs(L, cutoff, n)
            winf = np.maximum(np.abs(W1), np.abs(W2))
            mx = np.max([np.abs(v) for v in der.values()], axis=0)
            val = (winf * mx).max()
            K = lattice(L, cutoff)
            g = np.linspace(-6, 6, 121)
            best = 0.0
            for a in g:
                for b in g:
                    w = np.array([a, b])
                    if max(abs(a), abs(b)) > np.pi * L:
                        continue
                    k, gr, H = kernel_derivs(K, L, w)
                    best = max(best, max(abs(a), abs(b)) * max(abs(k), np.abs(gr).max(), np.abs(H).max()))
            res.append(f"L={L}:{max(val, best):.3f}")
        C2 = 1.5 * np.pi if cutoff == "cube" else 3 * np.pi * 3 * 2
        out.append(f"{cutoff}: " + " ".join(res) + f"   (constructor's C_2 = {C2:.2f})")


def part_E(out):
    out.append("== E. far/middle range on the FFT grid (step pi/8): min sigma~_1 (|w|>=2, |w|>=5), max ||B~|| (|w|>=40), max J0*min(|w|,1)")
    for cutoff in ("cube", "ball"):
        for L in (2, 4, 8, 16, 32):
            n = 16 * L
            der, W1, W2, kappa = grid_derivs(L, cutoff, n)
            r = np.hypot(W1, W2)
            mask = r > 0
            k = der[(0, 0)][mask]
            g = np.stack([der[(1, 0)][mask], der[(0, 1)][mask]], -1)
            H = np.stack([np.stack([der[(2, 0)][mask], der[(1, 1)][mask]], -1),
                          np.stack([der[(1, 1)][mask], der[(0, 2)][mask]], -1)], -2)
            N = k.size
            B = np.zeros((N, 3, 3))
            B[:, 0, 0] = k
            B[:, 0, 1:] = g
            B[:, 1:, 0] = -g
            B[:, 1:, 1:] = -H
            a = np.array([1.0, kappa, kappa]) ** -0.5
            Bt = a[None, :, None] * B * a[None, None, :]
            St = np.eye(3)[None] - np.einsum("nji,njk->nik", Bt, Bt)
            ev = np.linalg.eigvalsh(St)
            rr = r[mask]
            s2 = ev[:, 0][rr >= 2].min() if (rr >= 2).any() else np.nan
            s5 = ev[:, 0][rr >= 5].min() if (rr >= 5).any() else np.nan
            nb = np.linalg.norm(Bt[rr >= 40], ord=2, axis=(1, 2)).max() if (rr >= 40).any() else np.nan
            sel = rr >= 1
            j0 = J0(ev[sel])
            jmax = (j0 * np.minimum(rr[sel], 1)).max()
            out.append(f"{cutoff} L={L}: kappa={kappa:.4f} min_s1(|w|>=2)={s2:.4f} min_s1(|w|>=5)={s5:.4f} max||B~||(|w|>=40)={nb:.4f} "
                       f"max J0*min(|w|,1) on grid |w|>=1: {jmax:.3f}")
    # near-diagonal J0*|w| along radial lines (uses the QR two-point routine)
    for cutoff in ("cube", "ball"):
        res = []
        for L in (2, 8, 32):
            K = lattice(L, cutoff)
            Kp = half(K)
            D = len(K)
            kappa = (K[:, 0] ** 2).sum() / (D * L * L)
            best = 0.0
            for ang in np.linspace(0, np.pi / 4, 5):
                e = np.array([np.cos(ang), np.sin(ang)])
                for rad in np.geomspace(0.02, 1.0, 12):
                    ev, _, _ = two_point(Kp, D, L, rad * e, kappa)
                    best = max(best, J0(ev[None, :])[0] * rad)
            res.append(f"L={L}:{best:.3f}")
        out.append(f"{cutoff}: max over 0.02<=|w|<=1 of J0(w)*|w| (radial lines): " + " ".join(res))


def part_F(out):
    out.append("== F. off-grid minima: min sigma~_1 over 2<=|w|<=3 and 5<=|w|<=6 (angles 0..pi/4 step pi/720, radii step 0.01)")
    angles = np.linspace(0, np.pi / 4, 181)
    for cutoff in ("cube", "ball"):
        for L in (2, 4, 8, 16, 32, 64):
            K = lattice(L, cutoff)
            Kp = half(K)
            D = len(K)
            kappa = (K[:, 0] ** 2).sum() / (D * L * L)
            res = []
            for r0 in (2.0, 5.0):
                best = (np.inf, 0, 0)
                for r in np.arange(r0, r0 + 1.0001, 0.01):
                    for a in angles:
                        w = r * np.array([np.cos(a), np.sin(a)])
                        if np.abs(w).max() > np.pi * L:
                            continue
                        s1 = two_point(Kp, D, L, w, kappa)[0][0]
                        if s1 < best[0]:
                            best = (s1, r, a)
                res.append(f"min_s1(|w|>={r0:.0f}) ~ {best[0]:.4f} at |w|={best[1]:.2f}, angle={np.degrees(best[2]):.1f}deg")
            out.append(f"{cutoff} L={L}: " + "; ".join(res))


def part_G(out):
    out.append("== G. constructor Remark 8.8 [numerical]: min sigma~_1 over 1<=|w|<=2 and min sigma~_2 over 1<=|w|<=5 "
               "(angles 0..pi/4 step pi/360; radii step 0.01 resp. 0.02)")
    angles = np.linspace(0, np.pi / 4, 91)
    for cutoff in ("cube", "ball"):
        for L in (16, 32, 64):
            K = lattice(L, cutoff)
            Kp = half(K)
            D = len(K)
            kappa = (K[:, 0] ** 2).sum() / (D * L * L)
            b1, b2 = (np.inf, 0), (np.inf, 0)
            for r in np.arange(1.0, 5.0001, 0.01):
                for a in angles:
                    if r > 2.0001 and round(r * 100) % 2:
                        continue
                    ev = two_point(Kp, D, L, r * np.array([np.cos(a), np.sin(a)]), kappa)[0]
                    if r <= 2.0001 and ev[0] < b1[0]:
                        b1 = (ev[0], r)
                    if ev[1] < b2[0]:
                        b2 = (ev[1], r)
            out.append(f"{cutoff} L={L}: min sigma1 (1<=|w|<=2) = {b1[0]:.2e} at |w|={b1[1]:.2f}; "
                       f"min sigma2 (1<=|w|<=5) = {b2[0]:.4f} at |w|={b2[1]:.2f}")


if __name__ == "__main__":
    parts = sys.argv[1] if len(sys.argv) > 1 else "ABCDE"
    out = []
    for p in parts:
        {"A": part_A, "B": part_B, "C": part_C, "D": part_D, "E": part_E, "F": part_F, "G": part_G}[p](out)
        print("\n".join(out[-20:]), flush=True)
    open(f"out/two_point_audit_{parts}.txt", "w").write("\n".join(out) + "\n")
