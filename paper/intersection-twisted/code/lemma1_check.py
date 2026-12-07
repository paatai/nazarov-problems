"""Numerical checks (evidence only) of Lemma 3.1, Lutwak's identity (Corollary 2.6) and the linear rule (Lemma 2.3)
in R^3 (Section 8.1 of the paper).

Test bodies: the ball, an ellipsoid, random exp-polynomials with odd terms, unions of off-centre balls,
a Hoelder-1/2 body and a body with three smooth bumps (all but the first two are neither ellipsoids nor origin-symmetric),
on a randomly rotated sphere grid; also an explicit check of the linear rule and of GL-invariance of beta.

Usage: python3 lemma1_check.py [fine|coarse]   (single-threaded; about 80 s for "fine").

  rho_{IK}(u) = (1/2) int_{S^2 cap u^perp} rho_K^2          (n = 3)
  Lemma 3.1:    |IK|^3 <= |K|^2 |I^2 K|,  i.e.  beta(K) <= beta(IK),  beta(K) = |IK| / |K|^2
  Cor. 2.6:     |IK| = V~_1(K, I^2 K) = (1/3) int rho_K^2 rho_{I^2 K}
  Lemma 2.3:    rho_{I(AK)}(u) = |det A| rho_{IK}(A^t u)   (rho extended (-1)-homogeneously)

Single-threaded numpy; nested great-circle quadrature (no interpolation).
"""
import os
import sys
import time

os.environ["OMP_NUM_THREADS"] = "1"
os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["MKL_NUM_THREADS"] = "1"
import numpy as np

RNG = np.random.default_rng(20261207)
BETA_BALL = 3 * np.pi ** 2 / 4


def random_rotation(rng):
    q, r = np.linalg.qr(rng.standard_normal((3, 3)))
    q = q * np.sign(np.diag(r))
    if np.linalg.det(q) < 0:
        q[:, 0] = -q[:, 0]
    return q


def sphere_grid(nz, nphi, rot):
    z, wz = np.polynomial.legendre.leggauss(nz)
    phi = 2 * np.pi * (np.arange(nphi) + 0.5) / nphi
    Z, P = np.meshgrid(z, phi, indexing="ij")
    s = np.sqrt(1 - Z ** 2)
    X = np.stack([s * np.cos(P), s * np.sin(P), Z], -1).reshape(-1, 3) @ rot.T
    W = (wz[:, None] * np.full(nphi, 2 * np.pi / nphi)[None, :]).reshape(-1)
    return X, W


def frames(U):
    a = np.where(np.abs(U[:, [2]]) < 0.8, np.array([[0.0, 0, 1]]), np.array([[1.0, 0, 0]]))
    e1 = np.cross(U, a)
    e1 /= np.linalg.norm(e1, axis=1, keepdims=True)
    e2 = np.cross(U, e1)
    return e1, e2


def circle_points(U, M, half=False):
    """Points of the great circles S^2 cap u^perp; half=True keeps a half circle (for even integrands)."""
    m = M // 2 if half else M
    t = 2 * np.pi * np.arange(m) / M
    e1, e2 = frames(U)
    return e1[:, None, :] * np.cos(t)[None, :, None] + e2[:, None, :] * np.sin(t)[None, :, None]


def make_I(rho, M, even_input=False, chunk=2048):
    """Return u -> rho_{IK}(u) for a radial function rho of K (vectorised, chunked)."""
    def rho_I(U):
        U = np.atleast_2d(U)
        out = np.empty(len(U))
        for i in range(0, len(U), chunk):
            P = circle_points(U[i:i + chunk], M, half=even_input)
            v = rho(P.reshape(-1, 3)).reshape(P.shape[0], P.shape[1]) ** 2
            s = v.sum(1) * (2 * np.pi / M)
            out[i:i + chunk] = 0.5 * (2 * s if even_input else s)
        return out
    return rho_I


def vol(rho_vals, W):
    return (rho_vals ** 3 * W).sum() / 3


# ----------------------------------------------------------------------------- test bodies
def exp_poly(deg, scale, rng):
    """rho = exp(sum_{|alpha| <= deg} c_alpha x^alpha) on S^2; odd monomials make it non-symmetric."""
    exps = [(a, b, c) for a in range(deg + 1) for b in range(deg + 1 - a) for c in range(deg + 1 - a - b)
            if 0 < a + b + c]
    coef = rng.standard_normal(len(exps)) * scale / np.sqrt(len(exps))

    def rho(P):
        x, y, z = P[:, 0], P[:, 1], P[:, 2]
        s = np.zeros(len(P))
        for (a, b, c), k in zip(exps, coef):
            s += k * x ** a * y ** b * z ** c
        return np.exp(s)
    return rho


def union_balls(k, rng):
    """Union of k balls B(c_j, R_j) with |c_j| < R_j (all contain 0): Lipschitz, non-convex, non-symmetric."""
    C = rng.standard_normal((k, 3)) * 0.6
    R = np.linalg.norm(C, axis=1) + 0.25 + 0.5 * rng.random(k)

    def rho(P):
        cp = P @ C.T
        return np.max(cp + np.sqrt(cp ** 2 + R[None, :] ** 2 - (C ** 2).sum(1)[None, :]), axis=1)
    return rho


def holder_body(rng):
    v = rng.standard_normal(3); v /= np.linalg.norm(v)
    w = rng.standard_normal(3); w /= np.linalg.norm(w)
    return lambda P: 1 + 0.5 * np.sqrt(np.abs(P @ v)) + 0.3 * (P @ w)


def spiky_body(rng):
    V = rng.standard_normal((3, 3)); V /= np.linalg.norm(V, axis=1, keepdims=True)
    return lambda P: 0.35 + np.exp(-12 * (1 - P @ V[0])) + 0.7 * np.exp(-25 * (1 - P @ V[1])) \
        + 0.5 * np.exp(-8 * (1 - P @ V[2]))


def ellipsoid(A):
    Ainv = np.linalg.inv(A)
    return lambda P: 1 / np.linalg.norm(P @ Ainv.T, axis=1)


def linear_image(rho, A):
    """Radial function of A K from that of K."""
    Ainv = np.linalg.inv(A)

    def r(P):
        Q = P @ Ainv.T
        nq = np.linalg.norm(Q, axis=1)
        return rho(Q / nq[:, None]) / nq
    return r


# ----------------------------------------------------------------------------- checks
def lemma1_row(name, rho, X, W, M):
    rI = make_I(rho, M)
    rII = make_I(rI, M, even_input=True)
    vK = vol(rho(X), W)
    rIX = rI(X)
    vI = vol(rIX, W)
    rIIX = rII(X)
    vII = vol(rIIX, W)
    V1 = (rho(X) ** 2 * rIIX * W).sum() / 3
    b0, b1 = vI / vK ** 2, vII / vI ** 2
    lhs, rhs = vI ** 3, vK ** 2 * vII
    return dict(name=name, b0=b0, b1=b1, gap=(b1 - b0) / b0, lut=(vI - V1) / vI, ratio=lhs / rhs)


def main():
    t0 = time.time()
    rot = random_rotation(RNG)
    grids = {"coarse": (24, 48, 96), "fine": (36, 72, 160)}
    which = sys.argv[1] if len(sys.argv) > 1 else "fine"
    nz, nphi, M = grids[which]
    X, W = sphere_grid(nz, nphi, rot)
    print(f"# grid: Gauss-Legendre {nz} x trapezoid {nphi} (randomly rotated); great circles M={M}")
    print(f"# beta(ball) = 3 pi^2/4 = {BETA_BALL:.8f}")

    bodies = [("ball", lambda P: np.ones(len(P))),
              ("ellipsoid(random A)", ellipsoid(np.diag([1.0, 1.7, 0.6]) @ random_rotation(RNG)))]
    for j, sc in enumerate([0.4, 0.4, 0.8, 0.8, 1.2, 1.2]):
        bodies.append((f"exp-poly deg3 scale {sc} #{j}", exp_poly(3, sc, RNG)))
    for j in range(4):
        bodies.append((f"union of {3 + j} off-centre balls", union_balls(3 + j, RNG)))
    bodies.append(("Hoelder-1/2 non-symmetric", holder_body(RNG)))
    bodies.append(("spiky non-symmetric", spiky_body(RNG)))

    print(f"{'body':34s} {'beta(K)':>11s} {'beta(IK)':>11s} {'rel.gap':>10s} "
          f"{'|IK|^3/(|K|^2|I2K|)':>20s} {'Lutwak rel.res':>15s}")
    worst = 0.0
    for name, rho in bodies:
        r = lemma1_row(name, rho, X, W, M)
        worst = max(worst, r["ratio"])
        print(f"{r['name']:34s} {r['b0']:11.6f} {r['b1']:11.6f} {r['gap']:10.2e} "
              f"{r['ratio']:20.10f} {r['lut']:15.2e}")
    print(f"# max |IK|^3/(|K|^2|I^2K|) over non-ellipsoids should be < 1; max over all = {worst:.10f}")

    # Lemma 2.3 pointwise and GL-invariance of beta
    print("\n# Lemma 2.3: rho_{I(AK)}(u) vs |det A| rho_{IK}(A^t u)  and  beta(AK) vs beta(K)")
    for name, rho in [bodies[3], bodies[8], bodies[12]]:
        while True:
            A = RNG.standard_normal((3, 3)) * 0.3 + np.eye(3)
            if np.linalg.cond(A) < 3:
                break
        rAK = linear_image(rho, A)
        rI = make_I(rho, 4 * M)
        rIA = make_I(rAK, 4 * M)
        U = RNG.standard_normal((5, 3)); U /= np.linalg.norm(U, axis=1, keepdims=True)
        V = U @ A
        nv = np.linalg.norm(V, axis=1)
        pred = abs(np.linalg.det(A)) * rI(V / nv[:, None]) / nv
        got = rIA(U)
        relerr = np.max(np.abs(got - pred) / pred)
        bK = vol(make_I(rho, M)(X), W) / vol(rho(X), W) ** 2
        bAK = vol(make_I(rAK, M)(X), W) / vol(rAK(X), W) ** 2
        print(f"{name:34s} cond(A)={np.linalg.cond(A):5.2f}  max rel err (Lemma 2.3) = {relerr:.2e};"
              f"  beta(K)={bK:.6f}  beta(AK)={bAK:.6f}  rel diff={abs(bAK - bK) / bK:.1e}")

    # three-step chain beta(K) <= beta(IK) <= beta(I^2 K) on a coarse grid (needs |I^3 K|)
    print("\n# chain beta(K) <= beta(IK) <= beta(I^2K) <= beta(ball)  (coarse grid 16x32, M=64)")
    Xc, Wc = sphere_grid(16, 32, rot)
    for name, rho in [bodies[4], bodies[9], bodies[13]]:
        r1 = make_I(rho, 64)
        r2 = make_I(r1, 64, even_input=True)
        r3 = make_I(r2, 64, even_input=True)
        v = [vol(f(Xc), Wc) for f in (rho, r1, r2, r3)]
        b = [v[k + 1] / v[k] ** 2 for k in range(3)]
        print(f"{name:34s} " + "  ".join(f"{x:.6f}" for x in b))
    print(f"# elapsed {time.time() - t0:.1f} s")


if __name__ == "__main__":
    main()
