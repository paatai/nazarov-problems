# Curated by Paata Ivanisvili
"""Numerical illustration (evidence only) of Step 2 of Theorem R (Section 9.1 of blind_reconstruction_A.md).

E = 4-corner Cantor set K_n (generation n, ratio lam > 1/4, dimension s = log 4 / log(1/lam) in (1,2)),
weight w = max(dist(.,K_n), lam^n)^(s-1)  (the natural size of a continuous field vanishing on the limit set).
We minimise  int w |dbar psi| dA  over P1 finite elements psi with psi = 0 on the boundary of the box and
    (R)  psi real, psi = 1 on K_n;            (C)  Re psi = 1 on K_n, Im psi free.
Theory: with positive measures the maximal dual mass is O(1/n) (entropy inequality), while real cut-offs cannot do
better than a constant (flux).  So (C)/(R) should decrease with n.  Minimisation: iteratively reweighted least squares
(the printed values are values of the functional at admissible P1 functions, i.e. upper bounds for the discrete infimum).
"""
import sys
import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as spl


def cantor(n, lam):
    c = np.array([[0.0, 0.0]])
    side = 1.0
    for _ in range(n):
        new = side * lam
        off = np.array([[0, 0], [side - new, 0], [0, side - new], [side - new, side - new]])
        c = (c[:, None, :] + off[None, :, :]).reshape(-1, 2)
        side = new
    return c, side


def dist_to(c, side, X, Y):
    d = np.full(X.shape, np.inf)
    for x0, y0 in c:
        dx = np.maximum(np.maximum(x0 - X, X - x0 - side), 0)
        dy = np.maximum(np.maximum(y0 - Y, Y - y0 - side), 0)
        d = np.minimum(d, np.hypot(dx, dy))
    return d


def solve(n, lam, N, iters=30, complex_ok=True):
    s = np.log(4) / np.log(1 / lam)
    a, b = -0.3, 1.3
    x = np.linspace(a, b, N)
    h = x[1] - x[0]
    X, Y = np.meshgrid(x, x, indexing="ij")
    c, side = cantor(n, lam)
    inside = dist_to(c, side, X, Y) <= 1e-12 + 0.0 * h
    idx = np.arange(N * N).reshape(N, N)
    A, B, C, D = idx[:-1, :-1].ravel(), idx[1:, :-1].ravel(), idx[:-1, 1:].ravel(), idx[1:, 1:].ravel()
    nT = A.size
    # lower triangles (A,B,C): u_x=(B-A)/h, u_y=(C-A)/h ; upper triangles (D,C,B): u_x=(D-C)/h, u_y=(D-B)/h
    r = np.arange(nT)
    one = np.ones(nT) / h
    Dx = sp.csr_matrix((np.r_[one, -one, one, -one], (np.r_[r, r, r + nT, r + nT], np.r_[B, A, D, C])), shape=(2 * nT, N * N))
    Dy = sp.csr_matrix((np.r_[one, -one, one, -one], (np.r_[r, r, r + nT, r + nT], np.r_[C, A, D, B])), shape=(2 * nT, N * N))
    Xc = np.r_[(X.ravel()[A] + X.ravel()[B] + X.ravel()[C]) / 3, (X.ravel()[D] + X.ravel()[B] + X.ravel()[C]) / 3]
    Yc = np.r_[(Y.ravel()[A] + Y.ravel()[B] + Y.ravel()[C]) / 3, (Y.ravel()[D] + Y.ravel()[B] + Y.ravel()[C]) / 3]
    dc = dist_to(c, side, Xc, Yc)
    w = np.where(dc > 0, np.maximum(dc, side) ** (s - 1), 0.0)
    area = h * h / 2
    bd = np.zeros((N, N), bool)
    bd[0], bd[-1], bd[:, 0], bd[:, -1] = True, True, True, True
    bd, ins = bd.ravel(), inside.ravel()
    if complex_ok:
        G1 = sp.hstack([Dx, -Dy]).tocsr()
        G2 = sp.hstack([Dy, Dx]).tocsr()
        fixed = np.r_[bd | ins, bd]
        val = np.r_[ins.astype(float), np.zeros(N * N)]
    else:
        G1, G2 = Dx.tocsr(), Dy.tocsr()
        fixed = bd | ins
        val = ins.astype(float)
    free = ~fixed
    u = val.copy()
    F1, F2 = G1[:, free], G2[:, free]
    f1, f2 = G1 @ val, G2 @ val
    om = w + 1e-9
    best = np.inf
    eps = 1.0
    for it in range(iters):
        W = sp.diags(om)
        K = (F1.T @ W @ F1 + F2.T @ W @ F2).tocsc()
        rhs = -(F1.T @ (om * f1) + F2.T @ (om * f2))
        sol = spl.splu(K, permc_spec="MMD_AT_PLUS_A", diag_pivot_thresh=0.0, options=dict(SymmetricMode=True)).solve(rhs)
        u[free] = sol
        g = 0.5 * np.hypot(G1 @ u, G2 @ u)
        val_f = np.sum(w * g) * area
        best = min(best, val_f)
        eps = max(eps * 0.6, 1e-3)
        om = w / np.maximum(g, eps) + 1e-9
    return best


if __name__ == "__main__":
    lam = 0.35
    print("lam = %.2f, dimension %.3f" % (lam, np.log(4) / np.log(1 / lam)))
    print(" n    N    real (R)   complex (C)   ratio")
    for n, N in [(1, 193), (2, 257), (3, 257), (3, 385)][: int(sys.argv[1]) if len(sys.argv) > 1 else 3]:
        R = solve(n, lam, N, complex_ok=False)
        Cc = solve(n, lam, N, complex_ok=True)
        print(f"{n:2d} {N:4d} {R:10.4f} {Cc:12.4f} {Cc/R:9.3f}", flush=True)
