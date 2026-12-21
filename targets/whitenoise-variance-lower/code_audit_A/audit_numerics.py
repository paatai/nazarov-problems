"""Evidence-only numerics for the hostile audit of constructor_A.md (target whitenoise-variance-lower).

Independent of code_A/: spectral synthesis with the analytic Fourier transform of q, own counting code
(marching squares with a centre-value rule for saddle cells), and a second kernel q2 = d/dx1 exp(-|x|^2/2)
(int q2 = 0 and q2 is odd, so it is outside BMM24's Hermitian setting as well as outside int q != 0).

Kernels (d = 2, qhat(l) = int q(x) exp(-i l.x) dx):
  q1 = Laplacian of exp(-|x|^2/2) = (|x|^2 - 2) exp(-|x|^2/2),  qhat1(l) = -2 pi |l|^2 exp(-|l|^2/2),
  q2 = d/dx1 exp(-|x|^2/2) = -x1 exp(-|x|^2/2),                  qhat2(l) = 2 pi i l1 exp(-|l|^2/2).
White noise on a torus grid of spacing h: F = ifft2(qhat * fft2(Z)) / h with Z i.i.d. N(0,1), so that
F(x) ~ sum_c q(x - y_c) W(cell_c) with W(cell) = h Z; derivatives are spectral.

Experiments:
 A  Lemma 9.1(a)-(b): psi = q * (a_L 1_Q cos(omega.y)) against a_L |qhat(omega)| cos(omega.x + theta0) in the core
    {x in Q : r(x) >= w}; the error in the |.|_2 norm (value + gradient + Hessian) relative to a_L |qhat(omega)|,
    for L = 8, 16, 32 (it should depend on w, not on L); and |psi|_2 outside Q.
 B  Term (I) mechanism on a torus (no boundary): g = F + M cos(omega1 x1 + theta), v = e2 (perpendicular to omega).
    Counts per unit area of v-tangency points {g = l, d1 g = 0} and of critical points {grad g = 0}, M = 0..12,
    and the exact Kac-Rice density of tangency points (discrete spectral moments of the simulated field).
 C  Kernel q2: Var N / (2R)^2 for R = 5, 10, 20, 30, and the plane-wave bump drop E N(R) - Psi(t1) (paired samples).
 C1 Kernel q1 at R = 20: means and Var N / (2R)^2, to compare with code_A (experiment 1) by separate code.
 D  Lemma 5.2(c) in d = 2: b0(X cap B) <= #Tan_v(g; B) + sum over the 4 edges (#zeros + 1) on random boxes B.

Usage: OMP_NUM_THREADS=2 nice -n 10 python3 audit_numerics.py [seed] [quick]
"""

import json
import sys
import time

import numpy as np
from scipy import ndimage
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
from scipy.special import erf

S4 = ndimage.generate_binary_structure(2, 1)
S8 = ndimage.generate_binary_structure(2, 2)


def qhat1(l1, l2):
    s = l1 ** 2 + l2 ** 2
    return -2 * np.pi * s * np.exp(-s / 2)


def qhat2(l1, l2):
    s = l1 ** 2 + l2 ** 2
    return 2j * np.pi * l1 * np.exp(-s / 2)


class Grid:
    def __init__(self, qhat, n, h):
        self.n, self.h = n, h
        k = 2 * np.pi * np.fft.fftfreq(n, d=h)
        self.L1, self.L2 = np.meshgrid(k, k, indexing="ij")
        self.qh = qhat(self.L1, self.L2)
        self.x = (np.arange(n) - n // 2) * h
        self.X1, self.X2 = np.meshgrid(self.x, self.x, indexing="ij")

    def noise_hat(self, Z):
        return self.qh * np.fft.fft2(Z) / self.h

    def conv_hat(self, phi):
        return self.qh * np.fft.fft2(phi)

    def real(self, A_hat, deriv=()):
        B = A_hat
        for a in deriv:
            B = B * (1j * (self.L1 if a == 1 else self.L2))
        return np.fft.ifft2(B).real

    def moment(self, a1, a2):
        """Sum over frequencies of l1^a1 l2^a2 |qhat|^2 / (n^2 h^2): spectral moments of the simulated field."""
        return float(np.sum(self.L1 ** a1 * self.L2 ** a2 * np.abs(self.qh) ** 2) / (self.n ** 2 * self.h ** 2))


def sl_box(x, a, b):
    idx = np.nonzero((x >= a - 1e-9) & (x <= b + 1e-9))[0]
    return slice(idx[0], idx[-1] + 1)


# ---------------------------------------------------------------- marching squares

def ms_segments(G1, G2):
    """Segments of the piecewise-linear zero set of G1 on a (non-periodic) grid, cell by cell.

    Returns (id_a, id_b, v_a, v_b): edge ids of the two end points of each segment and the values of G2 there
    (linear interpolation along the cell edge). Saddle cells are resolved with the centre value of G1.
    """
    n1, n2 = G1.shape
    P = G1 > 0
    # edges along axis 0: (i,j)-(i+1,j), shape (n1-1, n2); along axis 1: (i,j)-(i,j+1), shape (n1, n2-1)
    f0 = P[:-1, :] != P[1:, :]
    f1 = P[:, :-1] != P[:, 1:]
    with np.errstate(divide="ignore", invalid="ignore"):
        s0 = G1[:-1, :] / (G1[:-1, :] - G1[1:, :])
        s1 = G1[:, :-1] / (G1[:, :-1] - G1[:, 1:])
    v0 = G2[:-1, :] + s0 * (G2[1:, :] - G2[:-1, :])
    v1 = G2[:, :-1] + s1 * (G2[:, 1:] - G2[:, :-1])
    id0 = np.arange((n1 - 1) * n2).reshape(n1 - 1, n2)
    id1 = (n1 - 1) * n2 + np.arange(n1 * (n2 - 1)).reshape(n1, n2 - 1)
    # cell (i,j): corners a=(i,j), b=(i+1,j), c=(i+1,j+1), d=(i,j+1); edges ab, bc, dc, ad
    E = {
        "ab": (f0[:, :-1], v0[:, :-1], id0[:, :-1]),
        "dc": (f0[:, 1:], v0[:, 1:], id0[:, 1:]),
        "ad": (f1[:-1, :], v1[:-1, :], id1[:-1, :]),
        "bc": (f1[1:, :], v1[1:, :], id1[1:, :]),
    }
    cnt = sum(E[k][0].astype(np.int8) for k in E)
    out_a, out_b, out_va, out_vb = [], [], [], []

    def add(mask, e, f):
        out_a.append(E[e][2][mask])
        out_b.append(E[f][2][mask])
        out_va.append(E[e][1][mask])
        out_vb.append(E[f][1][mask])

    two = cnt == 2
    for e, f in [("ab", "bc"), ("ab", "dc"), ("ab", "ad"), ("bc", "dc"), ("bc", "ad"), ("dc", "ad")]:
        add(two & E[e][0] & E[f][0], e, f)
    four = cnt == 4
    if np.any(four):
        centre = (G1[:-1, :-1] + G1[1:, :-1] + G1[1:, 1:] + G1[:-1, 1:]) / 4
        same = (centre > 0) == P[:-1, :-1]  # a and c joined through the centre
        add(four & same, "ab", "bc")
        add(four & same, "dc", "ad")
        add(four & ~same, "ab", "ad")
        add(four & ~same, "bc", "dc")
    return (np.concatenate(out_a), np.concatenate(out_b), np.concatenate(out_va), np.concatenate(out_vb))


def zero_count(G1, G2):
    """Number of common zeros of (G1, G2): sign changes of G2 along the zero set of G1."""
    _, _, va, vb = ms_segments(G1, G2)
    return int(np.count_nonzero((va > 0) != (vb > 0)))


def wrap(A):
    """Append the first row and column, so that a non-periodic routine sees every cell of the torus once."""
    A = np.concatenate([A, A[:1, :]], axis=0)
    return np.concatenate([A, A[:, :1]], axis=1)


def b0_level(G):
    """Number of components of the piecewise-linear zero set of G on a rectangle (curves cut at the boundary)."""
    a, b, _, _ = ms_segments(G, G)
    if a.size == 0:
        return 0
    nodes, inv = np.unique(np.concatenate([a, b]), return_inverse=True)
    m = a.size
    A = coo_matrix((np.ones(m), (inv[:m], inv[m:])), shape=(nodes.size, nodes.size))
    return int(connected_components(A, directed=False)[0])


def b0_excursion(G):
    """Number of components of {G >= 0} on a rectangle: 4-neighbours, plus the diagonal of a saddle cell whose
    centre value is >= 0 (the same rule as in ms_segments)."""
    P = G >= 0
    n1, n2 = G.shape
    idx = np.arange(n1 * n2).reshape(n1, n2)
    rows, cols = [], []
    m = P[:-1, :] & P[1:, :]
    rows.append(idx[:-1, :][m]); cols.append(idx[1:, :][m])
    m = P[:, :-1] & P[:, 1:]
    rows.append(idx[:, :-1][m]); cols.append(idx[:, 1:][m])
    a, b, c, d = P[:-1, :-1], P[1:, :-1], P[1:, 1:], P[:-1, 1:]
    centre = (G[:-1, :-1] + G[1:, :-1] + G[1:, 1:] + G[:-1, 1:]) / 4 >= 0
    m = a & c & ~b & ~d & centre
    rows.append(idx[:-1, :-1][m]); cols.append(idx[1:, 1:][m])
    m = b & d & ~a & ~c & centre
    rows.append(idx[1:, :-1][m]); cols.append(idx[:-1, 1:][m])
    r = np.concatenate(rows); cc = np.concatenate(cols)
    A = coo_matrix((np.ones(r.size), (r, cc)), shape=(n1 * n2, n1 * n2))
    ncomp, lab = connected_components(A, directed=False)
    return int(np.unique(lab[P.ravel()]).size)


def count_inside(mask, structure):
    lab, k = ndimage.label(mask, structure=structure)
    if k == 0:
        return 0
    border = np.unique(np.concatenate([lab[0, :], lab[-1, :], lab[:, 0], lab[:, -1]]))
    return k - np.count_nonzero(border)


def counts(Fbox, levels):
    out = {}
    for l in levels:
        out["ES(%g)" % l] = count_inside(Fbox >= l, S4)
        out["LS(%g)" % l] = count_inside(Fbox > l, S4) + count_inside(Fbox <= l, S8)
    return out


# ---------------------------------------------------------------- experiment A

def experiment_A(Ls, ws, wps, h=0.1, margin=20.0):
    res = {}
    for name, qhat, om, theta0 in [("q1", qhat1, (np.sqrt(2.0), 0.0), np.pi), ("q2", qhat2, (1.0, 0.0), np.pi / 2)]:
        qh_om = qhat(np.array(om[0]), np.array(om[1]))
        absq = float(np.abs(qh_om))
        assert abs(np.angle(qh_om) % (2 * np.pi) - theta0 % (2 * np.pi)) < 1e-12
        res[name] = {"omega": om, "|qhat(omega)|": absq, "theta0": theta0, "L": {}}
        for L in Ls:
            n = int(round((L + 2 * margin) / h))
            G = Grid(qhat, n, h)
            inQ = (np.abs(G.X1) <= L / 2) & (np.abs(G.X2) <= L / 2)
            pr = np.prod([np.sin(o * L) / o if o != 0 else L for o in om])
            aL = (L ** 2 / 2 + pr / 2) ** -0.5
            phi = np.where(inQ, aL * np.cos(om[0] * G.X1 + om[1] * G.X2), 0.0)
            ph = G.conv_hat(phi)
            psi = G.real(ph)
            p1, p2 = G.real(ph, (1,)), G.real(ph, (2,))
            p11, p12, p22 = G.real(ph, (1, 1)), G.real(ph, (1, 2)), G.real(ph, (2, 2))
            u = om[0] * G.X1 + om[1] * G.X2 + theta0
            amp = aL * absq
            e0 = psi - amp * np.cos(u)
            e1 = p1 + amp * om[0] * np.sin(u)
            e2 = p2 + amp * om[1] * np.sin(u)
            e11 = p11 + amp * om[0] ** 2 * np.cos(u)
            e12 = p12 + amp * om[0] * om[1] * np.cos(u)
            e22 = p22 + amp * om[1] ** 2 * np.cos(u)

            def norm2(a, b1, b2, c11, c12, c22):
                hess = np.abs((c11 + c22) / 2) + np.sqrt(((c11 - c22) / 2) ** 2 + c12 ** 2)
                return np.abs(a) + np.hypot(b1, b2) + hess

            err = norm2(e0, e1, e2, e11, e12, e22) / amp
            out = norm2(psi, p1, p2, p11, p12, p22) / amp
            r = L / 2 - np.maximum(np.abs(G.X1), np.abs(G.X2))  # r(x) inside Q, -dist_inf outside
            dist = np.hypot(np.maximum(np.abs(G.X1) - L / 2, 0), np.maximum(np.abs(G.X2) - L / 2, 0))
            core = {("w=%g" % w): float(np.max(err[inQ & (r >= w)])) for w in ws if w < L / 2}
            outside = {("w'=%g" % w): float(np.max(out[dist >= w])) for w in wps}
            res[name]["L"][str(L)] = {"a_L": aL, "a_L*|qhat|": amp, "core: max rel. error |psi - main|_2": core,
                                      "outside: max |psi|_2 / (a_L|qhat|)": outside}
    return res


# ---------------------------------------------------------------- experiment B

def kac_rice_tangency(G, om1, M, l, nu=4096):
    """Exact Kac-Rice density of {g = l, d1 g = 0} for g = F + M cos(om1 x1 + u), averaged over the phase,
    with the spectral moments of the simulated (isotropic) field F."""
    s00, s11, s22, s1111 = G.moment(0, 0), G.moment(2, 0), G.moment(0, 2), G.moment(4, 0)
    c0 = -s11  # Cov(F, d11 F); d1F is independent of (F, d11F), d2F of (F, d1F, d11F)
    u = (np.arange(nu) + 0.5) * 2 * np.pi / nu
    mu, mu1, mu11 = M * np.cos(u), -M * om1 * np.sin(u), -M * om1 ** 2 * np.cos(u)
    a, b = l - mu, -mu1
    p = np.exp(-a ** 2 / (2 * s00) - b ** 2 / (2 * s11)) / (2 * np.pi * np.sqrt(s00 * s11))
    m = (c0 / s00) * a + mu11
    sd = np.sqrt(s1111 - c0 ** 2 / s00)
    e_abs = sd * np.sqrt(2 / np.pi) * np.exp(-m ** 2 / (2 * sd ** 2)) + m * erf(m / (sd * np.sqrt(2)))
    return float(np.mean(np.sqrt(2 * s22 / np.pi) * e_abs * p))


def experiment_B(rng, Ms, levels, nsamp, T=40.0, h=0.1, kpw=9):
    n = int(round(T / h))
    G = Grid(qhat1, n, h)
    om1 = 2 * np.pi * kpw / T  # periodic on the torus, close to the maximiser sqrt(2) of |qhat1|
    area = T * T
    tan = {l: {M: [] for M in Ms} for l in levels}
    crit = {M: [] for M in Ms}
    for _ in range(nsamp):
        Fh = G.noise_hat(rng.standard_normal((n, n)))
        F, F1, F2 = G.real(Fh), G.real(Fh, (1,)), G.real(Fh, (2,))
        th = rng.uniform(0, 2 * np.pi)
        for M in Ms:
            g = F + M * np.cos(om1 * G.X1 + th)
            g1 = F1 - M * om1 * np.sin(om1 * G.X1 + th)
            crit[M].append(zero_count(wrap(g1), wrap(F2)))
            for l in levels:
                tan[l][M].append(zero_count(wrap(g - l), wrap(g1)))
    res = {"T": T, "h": h, "omega": [om1, 0.0], "v": [0.0, 1.0], "nsamp": nsamp,
           "Var F": G.moment(0, 0), "Var d1F": G.moment(2, 0), "tangency": {}, "critical": {}}
    for l in levels:
        res["tangency"]["l=%g" % l] = {
            ("M=%g" % M): {"per unit area (sim)": float(np.mean(tan[l][M]) / area),
                           "s.e.": float(np.std(tan[l][M], ddof=1) / np.sqrt(nsamp) / area),
                           "Kac-Rice": kac_rice_tangency(G, om1, M, l)} for M in Ms}
    res["critical"] = {("M=%g" % M): {"per unit area (sim)": float(np.mean(crit[M]) / area),
                                      "s.e.": float(np.std(crit[M], ddof=1) / np.sqrt(nsamp) / area)} for M in Ms}
    return res


# ---------------------------------------------------------------- experiment C

def variance_table(rng, qhat, Rs, nvar, levels, h):
    res = {}
    for R in Rs:
        n = int(round((2 * R + 20) / h))
        G = Grid(qhat, n, h)
        sl = sl_box(G.x, -R, R)
        data = {}
        for _ in range(nvar):
            c = counts(G.real(G.noise_hat(rng.standard_normal((n, n))))[sl, sl], levels)
            for k, v in c.items():
                data.setdefault(k, []).append(v)
        out = {}
        for k, v in data.items():
            v = np.asarray(v, float)
            var = v.var(ddof=1)
            m4 = np.mean((v - v.mean()) ** 4)
            out[k] = {"mean": v.mean(), "s.e. mean": v.std(ddof=1) / np.sqrt(v.size), "Var/(2R)^2": var / (2 * R) ** 2,
                      "s.e.": np.sqrt(max(m4 - var ** 2, 0) / v.size) / (2 * R) ** 2}
        res["R=%g" % R] = out
    return res


def experiment_C(rng, Rs, nvar, R_drop, L, Ms, ndrop, levels, h=0.2):
    res = {"kernel": "q2 = d/dx1 exp(-|x|^2/2)", "Var F": np.pi / 2, "h": h,
           "variance": variance_table(rng, qhat2, Rs, nvar, levels, h)}
    # drop test
    R = R_drop
    n = int(round((2 * R + 20) / h))
    G = Grid(qhat2, n, h)
    sl, slQ = sl_box(G.x, -R, R), sl_box(G.x, -L / 2, L / 2)
    om = 1.0
    inQ = (np.abs(G.X1) <= L / 2 + 1e-9) & (np.abs(G.X2) <= L / 2 + 1e-9)
    phi = np.where(inQ, np.cos(om * G.X1), 0.0)
    phi /= np.sqrt(h ** 2 * np.sum(phi ** 2))  # Var xi = 1 exactly in the discrete model
    psi = G.real(G.conv_hat(phi))  # = Cov(F(x), xi)
    absq = 2 * np.pi * om * np.exp(-om ** 2 / 2)
    aL = float(np.max(np.abs(phi)))
    base, gain, bump = {}, {}, {M: {} for M in Ms}
    for _ in range(ndrop):
        Z = rng.standard_normal((n, n))
        F = G.real(G.noise_hat(Z))
        xi = h * np.sum(phi * Z)
        Fj = F - xi * psi
        for k, v in counts(F[sl, sl], levels).items():
            base.setdefault(k, []).append(v)
        for k, v in counts(F[slQ, slQ], levels).items():
            gain.setdefault(k, []).append(v)
        for M in Ms:
            t1 = M / (aL * absq)
            for k, v in counts((Fj + t1 * psi)[sl, sl], levels).items():
                bump[M].setdefault(k, []).append(v)
    drop = {"R": R, "L": L, "omega": [om, 0.0], "a_L": aL, "|qhat(omega)|": absq,
            "max|psi| on Q / (a_L|qhat|)": float(np.max(np.abs(psi[slQ, slQ])) / (aL * absq)), "counts": {}}
    for k in base:
        b, g = np.asarray(base[k], float), np.asarray(gain[k], float)
        d = {"E N(R)": b.mean(), "gain E N(Q;F)": g.mean()}
        for M in Ms:
            v = np.asarray(bump[M][k], float)
            d["drop M=%g" % M] = (b - v).mean()
            d["s.e. M=%g" % M] = (b - v).std(ddof=1) / np.sqrt(ndrop)
        drop["counts"][k] = d
    res["drop"] = drop
    return res


# ---------------------------------------------------------------- experiment D

def experiment_D(rng, ntrial, sides, levels, Mb, T=40.0, h=0.1, kpw=9):
    n = int(round(T / h))
    G = Grid(qhat1, n, h)
    om1 = 2 * np.pi * kpw / T
    worst = {"LS": -10 ** 9, "ES": -10 ** 9}
    tot = {"LS": [0, 0], "ES": [0, 0]}
    ntests = 0
    for _ in range(ntrial):
        Fh = G.noise_hat(rng.standard_normal((n, n)))
        F, F1 = G.real(Fh), G.real(Fh, (1,))
        for M in (0.0, Mb):
            th = rng.uniform(0, 2 * np.pi)
            g = F + M * np.cos(om1 * G.X1 + th)
            g1 = F1 - M * om1 * np.sin(om1 * G.X1 + th)
            for s in sides:
                k = int(round(s / h))
                i0, j0 = rng.integers(0, n - k - 1, size=2)
                for l in levels:
                    B = g[i0:i0 + k + 1, j0:j0 + k + 1] - l
                    B1 = g1[i0:i0 + k + 1, j0:j0 + k + 1]
                    tanB = zero_count(B, B1)
                    edges = [B[0, :], B[-1, :], B[:, 0], B[:, -1]]
                    bnd = sum(int(np.count_nonzero((e[:-1] > 0) != (e[1:] > 0))) + 1 for e in edges)
                    rhs = tanB + bnd
                    for key, lhs in (("LS", b0_level(B)), ("ES", b0_excursion(B))):
                        worst[key] = max(worst[key], lhs - rhs)
                        tot[key][0] += lhs
                        tot[key][1] += rhs
                    ntests += 1
    return {"tests": ntests, "sides": sides, "levels": levels, "bump M": Mb,
            "max (LHS - RHS)": worst, "sum LHS / sum RHS": {k: tot[k][0] / tot[k][1] for k in tot}}


def main():
    seed = int(sys.argv[1]) if len(sys.argv) > 1 else 20261222
    quick = len(sys.argv) > 2 and sys.argv[2] == "quick"
    rng = np.random.default_rng(seed)
    t0 = time.time()
    out = {"seed": seed}
    out["A"] = experiment_A(Ls=[8.0, 16.0, 32.0], ws=[0.5, 1, 2, 3, 4, 5, 6], wps=[1, 2, 4, 6])
    print("A done", round(time.time() - t0, 1), flush=True)
    out["B"] = experiment_B(rng, Ms=[0, 2, 4, 6, 8, 10, 12], levels=[0.0, 1.0], nsamp=4 if quick else 150)
    print("B done", round(time.time() - t0, 1), flush=True)
    out["C"] = experiment_C(rng, Rs=[5.0, 10.0, 20.0, 30.0], nvar=30 if quick else 4000, R_drop=30.0, L=24.0,
                            Ms=[3.0, 6.0, 9.0], ndrop=10 if quick else 1500, levels=[0.0, 0.5])
    print("C done", round(time.time() - t0, 1), flush=True)
    out["C1 (q1, cross-check of code_A experiment 1 at R = 20)"] = variance_table(
        rng, qhat1, [20.0], 30 if quick else 3000, [0.0, 1.0], 0.2)
    out["D"] = experiment_D(rng, ntrial=2 if quick else 100, sides=[3.0, 6.0, 10.0], levels=[0.0, 1.0], Mb=6.0)
    out["seconds"] = round(time.time() - t0, 1)
    fn = "audit_numerics_results_quick.json" if quick else "audit_numerics_results.json"
    with open(fn, "w") as fh:
        json.dump(out, fh, indent=1, default=float)
    print(json.dumps(out, indent=1, default=float))


if __name__ == "__main__":
    main()
