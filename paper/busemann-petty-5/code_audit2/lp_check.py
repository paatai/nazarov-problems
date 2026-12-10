"""Independent check of the values Psi(IK)/Psi(B) for the l_p-balls in R^3 quoted in Section 5.4 of revision 1.

Method (no hull, no grid maximum):
  A_K(xi) = (1/2) int over the great circle xi^perp of rho_K^2, periodic trapezoid rule with M points;
  vol(IK) = (1/3) int_{S^2} A_K^3 and vol((IK)^o) = (1/3) int_{S^2} h_IK^{-3}, both by a Gauss-Legendre product rule
  in (z, phi) on the positive octant (the bodies are symmetric under coordinate reflections);
  h_IK(u) = max_xi A_K(xi) <xi, u>, found from the best point of a candidate grid and then refined by a pattern search
  with Newton steps in the tangent plane, and evaluated at the maximizer with the finer M.
Psi(K) is the closed form vol(B_p) vol(B_q), 1/p + 1/q = 1.  Control: the ellipsoid with semi-axes (1, 1.3, 0.7),
for which IK is an ellipsoid and Psi(IK)/Psi(B) = 1.
Run: python3 lp_check.py  ->  lp_check.txt  (20 independent tasks on a process pool; LP_PROCS sets its size, default 8)
"""
import os
import numpy as np
from math import gamma, pi

HERE = os.path.dirname(os.path.abspath(__file__))
PSI_B = (4 * pi / 3) ** 2
out = []


def say(s=""):
    print(s, flush=True)
    out.append(s)


def rho2_lp(p):
    return lambda P: np.sum(np.abs(P) ** p, axis=-1) ** (-2.0 / p)


def rho2_ell(ax):
    ax = np.asarray(ax, float)
    return lambda P: 1.0 / np.sum((P / ax) ** 2, axis=-1)


def frame(X):
    h = np.where(np.abs(X[..., :1]) < 0.9, np.array([1.0, 0.0, 0.0]), np.array([0.0, 1.0, 0.0]))
    a = np.cross(X, h)
    a /= np.linalg.norm(a, axis=-1, keepdims=True)
    return a, np.cross(X, a)


def section_area(X, rho2, M, chunk=256):
    t = 2 * pi * np.arange(M) / M
    c, s = np.cos(t), np.sin(t)
    X = np.asarray(X, float)
    shape = X.shape[:-1]
    X = X.reshape(-1, 3)
    res = np.empty(len(X))
    for i in range(0, len(X), chunk):
        a, b = frame(X[i:i + chunk])
        P = a[:, None, :] * c[None, :, None] + b[:, None, :] * s[None, :, None]
        res[i:i + chunk] = 0.5 * (2 * pi / M) * rho2(P).sum(-1)
    return res.reshape(shape)


def octant(n):
    x, w = np.polynomial.legendre.leggauss(n)
    z, wz = 0.5 * (x + 1), 0.5 * w
    f, wf = (pi / 4) * (x + 1), (pi / 4) * w
    Z, F = np.meshgrid(z, f, indexing="ij")
    s = np.sqrt(1 - Z ** 2)
    U = np.stack([s * np.cos(F), s * np.sin(F), Z], -1).reshape(-1, 3)
    return U, np.outer(wz, wf).reshape(-1)


def normalize(Y):
    return Y / np.linalg.norm(Y, axis=-1, keepdims=True)


def support_IK(U, rho2, Ms, Mf, ncand=80, tol=1e-7, maxit=80):
    C, _ = octant(ncand)
    C = np.concatenate([C, np.eye(3)])
    AC = section_area(C, rho2, Ms)
    X = np.empty_like(U)
    for i in range(0, len(U), 2000):
        X[i:i + 2000] = C[np.argmax(AC[None, :] * (U[i:i + 2000] @ C.T), axis=1)]
    st = np.full(len(U), 0.02)
    fX = section_area(X, rho2, Ms) * np.einsum("nd,nd->n", X, U)
    offs = np.array([(i, j) for i in (-1, 0, 1) for j in (-1, 0, 1) if (i, j) != (0, 0)], float)
    for _ in range(maxit):
        act = st > tol
        if not act.any():
            break
        idx = np.nonzero(act)[0]
        x, u, s = X[idx], U[idx], st[idx]
        a, b = frame(x)
        Y = normalize(x[:, None, :] + s[:, None, None] * (offs[None, :, 0:1] * a[:, None, :] + offs[None, :, 1:2] * b[:, None, :]))
        fY = section_area(Y, rho2, Ms) * np.einsum("nkd,nd->nk", Y, u)
        f0 = fX[idx]
        F = {tuple(o): fY[:, k] for k, o in enumerate(offs.astype(int))}
        g1 = (F[(1, 0)] - F[(-1, 0)]) / (2 * s)
        g2 = (F[(0, 1)] - F[(0, -1)]) / (2 * s)
        h11 = (F[(1, 0)] - 2 * f0 + F[(-1, 0)]) / s ** 2
        h22 = (F[(0, 1)] - 2 * f0 + F[(0, -1)]) / s ** 2
        h12 = (F[(1, 1)] - F[(1, -1)] - F[(-1, 1)] + F[(-1, -1)]) / (4 * s ** 2)
        det = h11 * h22 - h12 ** 2
        ok = (h11 < 0) & (det > 0)
        with np.errstate(divide="ignore", invalid="ignore"):
            d1 = np.where(ok, -(h22 * g1 - h12 * g2) / det, 0.0)
            d2 = np.where(ok, -(-h12 * g1 + h11 * g2) / det, 0.0)
        dn = np.hypot(d1, d2)
        sc = np.where(dn > 2 * s, 2 * s / np.maximum(dn, 1e-300), 1.0)
        d1, d2 = d1 * sc, d2 * sc
        Yn = normalize(x + d1[:, None] * a + d2[:, None] * b)
        fN = section_area(Yn, rho2, Ms) * np.einsum("nd,nd->n", Yn, u)
        kbest = np.argmax(fY, axis=1)
        fbest = fY[np.arange(len(idx)), kbest]
        useN = (fN >= fbest) & (fN > f0)
        useS = ~useN & (fbest > f0)
        newx = x.copy()
        newf = f0.copy()
        newx[useN], newf[useN] = Yn[useN], fN[useN]
        newx[useS], newf[useS] = Y[np.arange(len(idx)), kbest][useS], fbest[useS]
        snew = np.where(useN, np.maximum(np.minimum(dn, 2 * s), s / 4), np.where(useS, s, s / 4))
        X[idx], fX[idx], st[idx] = newx, newf, snew
    return section_area(X, rho2, Mf) * np.einsum("nd,nd->n", X, U)


def psi_IK(rho2, n, Ms, Mf):
    U, W = octant(n)
    A = section_area(U, rho2, Mf)
    volIK = 8 * (W * A ** 3).sum() / 3
    h = support_IK(U, rho2, Ms, Mf)
    volIKo = 8 * (W * h ** -3.0).sum() / 3
    return volIK * volIKo / PSI_B


def vol_lp(p):
    return (2 * gamma(1 + 1 / p)) ** 3 / gamma(1 + 3 / p)


LEVELS = [(32, 512, 1024), (48, 1024, 2048), (64, 1024, 4096), (96, 2048, 4096)]
BODIES = ["ellipsoid", 1.2, 1.5, 3.0, 6.0]
QUOTED = {1.2: 0.8908, 1.5: 0.9746, 3.0: 0.9774, 6.0: 0.9136}


def task(args):
    body, (n, Ms, Mf) = args
    rho2 = rho2_ell([1, 1.3, 0.7]) if body == "ellipsoid" else rho2_lp(body)
    return psi_IK(rho2, n, Ms, Mf)


if __name__ == "__main__":
    from multiprocessing import Pool
    jobs = [(b, lev) for b in BODIES for lev in LEVELS]
    jobs_by_cost = sorted(range(len(jobs)), key=lambda i: -jobs[i][1][0])
    with Pool(int(os.environ.get("LP_PROCS", "8"))) as pool:
        res = dict(zip(jobs_by_cost, pool.map(task, [jobs[i] for i in jobs_by_cost], chunksize=1)))
    val = {jobs[i]: res[i] for i in res}

    say("Psi(IK)/Psi(B) by sphere quadrature and maximized support function; levels (n Gauss nodes per octant side, M search, M final)")
    say("control: ellipsoid (1, 1.3, 0.7), exact value 1")
    for lev in LEVELS:
        say(f"  n={lev[0]:3d} Ms={lev[1]} Mf={lev[2]}: {val[('ellipsoid', lev)]:.9f}")
    for p in BODIES[1:]:
        q = p / (p - 1)
        psiK = vol_lp(p) * vol_lp(q) / PSI_B
        say(f"l_{p:g}: Psi(K)/Psi(B) = {psiK:.7f} (closed form)")
        vals = [val[(p, lev)] for lev in LEVELS]
        for lev, v in zip(LEVELS, vals):
            say(f"  n={lev[0]:3d} Ms={lev[1]} Mf={lev[2]}: Psi(IK)/Psi(B) = {v:.7f}   margin {v - psiK:.6f}")
        say(f"  quoted in revision 1: {QUOTED[p]:.4f}; last value rounds to {vals[-1]:.4f}; "
            f"change between the last two levels {abs(vals[-1] - vals[-2]):.1e}")

    open(os.path.join(HERE, "lp_check.txt"), "w").write("\n".join(out) + "\n")
