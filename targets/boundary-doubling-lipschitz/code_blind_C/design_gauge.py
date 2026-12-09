"""Design a gauge G(z,x) for psi = 0.3 + 0.5 cos 2x by convex minimax (SOCP).

Spiral-adapted coordinates on S^2: z = omega_3, r = sqrt(1-z^2), x = phi - beta log r.
In these coordinates Sigma_beta = S := {(z,x): z > r psi(x)} does not depend on beta.
The gauge g_beta(omega) = G(z, phi - beta log r).  With u = G_x, v = G_z:
  F = (1+b^2 r^2) [1 - 2 b u + A u^2 + 2 b z u v + r^2 v^2],  A = b^2 + (1+b^2 z^2)/r^2,
and tan^2(theta_g) = sup_S F - 1; we need sup_S F < 2.
F is a convex quadratic in (u,v) (det = 1 + b^2 r^2 > 0), hence convex in the coefficients of G.

Basis: G = w(z) * sum_{l<=LZ, 1<=k<=K} [a_lk cos 2kx + b_lk sin 2kx] T_l(s(z)),
  w(z) = ((ZT - z)/(ZT - ZL))^3 for z <= ZT, 0 for z >= ZT  (C^2, so g is C^1 on S^2),
  s(z) = (2z - ZL - ZT)/(ZT - ZL) in [-1,1].
"""
import sys
import numpy as np
import cvxpy as cp

ZL, ZT = -0.2, float(sys.argv[1]) if len(sys.argv) > 1 else 0.75
LZ = int(sys.argv[2]) if len(sys.argv) > 2 else 8
K = int(sys.argv[3]) if len(sys.argv) > 3 else 6
BETAS = [float(b) for b in (sys.argv[4].split(",") if len(sys.argv) > 4 else ["0.99", "1.07", "1.15"])]
DELTA = float(sys.argv[5]) if len(sys.argv) > 5 else 0.0  # design on S_delta = {z + delta > r psi(x)}


def psi(x):
    return 0.3 + 0.5 * np.cos(2 * x)


def cheb(l, s):
    T = np.zeros((l + 1,) + np.shape(s))
    dT = np.zeros_like(T)
    T[0] = 1.0
    if l >= 1:
        T[1] = s
        dT[1] = 1.0
    for n in range(2, l + 1):
        T[n] = 2 * s * T[n - 1] - T[n - 2]
        dT[n] = 2 * T[n - 1] + 2 * s * dT[n - 1] - dT[n - 2]
    return T, dT


def basis(z, x):
    """Return matrices (Gmat, Gx, Gz) of shape (npts, nb) for the basis functions."""
    z = np.asarray(z, float)
    x = np.asarray(x, float)
    s = (2 * z - ZL - ZT) / (ZT - ZL)
    ds = 2 / (ZT - ZL)
    w = np.where(z < ZT, ((ZT - z) / (ZT - ZL)) ** 3, 0.0)
    dw = np.where(z < ZT, -3 * (ZT - z) ** 2 / (ZT - ZL) ** 3, 0.0)
    T, dT = cheb(LZ, s)
    cols, colx, colz = [], [], []
    for l in range(LZ + 1):
        for k in range(1, K + 1):
            for trig, dtrig in ((np.cos(2 * k * x), -2 * k * np.sin(2 * k * x)),
                                (np.sin(2 * k * x), 2 * k * np.cos(2 * k * x))):
                cols.append(w * T[l] * trig)
                colx.append(w * T[l] * dtrig)
                colz.append((dw * T[l] + w * dT[l] * ds) * trig)
    return np.array(cols).T, np.array(colx).T, np.array(colz).T


def sample_points(nz=110, nx=70):
    """Points of the closure of S: at each height z the arc |x - pi/2| <= w(z) (period pi), w from cos 2x <= 2z/r - 0.6."""
    pts = []
    zmin = -0.2 / np.sqrt(1.04) - DELTA
    u = np.linspace(0, 1, nz)
    for z in zmin + (ZT - zmin) * u ** 1.5:
        r = np.sqrt(1 - z * z)
        cz = 2 * (z + DELTA) / r - 0.6
        if cz < -1:
            continue
        if cz >= 1:
            xs = np.linspace(0, np.pi, 2 * nx, endpoint=False)
        else:
            w = np.pi / 2 - 0.5 * np.arccos(max(cz, -1.0))
            xs = np.pi / 2 + np.linspace(-w, w, nx)
        pts += [(z, x) for x in xs]
    # boundary points z = r psi(x): solve z/sqrt(1-z^2) = psi(x)  =>  z = psi/sqrt(1+psi^2)
    xs = np.linspace(0, np.pi, 4 * nx, endpoint=False)
    zb = psi(xs) / np.sqrt(1 + psi(xs) ** 2)
    pts += [(z, x) for z, x in zip(zb, xs) if z <= ZT]
    if DELTA > 0:
        pts += [(z - DELTA, x) for z, x in zip(zb, xs) if z <= ZT]
    return np.array(pts)


def F_values(c, z, x, b):
    _, Bx, Bz = basis(z, x)
    u, v = Bx @ c, Bz @ c
    r2 = 1 - z * z
    A = b * b + (1 + b * b * z * z) / r2
    return (1 + b * b * r2) * (1 - 2 * b * u + A * u * u + 2 * b * z * u * v + r2 * v * v)


def solve():
    P = sample_points()
    z, x = P[:, 0], P[:, 1]
    _, Bx, Bz = basis(z, x)
    nb = Bx.shape[1]
    c = cp.Variable(nb)
    t = cp.Variable()
    cons = [cp.norm(c, "inf") <= 5.0]
    r2 = 1 - z * z
    u = Bx @ c
    v = Bz @ c
    for b in BETAS:
        A = b * b + (1 + b * b * z * z) / r2
        # Cholesky of [[A, bz],[bz, r2]]: l11 = sqrt(A), l21 = bz/sqrt(A), l22 = sqrt(r2 - (bz)^2/A)
        l11 = np.sqrt(A)
        l21 = b * z / l11
        l22 = np.sqrt(r2 - l21 ** 2)
        y1 = cp.multiply(l11, u) + cp.multiply(l21, v)
        y2 = cp.multiply(l22, v)
        alpha = 1 + b * b * r2
        cons.append(cp.square(y1) + cp.square(y2) <= cp.multiply(1 / alpha, t) - 1 + 2 * b * u)
    prob = cp.Problem(cp.Minimize(t), cons)
    prob.solve(solver=cp.CLARABEL)
    return c.value, t.value, P


if __name__ == "__main__":
    c, tval, P = solve()
    print(f"ZT={ZT} LZ={LZ} K={K} betas={BETAS} npts={len(P)}  minimax F on samples = {tval:.6f}  (need < 2)")
    # finer check
    zs = np.linspace(-0.1962, 0.999, 600)
    xs = np.linspace(0, np.pi, 800, endpoint=False)
    Z, X = np.meshgrid(zs, xs, indexing="ij")
    R = np.sqrt(1 - Z ** 2)
    mask = Z + DELTA > R * psi(X)
    zf, xf = Z[mask], X[mask]
    for b in np.linspace(min(BETAS), max(BETAS), 9):
        Fv = F_values(c, zf, xf, b)
        i = np.argmax(Fv)
        print(f"  beta={b:.4f}: max F on fine grid = {Fv[i]:.6f} at z={zf[i]:.4f}, x={xf[i]:.4f}")
    np.save("/tmp/gauge_coeffs.npy", c)
    np.savetxt(sys.stdout if False else f"gauge_coeffs_ZT{ZT}_L{LZ}_K{K}_d{DELTA}.txt", c)
