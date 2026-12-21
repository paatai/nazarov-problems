"""Independent numerical checks for the hostile audit of targets/trig-upper-tail/constructor_A.md.
Evidence only. Run with:  OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2 nice -n 10 python3 audit_checks.py

(A) Lemma S(a),(g): Poisson summation and normalisations, k_b(w) = D^{-1} sum psi^2(k/L) e^{ik.w/L}
    = (V_L/D) sum_n (psi^2)^vee(w + 2 pi L n), for m = 1 (interval) and m = 2 (ball), plus the decay of k_b versus k_L.
(B) Lemma Q: the tube identity int_{T_L x [-tau,tau]^m} |H(x+iy)|^2 = V_L sum_k |g_k|^2 prod_j w(k_j/L),
    w(l) = sinh(2 tau l)/l, checked by quadrature (m = 1 and m = 2), and max_k prod_j w <= (2 tau)^m e^{2 m tau}.
(C) Lemma D: lambda_min of Cov(F(y_i), grad F(y_i))_i for m = 2, cube and ball, full-torus grids of spacing s
    (dimension count forces singularity for small s) and adversarial local search over s-separated configurations.
(D) Remark 6.2 with the text's eps = 5^{-n} and the smallest admissible L = n: oval count by component labelling in
    rescaled coordinates, M_Q on the distinguished boundary of the unit polydisc, and the right side of the bound.
"""
import numpy as np
from scipy import ndimage, special

rng = np.random.default_rng(20261221)


def smooth_step(t):
    t = np.clip(t, 0.0, 1.0)
    a = np.where(t > 0, np.exp(-1.0 / np.maximum(t, 1e-300)), 0.0)
    b = np.where(t < 1, np.exp(-1.0 / np.maximum(1 - t, 1e-300)), 0.0)
    return a / (a + b)


def psi_radial(r, omega):
    # 1 on |xi| <= 1 - 2 omega, 0 on |xi| >= 1 - omega
    return smooth_step((1 - omega - r) / omega)


def lattice(L, m, cutoff):
    R = int(np.floor(L))
    g = np.arange(-R, R + 1)
    K = np.stack(np.meshgrid(*([g] * m), indexing="ij"), -1).reshape(-1, m)
    if cutoff == "ball":
        K = K[(K ** 2).sum(1) <= L * L + 1e-9]
    return K


# ---------------------------------------------------------------- (A)
def check_A(out):
    out.append("(A) Lemma S: Poisson summation / normalisation of k_b, and decay")
    omega = 0.2
    # m = 1
    for L in (10, 25, 60):
        K = lattice(L, 1, "cube")[:, 0]
        D = len(K)
        VL = 2 * np.pi * L
        xi = np.linspace(-1, 1, 20001)
        p2 = psi_radial(np.abs(xi), omega) ** 2
        dxi = xi[1] - xi[0]

        def check(x):  # (psi^2)^vee(x) = (2 pi)^{-1} int psi^2(xi) e^{i xi x} dxi
            return (p2[None, :] * np.cos(np.outer(x, xi))).sum(1) * dxi / (2 * np.pi)

        w = np.linspace(0, np.pi * L, 400)
        direct = (psi_radial(np.abs(K / L), omega) ** 2 * np.cos(np.outer(w, K / L))).sum(1) / D
        pois = np.zeros_like(w)
        for n in range(-3, 4):
            pois += check(w + 2 * np.pi * L * n)
        pois *= VL / D
        kL = np.cos(np.outer(w, K / L)).sum(1) / D
        dec = " ".join(f"|w|>={R}: {np.abs(direct[w >= R]).max():.1e} vs {np.abs(kL[w >= R]).max():.1e};"
                       for R in (15, 40, 80) if R < np.pi * L)
        out.append(f"  m=1 L={L:3d} D={D:4d}: max|direct-Poisson|={np.abs(direct-pois).max():.2e}; "
                   f"k_b(0)={direct[0]:.4f}, 1-k_b(0)=sigma_S^2={1-direct[0]:.4f} (2m*omega={2*omega}); "
                   f"max|k_b| vs max|k_L| on {dec}")
    # m = 2 ball
    for L in (8.0, 16.0, 30.0):
        K = lattice(L, 2, "ball")
        D = len(K)
        VL = (2 * np.pi * L) ** 2
        r = np.linspace(0, 1, 4001)
        p2r = psi_radial(r, omega) ** 2
        dr = r[1] - r[0]

        def check2(x):  # (psi^2)^vee(x) = (2 pi)^{-1} int_0^1 psi^2(r) J0(r|x|) r dr
            rad = np.sqrt((x ** 2).sum(-1))
            return (p2r[None, :] * special.j0(np.outer(rad, r)) * r[None, :]).sum(1) * dr / (2 * np.pi)

        ws = rng.uniform(-np.pi * L, np.pi * L, size=(150, 2))
        ws[0] = 0
        psiK = psi_radial(np.sqrt((K ** 2).sum(1)) / L, omega) ** 2
        direct = (psiK[None, :] * np.cos(ws @ K.T / L)).sum(1) / D
        pois = np.zeros(len(ws))
        for n1 in range(-2, 3):
            for n2 in range(-2, 3):
                pois += check2(ws + 2 * np.pi * L * np.array([n1, n2]))
        pois *= VL / D
        out.append(f"  m=2 ball L={L:4.0f} D={D:5d}: max|direct-Poisson|={np.abs(direct-pois).max():.2e}; "
                   f"sigma_S^2={1-direct[0]:.4f} (2m*omega={4*omega}); V_L/D={VL/D:.3f} <= A_2={(2*np.pi)**2*2:.1f}")


# ---------------------------------------------------------------- (B)
def check_B(out):
    out.append("(B) Lemma Q: tube identity and diagonal bound")
    tau = 0.7
    for m, L in ((1, 6), (2, 4)):
        K = lattice(L, m, "cube")
        D = len(K)
        VL = (2 * np.pi * L) ** m
        # Hermitian coefficients g_{-k} = conj(g_k)
        g = (rng.standard_normal(D) + 1j * rng.standard_normal(D)) / np.sqrt(2 * D)
        idx = {tuple(k): i for i, k in enumerate(K)}
        for i, k in enumerate(K):
            j = idx[tuple(-k)]
            if j < i:
                g[i] = np.conj(g[j])
            elif j == i:
                g[i] = g[i].real
        lam = K / L
        wk = np.prod(np.where(np.abs(lam) > 0, np.sinh(2 * tau * lam) / np.where(lam == 0, 1, lam), 2 * tau), axis=1)
        rhs = VL * (np.abs(g) ** 2 * wk).sum()
        # quadrature: x on a periodic grid (exact for trig polys), y by Gauss-Legendre
        nx = 4 * int(L) + 3
        xs = 2 * np.pi * L * np.arange(nx) / nx
        yg, yw = np.polynomial.legendre.leggauss(40)
        yg, yw = tau * yg, tau * yw
        Z = (xs[:, None] + 1j * yg[None, :]).ravel()
        wz = np.outer(np.full(nx, 2 * np.pi * L / nx), yw).ravel()
        freqs = np.arange(-L, L + 1)
        E = np.exp(1j * np.outer(Z, freqs / L))
        if m == 1:
            H = E @ g[np.argsort(K[:, 0])]
            lhs = (np.abs(H) ** 2 * wz).sum()
        else:
            G = np.zeros((2 * L + 1, 2 * L + 1), complex)
            G[K[:, 0] + L, K[:, 1] + L] = g
            H = E @ G @ E.T
            lhs = (np.abs(H) ** 2 * np.outer(wz, wz)).sum()
        out.append(f"  m={m} L={L} tau={tau}: tube integral {lhs:.10f}, diagonal formula {rhs:.10f}, rel.err "
                   f"{abs(lhs-rhs)/rhs:.1e}; max_k prod w = {wk.max():.4f} <= (2tau)^m e^(2m tau) = "
                   f"{(2*tau)**m*np.exp(2*m*tau):.4f}")


# ---------------------------------------------------------------- (C)
def half_lattice(K):
    pos = (K[:, 0] > 0) | ((K[:, 0] == 0) & (K[:, 1] > 0))
    return K[pos]


def design(Y, Kp, L, D):
    # rows: F(y_i), d1 F(y_i), d2 F(y_i); columns: orthonormal coefficients (1, sqrt2 cos, sqrt2 sin)/sqrt(D)
    ph = Y @ Kp.T / L
    c, s = np.cos(ph), np.sin(ph)
    a = np.sqrt(2.0 / D)
    one = np.full((len(Y), 1), 1 / np.sqrt(D))
    rowF = np.hstack([one, a * c, a * s])
    rows = [rowF]
    for i in range(2):
        li = Kp[:, i] / L
        rows.append(np.hstack([0 * one, -a * s * li, a * c * li]))
    return np.vstack(rows)


def lam_min(Y, Kp, L, D):
    M = design(Y, Kp, L, D)
    if M.shape[0] > M.shape[1]:
        return 0.0
    sv = np.linalg.svd(M, compute_uv=False)
    return sv[-1] ** 2


def torus_sep(Y, T):
    d = np.abs(Y[:, None, :] - Y[None, :, :]) % T
    d = np.minimum(d, T - d).max(-1)
    np.fill_diagonal(d, np.inf)
    return d.min()


def check_C(out):
    out.append("(C) Lemma D: lambda_min of Cov((F, grad F)(y_i))_i, m = 2")
    for cutoff in ("cube", "ball"):
        for L in (12, 24):
            K = lattice(L, 2, cutoff)
            D = len(K)
            Kp = half_lattice(K)
            T = 2 * np.pi * L
            single = lam_min(np.zeros((1, 2)), Kp, L, D)
            line = [f"  {cutoff:4s} L={L:2d} D={D:4d} single point {single:.4f}; full grids:"]
            for s in (3.0, 4.0, 5.0, 6.0, 7.0, 8.0, 10.0, 12.0):
                ng = int(np.floor(T / s))
                g = T * np.arange(ng) / ng
                Y = np.stack(np.meshgrid(g, g, indexing="ij"), -1).reshape(-1, 2)
                line.append(f"s={s:g}:{lam_min(Y, Kp, L, D):.3f}(3n/D={3*len(Y)/D:.2f})")
            out.append(" ".join(line))
    # adversarial local search, n points, separation >= s (sup norm on the torus)
    for cutoff in ("cube", "ball"):
        L = 24
        K = lattice(L, 2, cutoff)
        D = len(K)
        Kp = half_lattice(K)
        T = 2 * np.pi * L
        res = []
        for s in (3.0, 4.0, 6.0, 8.0):
            best = np.inf
            for restart in range(6):
                n = 24
                Y = []
                while len(Y) < n:
                    y = rng.uniform(0, 9 * s, 2)  # packed in a window (9s < T/2) to force interactions
                    if all(np.abs(y - z).max() >= s for z in Y):
                        Y.append(y)
                Y = np.array(Y)
                cur = lam_min(Y, Kp, L, D)
                for it in range(250):
                    i = rng.integers(n)
                    Z = Y.copy()
                    Z[i] = (Z[i] + rng.normal(0, 0.4 * s, 2)) % T
                    if torus_sep(Z, T) < s:
                        continue
                    v = lam_min(Z, Kp, L, D)
                    if v < cur:
                        Y, cur = Z, v
                best = min(best, cur)
            res.append(f"s={s:g}:{best:.4f}")
        out.append(f"  adversarial search, {cutoff}, L=24, 24 points, 6x250 steps: min lambda_min " + " ".join(res))


# ---------------------------------------------------------------- (D)
def cheb(n, w):
    return np.polynomial.chebyshev.chebval(w, [0] * n + [1])


def check_D(out):
    out.append("(D) Remark 6.2 with eps = 5^{-n}, L = n (smallest admissible) and L = 3n")
    for n in (4, 8, 12, 16, 24, 32, 40, 60):
        for L in (n, 3 * n):
            eps = 5.0 ** (-n)
            # rescale h = x1 - 0.1 = sqrt(eps) * hp; ovals have |hp| <= sqrt(2)*(1+o(1))
            hp = np.linspace(-3, 3, 241)
            y = np.linspace(-0.5, 0.5, 40001)
            Tn = cheb(n, 2 * L * np.sin(y / L))
            first = (2 * L * L / eps) * np.sin(np.sqrt(eps) * hp / (2 * L)) ** 2
            neg = first[:, None] - Tn[None, :] < 0  # u/eps < 0: interiors of the ovals
            lab, k = ndimage.label(neg)
            touching = set(np.unique(np.concatenate([lab[:, 0], lab[:, -1], lab[0, :], lab[-1, :]]))) - {0}
            ovals = k - len(touching)
            # M_Q on the distinguished boundary |z1| = |z2| = 1 (maximum principle on the polydisc)
            th = np.linspace(0, 2 * np.pi, 721)
            z = np.exp(1j * th)
            A = 2 * L * L * np.sin((z - 0.1) / (2 * L)) ** 2
            B = eps * cheb(n, 2 * L * np.sin(z / L))
            MQ = np.abs(A[:, None] - B[None, :]).max()
            u0 = abs(2 * L * L * np.sin(0.05 / L) ** 2 - eps * cheb(n, 0.0))
            rhs = (1 + np.log(MQ / u0)) ** 2
            out.append(f"  n={n:2d} L={L:3d}: ovals={ovals:3d} (0.39n-1={0.39*n-1:5.2f}, n/2-1={n/2-1:4.1f}), "
                       f"M_Q={MQ:.4f}, |u(0)|={u0:.5f}, (1+log(M_Q/|u(0)|))^2={rhs:.2f}")


if __name__ == "__main__":
    out = []
    check_A(out)
    check_B(out)
    check_C(out)
    check_D(out)
    print("\n".join(out))
