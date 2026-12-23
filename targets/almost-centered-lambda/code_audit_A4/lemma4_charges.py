# Curated by Paata Ivanisvili
# Attack on Lemma 4 / (6.1) with SUPERHARMONIC functions: F = harmonic polynomial + sum c_j (-log|y-y_j|), c_j >= 0, in the plane.
# S^2 = sup (avg_{K_1}F - avg_{K_0}F)^2 / Var_{K_1}(F) over this cone, K_1 = v+K, K_0 = (1-lam)K, ||v||_K = lam.
# Charges are put where a failure would be expected: next to the contact point of K_0 and K_1, next to the boundary at distances
# lam/4 ... 4 lam on both sides, and in the interior.  Lemma 4 predicts S^2 <= C lam^2 for a C^3 body.
# Body: x^4+y^4 <= 1 (smooth, curvature zero at the four axis points).  Comparison: the square (max-norm), prediction <= C lam^2 log.
# Self-check of the quadrature: the averages of -log|y-p| over a disc are known exactly.
import numpy as np
from scipy.optimize import nnls

NT, LEV, M = 1440, 9, 5
gx, gw = np.polynomial.legendre.leggauss(M)


def radius(th, q):
    c, s = np.abs(np.cos(th)), np.abs(np.sin(th))
    return 1 / np.maximum(c, s) if q == np.inf else (c ** q + s ** q) ** (-1.0 / q)


def grid(centre, rho, q):                             # polar grid of centre + rho*K, graded towards the boundary
    th = 2 * np.pi * (np.arange(NT) + 0.5) / NT
    br = np.unique(np.concatenate([[0], 2.0 ** np.arange(-LEV, -2.0), np.arange(3, 25) / 24]))
    u = np.concatenate([(a + b) / 2 + (b - a) / 2 * gx for a, b in zip(br[:-1], br[1:])])
    wu = np.concatenate([(b - a) / 2 * gw for a, b in zip(br[:-1], br[1:])])
    R = rho * radius(th, q)
    r = R[:, None] * (1 - u)[None, :]
    z = centre + r * np.exp(1j * th)[:, None]
    w = r * R[:, None] * wu[None, :]
    return z.ravel(), (w / w.sum()).ravel()


def S2(lam, vdir, q, npol=24):
    v = np.array(vdir, float)
    nv = np.max(np.abs(v)) if q == np.inf else (np.abs(v) ** q).sum() ** (1 / q)
    v = lam * v / nv
    c = complex(*v)
    z1, w1 = grid(c, 1.0, q)
    z0, w0 = grid(0.0, 1 - lam, q)
    phi_c = np.angle(-c)                              # the contact point of K_0 and K_1 is in direction -v
    ch = []
    angs = np.concatenate([phi_c + lam ** 0.5 * np.linspace(-3, 3, 13), 2 * np.pi * np.arange(24) / 24 + 0.01])
    for t in angs:
        for d in (0.25, 0.5, 1, 2, 4):
            for sg in (1, -1):
                ch.append(c + (radius(t, q) - sg * d * lam) * np.exp(1j * t))
    ch += [c + 0.8 * radius(t, q) * np.exp(1j * t) for t in 2 * np.pi * np.arange(12) / 12] + [c + 1e-3]
    ch = np.array(ch)

    def feats(z):
        P = [((z - c) / 1.2) ** k for k in range(1, npol + 1)]
        L = [-np.log(np.abs(z - y) + 1e-300) for y in ch]
        return np.vstack([np.real(P), np.imag(P), np.array(L)])
    A1, A0 = feats(z1), feats(z0)
    m1 = A1 @ w1
    ell = m1 - A0 @ w0
    U = (A1 - m1[:, None]) * np.sqrt(w1)
    n = np.sqrt((U ** 2).sum(1))
    U, ell = U / n[:, None], ell / n
    # The harmonic part is unconstrained: eliminate it exactly (Schur complement), then solve for the charges by active sets.
    # So the superharmonic value is >= the harmonic one by construction.
    G = U @ U.T
    h, k = slice(0, 2 * npol), slice(2 * npol, None)
    Gh = G[h, h] + 1e-12 * np.eye(2 * npol)
    har = ell[h] @ np.linalg.solve(Gh, ell[h])
    lr = ell[k] - G[k, h] @ np.linalg.solve(Gh, ell[h])
    Gr = G[k, k] - G[k, h] @ np.linalg.solve(Gh, G[h, k])
    Gr = (Gr + Gr.T) / 2 + 1e-9 * np.eye(len(ch))
    C = np.linalg.cholesky(Gr).T
    a, _ = nnls(C, np.linalg.solve(C.T, lr), maxiter=20000)
    gain = 2 * lr @ a - a @ Gr @ a                    # = max over c >= 0
    kkt = np.max(lr - Gr @ a) / max(np.abs(lr).max(), 1e-300)   # must be <= ~0 at the optimum
    return har, har + gain, int((a > 0).sum()), kkt


# quadrature self-check on the disc
z, w = grid(0.0, 1.0, 2)
for p in (0.3, 0.97, 1.03, 2.0):
    exact = (1 - p * p) / 2 if p < 1 else -np.log(p)
    print("disc check: avg of -log|y-%.2f| = %.6f, exact %.6f" % (p, -(np.log(np.abs(z - p)) @ w), exact))
for q, nm in ((4, "x^4+y^4<=1"), (np.inf, "square")):
    for vd in ((1, 0), (1, 1)):
        out = []
        for lam in (0.1, 0.05, 0.025, 0.0125):
            h, s, k, kkt = S2(lam, vd, q)
            out.append("lam=%.4f: %.2f / %.2f (%d charges, kkt %.0e)" % (lam, h / lam ** 2, s / lam ** 2, k, kkt))
        print("%-11s v~%s  S^2/lam^2 harmonic / superharmonic:  " % (nm, vd) + ";  ".join(out), flush=True)
