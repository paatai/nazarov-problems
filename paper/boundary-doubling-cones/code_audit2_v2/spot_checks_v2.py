#!/usr/bin/env python3
"""Paper audit 2 (version 2): independent numerical spot checks of the new estimates of section 9.

D1  Lemma 9.7: |E_F(Y')| <= C beta |Y'| for perturbed nonconvex cones Theta(T), d = 3 and d = 4,
    with perturbations that have structure at every scale near the vertex (log-periodic) as well as
    smooth and piecewise linear ones; radii |Y'| from 1e-7 to 10.  Also Lip F <= Lambda (Lemma 9.6)
    and the orientation Theta(T) = {Y_d > F(Y')}.
D2  The identity E_F = (-grad F, 1) . w(y') and a finite-difference check of E_F.
D3  Lemma 9.3 / proof of Theorem E: star-shapedness of {y in B(a rho e_d, sigma) : y_d > F(y')} about
    a rho e_d, for a slightly above a_theta and sigma slightly below a rho / theta, for these F.
D4  Lemma 9.11 (nearest point) by brute force.
D5  Corollary G.4: modulus omega_rho on closed sectors, edge and face estimates of E_{g_q}.
D6  Closed forms E_f = r^2 vartheta' psi' (Corollary G.2) and E_g = beta r psi'(theta - beta log r)
    (Remark 10.1) by finite differences.
Standard numpy only; single thread.
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np

rng = np.random.default_rng(20261209)
OUT = []


def out(s=""):
    print(s)
    OUT.append(s)


def nrm(x):
    return np.linalg.norm(x, axis=-1)


# ---------------------------------------------------------------- cone profiles g (homogeneous)
def make_g(kind, n, rng):
    if kind == "smooth":
        K = 4
        c0 = rng.uniform(-1.0, 1.0)
        V = rng.normal(size=(K, n))
        V *= (rng.uniform(0.5, 3.0, size=K) / nrm(V))[:, None]
        amp = rng.normal(size=K) * 0.8
        ph = rng.uniform(0, 2 * np.pi, size=K)

        def g(y):
            r = nrm(y)
            om = y / r[..., None]
            return r * (c0 + np.sin(om @ V.T + ph) @ amp)

        def dg(y):
            r = nrm(y)
            om = y / r[..., None]
            P = c0 + np.sin(om @ V.T + ph) @ amp
            gp = (np.cos(om @ V.T + ph) * amp) @ V
            return P[..., None] * om + gp - np.sum(gp * om, axis=-1)[..., None] * om

    elif kind == "pl":  # nonconvex piecewise linear: max of two mins (reentrant edges)
        Ls = rng.normal(size=(4, n)) * 1.5

        def g(y):
            v = y @ Ls.T
            return np.maximum(np.minimum(v[..., 0], v[..., 1]), np.minimum(v[..., 2], v[..., 3]))

        def dg(y):
            v = y @ Ls.T
            m1 = np.where((v[..., 0] <= v[..., 1])[..., None], Ls[0], Ls[1])
            m2 = np.where((v[..., 2] <= v[..., 3])[..., None], Ls[2], Ls[3])
            a = np.minimum(v[..., 0], v[..., 1]) >= np.minimum(v[..., 2], v[..., 3])
            return np.where(a[..., None], m1, m2)

    elif kind == "anticone":  # complement of a convex circular cone, g = -k|y'| + small tilt
        k = rng.uniform(0.5, 8.0)
        tilt = rng.normal(size=n) * 0.3

        def g(y):
            return -k * nrm(y) + y @ tilt

        def dg(y):
            return -k * y / nrm(y)[..., None] + tilt

    elif kind == "edge":  # reentrant edge g = -k|y_1| + small linear part
        k = rng.uniform(0.5, 8.0)
        lin = rng.normal(size=n) * 0.3

        def g(y):
            return -k * np.abs(y[..., 0]) + y @ lin

        def dg(y):
            e = np.zeros(n)
            e[0] = 1.0
            return -k * np.sign(y[..., 0])[..., None] * e + lin
    else:
        raise ValueError(kind)
    S = rng.normal(size=(200000, n))
    S /= nrm(S)[:, None]
    L = float(nrm(dg(S)).max())
    # nonconvexity witness: midpoint inequality violated somewhere
    A_ = rng.normal(size=(20000, n))
    B_ = rng.normal(size=(20000, n))
    nonconvex = bool(np.any(g((A_ + B_) / 2) > (g(A_) + g(B_)) / 2 + 1e-12))
    return g, dg, L, nonconvex


# ---------------------------------------------------------------- perturbations phi, Lip phi <= beta
def make_phi(kind, d, beta, rng):
    parts = []
    if kind in ("fourier", "mixed"):
        M = 6
        U = rng.normal(size=(M, d))
        U /= nrm(U)[:, None]
        W = rng.normal(size=(M, d))
        W *= (np.exp(rng.uniform(0, np.log(1000.0), size=M)) / nrm(W))[:, None]
        al = rng.normal(size=M)
        al *= 1.0 / np.sum(np.abs(al) * nrm(W))
        c = rng.uniform(0, 2 * np.pi, size=M)

        def p1(Y):
            return ((np.sin(Y @ W.T + c) - np.sin(c)) * al) @ U

        def d1(Y):
            co = np.cos(Y @ W.T + c) * al  # (..., M)
            return np.einsum("...m,mi,mj->...ij", co, U, W)

        parts.append((p1, d1))
    if kind in ("logper", "mixed"):
        Q, _ = np.linalg.qr(rng.normal(size=(d, d)))
        e1, e2 = Q[:, 0], Q[:, 1]
        k1 = rng.uniform(1.0, 6.0)
        kap = 0.5 / (1.0 + k1)
        k2 = rng.uniform(1.0, 6.0)
        b2 = 0.5 / np.sqrt(1.0 + k2 ** 2)
        u2 = Q[:, 2 % d]
        c2 = rng.uniform(0, 2 * np.pi)
        Jm = np.outer(e2, e1) - np.outer(e1, e2)
        Pm = np.outer(e1, e1) + np.outer(e2, e2)

        def rot(ang):  # rotation by ang in the plane (e1, e2), as (..., d, d)
            ca, sa = np.cos(ang)[..., None, None], np.sin(ang)[..., None, None]
            return np.eye(d) + (ca - 1) * Pm + sa * Jm

        def p2(Y):
            r = nrm(Y)
            s = np.log(r)
            ang = kap * np.sin(k1 * s)
            R = rot(ang)
            v = np.einsum("...ij,...j->...i", R, Y) - Y
            return v + (b2 * r * np.sin(k2 * s + c2))[..., None] * u2

        def d2(Y):
            r = nrm(Y)
            s = np.log(r)
            ang = kap * np.sin(k1 * s)
            dang = kap * k1 * np.cos(k1 * s)
            R = rot(ang)
            RJ = np.einsum("...ij,jk->...ik", R, Jm)
            RJY = np.einsum("...ij,...j->...i", RJ, Y)
            D = R - np.eye(d) + (dang / r ** 2)[..., None, None] * np.einsum("...i,...j->...ij", RJY, Y)
            fac = b2 * (np.sin(k2 * s + c2) + k2 * np.cos(k2 * s + c2)) / r
            return D + fac[..., None, None] * np.einsum("i,...j->...ij", u2, Y)

        parts.append((p2, d2))
    if kind in ("zigzag", "mixed"):
        M3 = 5
        U3 = rng.normal(size=(M3, d))
        U3 /= nrm(U3)[:, None]
        Nn = rng.normal(size=(M3, d))
        Nn /= nrm(Nn)[:, None]
        cc = rng.uniform(-0.3, 0.3, size=M3)
        cc[:2] = 0.0  # kinks through the vertex
        al3 = rng.normal(size=M3)
        al3 /= np.sum(np.abs(al3))

        def p3(Y):
            return ((np.abs(Y @ Nn.T - cc) - np.abs(cc)) * al3) @ U3

        def d3(Y):
            sg = np.sign(Y @ Nn.T - cc) * al3
            return np.einsum("...m,mi,mj->...ij", sg, U3, Nn)

        parts.append((p3, d3))
    w = beta / len(parts)

    def phi(Y):
        return w * sum(p(Y) for p, _ in parts)

    def dphi(Y):
        return w * sum(dd(Y) for _, dd in parts)

    return phi, dphi


# ---------------------------------------------------------------- F = B o A^{-1} and its gradient
def solve_F(Yp, g, dg, phi, dphi, n):
    y = Yp.copy()
    for _ in range(400):
        G = np.concatenate([y, g(y)[..., None]], axis=-1)
        y_new = Yp - phi(G)[..., :n]
        ch = np.max(nrm(y_new - y) / np.maximum(nrm(Yp), 1e-300))
        y = y_new
        if ch < 1e-15:
            break
    G = np.concatenate([y, g(y)[..., None]], axis=-1)
    ph = phi(G)
    F = G[..., n] + ph[..., n]
    DG = np.concatenate([np.broadcast_to(np.eye(n), y.shape[:-1] + (n, n)), dg(y)[..., None, :]], axis=-2)
    DphG = np.einsum("...ij,...jk->...ik", dphi(G), DG)  # (..., d, n)
    DA = np.eye(n) + DphG[..., :n, :]
    gB = dg(y) + DphG[..., n, :]
    gF = np.linalg.solve(np.swapaxes(DA, -1, -2), gB[..., None])[..., 0]
    w = ph - np.einsum("...ij,...j->...i", DphG, y)
    return y, F, gF, w


def sample_Y(N, n, rmin, rmax, rng):
    D = rng.normal(size=(N, n))
    D /= nrm(D)[:, None]
    r = np.exp(rng.uniform(np.log(rmin), np.log(rmax), size=N))
    return D * r[:, None]


# ================================================================ D1, D2
out("D1/D2  Lemma 9.6-9.7 on random perturbed nonconvex cones")
out("columns: d gkind phikind L beta1 | C(L,beta) Cbound=8320/3969(1+L^2) if beta1<=1/64 | "
    "max|E_F|/(beta|Y'|) all radii, on |Y'|<1e-5 | max ratio/C | max|gradF|/Lambda | orient.fails | "
    "identity err | FD err")
worst_over_C = 0.0
worst_over_Cb = 0.0
n_cases = 0
fails = 0
for d in (3, 4):
    n = d - 1
    for gkind in ("smooth", "pl", "anticone", "edge"):
        for rep in range(2):
            g, dg, L, ncvx = make_g(gkind, n, rng)
            for phikind in ("fourier", "logper", "zigzag", "mixed"):
                for b1 in (None, 1.0 / 64, 0.2, 0.5):
                    if b1 is None:
                        beta = 1.0 / (68 * (1 + L * L))  # Theorem F threshold beta_0(L)
                    else:
                        beta = b1 / np.sqrt(1 + L * L)
                    beta1 = beta * np.sqrt(1 + L * L)
                    Lam = (L + beta1) / (1 - beta1)
                    if not (beta1 < 1 and beta * (1 + Lam) < 1):
                        continue
                    C = 2 * np.sqrt(1 + L * L) * np.sqrt(1 + Lam * Lam) / (1 - beta1)
                    Cb = 8320 / 3969 * (1 + L * L) if beta1 <= 1 / 64 + 1e-15 else np.nan
                    phi, dphi = make_phi(phikind, d, beta, rng)
                    Yp = sample_Y(6000, n, 1e-7, 10.0, rng)
                    y, F, gF, w = solve_F(Yp, g, dg, phi, dphi, n)
                    EF = F - np.sum(Yp * gF, axis=-1)
                    ratio = np.abs(EF) / (beta * nrm(Yp))
                    small = nrm(Yp) < 1e-5
                    ident = np.max(np.abs(EF - (np.sum(-gF * w[..., :n], axis=-1) + w[..., n])) / (beta * nrm(Yp)))
                    lipr = np.max(nrm(gF)) / Lam
                    # orientation: Theta(y', g(y') + s) above/below graph of F according to sign(s)
                    yy = sample_Y(500, n, 1e-6, 5.0, rng)
                    s = rng.uniform(0.01, 1.0, size=500) * nrm(yy) * np.where(rng.random(500) < 0.5, -1, 1)
                    P = np.concatenate([yy, (g(yy) + s)[:, None]], axis=-1)
                    Th = P + phi(P)
                    _, Fth, _, _ = solve_F(Th[:, :n], g, dg, phi, dphi, n)
                    orient_fail = int(np.sum(np.sign(Th[:, n] - Fth) != np.sign(s)))
                    fd = np.nan
                    if gkind == "smooth" and phikind in ("fourier", "logper"):
                        Ys = Yp[:300]
                        h = 1e-5 * nrm(Ys)
                        gfd = np.zeros_like(Ys)
                        for i in range(n):
                            e = np.zeros(n)
                            e[i] = 1.0
                            _, Fp, _, _ = solve_F(Ys + h[:, None] * e, g, dg, phi, dphi, n)
                            _, Fm, _, _ = solve_F(Ys - h[:, None] * e, g, dg, phi, dphi, n)
                            gfd[:, i] = (Fp - Fm) / (2 * h)
                        Efd = F[:300] - np.sum(Ys * gfd, axis=-1)
                        fd = float(np.median(np.abs(Efd - EF[:300]) / (beta * nrm(Ys))))
                    mr = float(ratio.max())
                    mrs = float(ratio[small].max()) if small.any() else np.nan
                    worst_over_C = max(worst_over_C, mr / C)
                    if b1 is None or b1 == 1.0 / 64:
                        worst_over_Cb = max(worst_over_Cb, mr / Cb)
                    bad = (mr > C * (1 + 1e-9)) or (lipr > 1 + 1e-9) or orient_fail > 0 or ident > 1e-6
                    fails += int(bad)
                    n_cases += 1
                    out(f"{d} {gkind:8s} {phikind:7s} L={L:6.3f} b1={beta1:.4f} | C={C:9.3f} Cb={Cb:9.3f} | "
                        f"{mr:8.4f} {mrs:8.4f} | {mr / C:.4f} | {lipr:.4f} | {orient_fail} | {ident:.1e} | "
                        f"{fd:.1e} {'nonconvex' if ncvx else 'convex'}{'  FAIL' if bad else ''}")
out(f"D1 summary: {n_cases} cases, failures {fails}; max over cases of max ratio / C = {worst_over_C:.4f}; "
    f"max ratio / (8320/3969)(1+L^2) for beta1 <= 1/64: {worst_over_Cb:.4f}")
out("(FD err = median |E_F(finite differences) - E_F(chain rule)| / (beta|Y'|), smooth cases only)")
out()

# ================================================================ D3  star-shapedness about the shifted centre
out("D3  star-shapedness of {y in B(a rho e_d, sigma): y_d > F(y')} about a rho e_d (Lemma 9.3)")
viol_total = 0
for d in (3, 4):
    n = d - 1
    for gkind in ("smooth", "pl", "anticone", "edge"):
        g, dg, L, _ = make_g(gkind, n, rng)
        for phikind in ("logper", "mixed"):
            beta = 1.0 / (68 * (1 + L * L))
            phi, dphi = make_phi(phikind, d, beta, rng)
            Yp = sample_Y(4000, n, 1e-7, 10.0, rng)
            _, F, gF, _ = solve_F(Yp, g, dg, phi, dphi, n)
            EF = F - np.sum(Yp * gF, axis=-1)
            th_obs = float(np.max(EF / nrm(Yp)))
            for label, th in (("proven", 8320 / 3969 * (1 + L * L) * beta), ("observed x1.1", 1.1 * max(th_obs, 1e-6))):
                if th >= 1:
                    continue
                a = 1.001 * 4 * th / (1 + th)
                for rho in (1.0, 1e-3, 1e-6):
                    sig = 0.9999 * a * rho / th
                    sig = min(sig, 3.999 * rho)
                    c = a * rho
                    N = 600
                    yp = rng.normal(size=(N, n))
                    yp /= nrm(yp)[:, None]
                    yp *= (sig * rng.random(N) ** (1.0 / n))[:, None]
                    _, Fy, _, _ = solve_F(yp, g, dg, phi, dphi, n)
                    hh = np.sqrt(np.maximum(sig ** 2 - nrm(yp) ** 2, 0))
                    lo = np.maximum(Fy, c - hh)
                    hi = c + hh
                    ok = hi > lo
                    yp, lo, hi = yp[ok], lo[ok], hi[ok]
                    yd = lo + (hi - lo) * rng.random(len(lo)) ** 3  # bias towards the graph
                    ts = np.linspace(0.004, 1.0, 250)
                    Z = np.concatenate([yp, yd[:, None]], axis=-1)
                    x1 = np.zeros(d)
                    x1[-1] = c
                    P = x1 + ts[None, :, None] * (Z[:, None, :] - x1)
                    Pf = P.reshape(-1, d)
                    _, FP, _, _ = solve_F(Pf[:, :n], g, dg, phi, dphi, n)
                    marg = (Pf[:, n] - FP) / rho
                    v = int(np.sum(marg < -1e-12))
                    viol_total += v
                    out(f"{d} {gkind:8s} {phikind:7s} L={L:6.3f} theta({label})={th:.4f} a={a:.4f} rho={rho:.0e} "
                        f"sigma/rho={sig / rho:.4f} (4-a)={4 - a:.4f} pts={len(Pf)} min margin/rho={marg.min():.2e} "
                        f"violations={v}")
out(f"D3 summary: total violations {viol_total}")
out()

# ================================================================ D4  Lemma 9.11
out("D4  Lemma 9.11: dist((w',f(w')), Sigma) <= sqrt(1+L^2) dist(w', P), brute force in d-1 = 2")
worst = 0.0
for rep in range(40):
    k = rng.integers(1, 4)
    sectors = []
    for _ in range(k):
        a0 = rng.uniform(0, 2 * np.pi)
        wdt = rng.uniform(0, np.pi * 0.95) if rng.random() < 0.8 else 0.0  # some rays
        sectors.append((a0, wdt))
    Lf = rng.uniform(0.2, 5.0)
    V = rng.normal(size=(5, 2))
    V *= (np.exp(rng.uniform(0, np.log(20), size=5)) / nrm(V))[:, None]
    al = rng.normal(size=5)
    al *= Lf / np.sum(np.abs(al) * nrm(V))
    cph = rng.uniform(0, 2 * np.pi, size=5)
    f = lambda x: (np.sin(x @ V.T + cph) * al).sum(-1)
    rho = 1.0
    # dense sample of Sigma
    pts = []
    for a0, wdt in sectors:
        rr = np.linspace(0, rho, 500)
        aa = np.linspace(a0, a0 + wdt, max(2, int(500 * wdt / np.pi)))
        R_, A_ = np.meshgrid(rr, aa)
        pts.append(np.stack([R_ * np.cos(A_), R_ * np.sin(A_)], -1).reshape(-1, 2))
    S2 = np.concatenate(pts)
    Sig = np.concatenate([S2, f(S2)[:, None]], -1)
    W = rng.normal(size=(200, 2))
    W *= (rho * np.sqrt(rng.random(200)) / nrm(W))[:, None]

    def distP(x):
        best = np.full(len(x), np.inf)
        for a0, wdt in sectors:
            ang = np.mod(np.arctan2(x[:, 1], x[:, 0]) - a0, 2 * np.pi)
            inside = ang <= wdt
            dd = np.full(len(x), np.inf)
            dd[inside] = 0
            for b in (a0, a0 + wdt):
                e = np.array([np.cos(b), np.sin(b)])
                pr = np.maximum(x @ e, 0)[:, None] * e
                dd = np.minimum(dd, nrm(x - pr))
            best = np.minimum(best, dd)
        return best

    dP = distP(W)
    pw = np.concatenate([W, f(W)[:, None]], -1)
    dS = np.array([nrm(Sig - p).min() for p in pw])
    grid_err = (1 + Lf) * rho * np.pi / 500 * 2
    ratio = (dS - grid_err) / np.maximum(np.sqrt(1 + Lf * Lf) * dP, 1e-300)
    worst = max(worst, float(np.max(ratio[dP > 1e-3])))
out(f"D4: max over 40 configurations x 200 points of (brute-force dist - grid error)/(sqrt(1+L^2) dist(w',P)) "
    f"= {worst:.4f} (must be <= 1)")
out()

# ================================================================ D5  Corollary G.4
out("D5  Corollary G.4: omega_rho on closed sectors; edge estimate |E_{g_q}| <= 2 omega_rho(4t)|w'|; "
    "face estimate |E_{g_q}| <= omega_rho(4t)|w'|")


def make_psi(k, rng):
    th = np.sort(rng.uniform(0, 2 * np.pi, size=k))
    while k > 1 and np.min(np.diff(np.append(th, th[0] + 2 * np.pi))) < 0.15:
        th = np.sort(rng.uniform(0, 2 * np.pi, size=k))
    th = np.append(th, th[0] + 2 * np.pi)
    Vv = rng.uniform(-1.5, 1.5, size=k)
    Vv = np.append(Vv, Vv[0])
    gam = rng.uniform(-2, 2, size=k)

    def seg(alpha):
        a = np.mod(alpha - th[0], 2 * np.pi) + th[0]
        i = np.clip(np.searchsorted(th, a, side="right") - 1, 0, k - 1)
        return a, i

    def psi(alpha):
        a, i = seg(alpha)
        l = th[i + 1] - th[i]
        s = (a - th[i]) / l
        return Vv[i] + (Vv[i + 1] - Vv[i]) * s + gam[i] * s * (1 - s) * l * l

    def dpsi_on(alpha, i):  # derivative of the i-th piece (also at endpoints)
        l = th[i + 1] - th[i]
        mid = 0.5 * (th[i] + th[i + 1])
        a = mid + np.mod(alpha - mid + np.pi, 2 * np.pi) - np.pi
        s = (a - th[i]) / l
        return (Vv[i + 1] - Vv[i]) / l + gam[i] * l * (1 - 2 * s)

    M2 = float(np.max(2 * np.abs(gam)))
    return th, psi, dpsi_on, seg, M2


worst_mod = 0.0
worst_edge = 0.0
worst_face = 0.0
for rep in range(30):
    k = int(rng.integers(1, 7))
    th, psi, dpsi_on, seg, M2 = make_psi(k, rng)
    al_grid = np.linspace(0, 2 * np.pi, 20001)
    psi_inf = float(np.max(np.abs(psi(al_grid))))
    _, ii = seg(al_grid)
    dpsi_inf = float(np.max(np.abs(dpsi_on(al_grid, ii))))
    Cpsi = np.pi * (psi_inf + 2 * dpsi_inf)
    om0 = lambda u: M2 * u
    omr = lambda dlt, vr: Cpsi * dlt / vr + om0(np.pi * dlt / vr)
    Lg = float(np.max(np.sqrt(psi(al_grid) ** 2 + dpsi_on(al_grid, ii) ** 2)))
    alstar = float(np.min(np.diff(th)))
    cD = 0.5 * np.sin(min(np.pi / 2, alstar))

    def grad_on(y, i):
        r = nrm(y)
        a = np.arctan2(y[:, 1], y[:, 0])
        er = np.stack([np.cos(a), np.sin(a)], -1)
        et = np.stack([-np.sin(a), np.cos(a)], -1)
        return psi(a)[:, None] * er + dpsi_on(a, i)[:, None] * et

    def g(y):
        return nrm(y) * psi(np.arctan2(y[:, 1], y[:, 0]))

    # modulus on a closed sector
    for i in range(k):
        vr = rng.uniform(0.01, 1.0)
        N = 4000
        a1 = rng.uniform(th[i], th[i + 1], N)
        a2 = np.clip(a1 + rng.uniform(-np.pi / 2, np.pi / 2, N), th[i] + 1e-9, th[i + 1] - 1e-9)
        r1 = vr / 2 + rng.exponential(vr, N)
        r2 = vr / 2 + rng.exponential(vr, N)
        y1 = np.stack([r1 * np.cos(a1), r1 * np.sin(a1)], -1)
        y2 = np.stack([r2 * np.cos(a2), r2 * np.sin(a2)], -1)
        lhs = nrm(grad_on(y1, np.full(N, i)) - grad_on(y2, np.full(N, i)))
        rhs = omr(nrm(y1 - y2), vr)
        m = rhs > 0
        worst_mod = max(worst_mod, float(np.max(lhs[m] / rhs[m])))
    # edge estimate at q' on the ray theta_i, |q'| = vr, 4t <= c_Delta vr
    for i in range(k):
        vr = rng.uniform(0.01, 1.0)
        q = vr * np.array([np.cos(th[i]), np.sin(th[i])])
        t = cD * vr / 4 * rng.uniform(0.05, 1.0)
        N = 4000
        W = rng.normal(size=(N, 2))
        W *= (4 * t * np.sqrt(rng.random(N)) / nrm(W))[:, None]
        Y = q + W
        a = np.arctan2(Y[:, 1], Y[:, 0])
        _, idx = seg(a)
        gq = g(Y) - g(q[None, :])[0]
        Eg = gq - np.sum(W * grad_on(Y, idx), -1)
        worst_edge = max(worst_edge, float(np.max(np.abs(Eg) / (2 * omr(4 * t, vr) * nrm(W)))))
    # face estimate at q' off P with 4t <= dist(q', P)/2
    for i in range(k):
        vr = rng.uniform(0.01, 1.0)
        a0 = rng.uniform(th[i] + 0.02, th[i + 1] - 0.02)
        q = vr * np.array([np.cos(a0), np.sin(a0)])
        dist_rays = min(vr * np.sin(min(np.pi / 2, a0 - th[i])) if a0 - th[i] < np.pi / 2 else vr,
                        vr * np.sin(min(np.pi / 2, th[i + 1] - a0)) if th[i + 1] - a0 < np.pi / 2 else vr)
        t = dist_rays / 8 * rng.uniform(0.05, 1.0)
        N = 4000
        W = rng.normal(size=(N, 2))
        W *= (4 * t * np.sqrt(rng.random(N)) / nrm(W))[:, None]
        Y = q + W
        gq = g(Y) - g(q[None, :])[0]
        Eg = gq - np.sum(W * grad_on(Y, np.full(N, i)), -1)
        worst_face = max(worst_face, float(np.max(np.abs(Eg) / (omr(4 * t, vr) * nrm(W)))))
out(f"D5: max |grad g(y')-grad g(z')| / omega_rho(|y'-z'|) = {worst_mod:.4f} (<= 1); "
    f"max edge |E|/(2 omega_rho(4t)|w'|) = {worst_edge:.4f} (<= 1); "
    f"max face |E|/(omega_rho(4t)|w'|) = {worst_face:.4f} (<= 1)")
out()

# ================================================================ D6  closed forms of E
out("D6  closed forms of the Euler defect by finite differences")
K1 = rng.uniform(0.2, 1.0)
psi = lambda a: 0.7 * np.cos(2 * a) - 0.3 * np.sin(3 * a) + 0.2
dpsi = lambda a: -1.4 * np.sin(2 * a) - 0.9 * np.cos(3 * a)
vt = lambda r: K1 / (1 + np.log(1 / r) ** 2)  # Dini twist: r|vartheta'| ~ 2K1/log(1/r)^3
dvt = lambda r: K1 * 2 * np.log(1 / r) / (r * (1 + np.log(1 / r) ** 2) ** 2)


def f2(Y):
    r = nrm(Y)
    a = np.arctan2(Y[:, 1], Y[:, 0])
    return r * psi(a - vt(r))


Y = sample_Y(2000, 2, 1e-6, 0.5, rng)
h = 1e-6 * nrm(Y)
gr = np.zeros_like(Y)
for i in range(2):
    e = np.zeros(2)
    e[i] = 1
    gr[:, i] = (f2(Y + h[:, None] * e) - f2(Y - h[:, None] * e)) / (2 * h)
r = nrm(Y)
a = np.arctan2(Y[:, 1], Y[:, 0])
E_fd = f2(Y) - np.sum(Y * gr, -1)
E_cf = r ** 2 * dvt(r) * dpsi(a - vt(r))
out(f"D6a  G.2: max |E_fd - r^2 vartheta' psi'| / r = {np.max(np.abs(E_fd - E_cf) / r):.2e}")
bet = 0.37
g3 = lambda Y: nrm(Y) * psi(np.arctan2(Y[:, 1], Y[:, 0]) - bet * np.log(nrm(Y)))
gr = np.zeros_like(Y)
for i in range(2):
    e = np.zeros(2)
    e[i] = 1
    gr[:, i] = (g3(Y + h[:, None] * e) - g3(Y - h[:, None] * e)) / (2 * h)
E_fd = g3(Y) - np.sum(Y * gr, -1)
E_cf = bet * r * dpsi(a - bet * np.log(r))
out(f"D6b  Remark 10.1: max |E_fd - beta r psi'(theta - beta log r)| / r = {np.max(np.abs(E_fd - E_cf) / r):.2e}")

with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "spot_checks_v2_output.txt"), "w") as fh:
    fh.write("\n".join(OUT) + "\n")
