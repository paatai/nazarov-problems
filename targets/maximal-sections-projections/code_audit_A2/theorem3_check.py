"""Curated by Paata Ivanisvili

Audit A2, Theorem 3 with k = 2, n = 4 (evidence only). The exact body of revolution of bodies.py for d = 3 gives the meridian; K is the body of revolution
in R^4 with this meridian. For random planes H (two-dimensional subspaces of R^4): area of K|H from the support function, and the largest area of K cap (H+x)
over all x in R^4, computed from the membership of points only (no formula of the report is used).
"""
import numpy as np
from scipy.optimize import minimize
import bodies as b


def meridian(B):
    y = np.concatenate([-b.Yg[::-1, ::-1].ravel(), b.Yg.ravel()]); X = B.get("X", y); r = B.get("p", y) * np.sqrt(1 - y * y)
    from scipy.interpolate import CubicSpline
    lo, hi = B.F[-1]["X"][-1, -1], B.F[1]["X"][-1, -1]
    # r^2 is a smooth function of the height, zero at the two poles
    zt, zb = float(b.ev(B.F[1]["X"], np.array([1 - 1e-13]))[0]), float(b.ev(B.F[-1]["X"], np.array([1 - 1e-13]))[0])
    return CubicSpline(np.concatenate([[zb], X, [zt]]), np.concatenate([[0], r ** 2, [0]])), zb, zt


if __name__ == "__main__":
    pb = b.Problem(3, 0.42, 0.82, 0.08, 0.40); pb.var_forms(); eps = 0.01
    from global_solution import solve
    s = solve(3, 0.97); dh = np.polynomial.chebyshev.chebder(s["c"]); Yc = np.minimum(b.Yg, np.sqrt(s["X"]) * 0.995)
    dg = (s["A"] / Yc + 2 * Yc * (2 / s["X"]) * np.polynomial.chebyshev.chebval(2 * Yc ** 2 / s["X"] - 1, dh)) * pb.beta; use = b.Yg.ravel() < 0.87
    c = np.linalg.lstsq(pb.Bs.reshape(-1, pb.Bs.shape[-1])[use], dg.ravel()[use], rcond=1e-4)[0]; c, _ = pb.second_order(c)
    for _ in range(4):                                               # exact equation, Jacobian of the limit, truncated
        B = b.Body(pb, eps, c); r = np.array([(pb.kap1 - B.M(S * S)) / (pb.gam * eps ** 2) for S in pb.Sc]) - 1
        c = c - np.linalg.lstsq(pb.J, r, rcond=1e-6)[0]
    B = b.Body(pb, eps, c); R2, zb, zt = meridian(B); print(f"residual of the exact equation for the body used: {np.abs(r).max():.1e}")
    rng = np.random.default_rng(5); e = np.array([0, 0, 0, 1.0]); t, wt = np.polynomial.legendre.leggauss(400)

    def area(H, x):
        """area of K cap (H + x): for every b in H-coordinate along the projection of e the chord in the orthogonal direction"""
        h2 = H @ (H.T @ e); cc = np.linalg.norm(h2); h2 = h2 / cc; h1 = H @ np.array([-(H.T @ h2)[1], (H.T @ h2)[0]])          # h1 is orthogonal to e
        def half(bb):                                               # squared half chord in the direction h1 through x + bb h2
            P = x + bb[:, None] * h2; z = P @ e; d2 = (P ** 2).sum(1) - z ** 2; a0 = P @ h1; ins = (z > zb) & (z < zt)
            return np.where(ins, R2(np.clip(z, zb, zt)) - d2 + a0 ** 2, -1.0)
        g = np.linspace(-1.3, 1.3, 1301); v = half(g)
        if v.max() <= 0: return 0.0
        i = int(v.argmax())
        def edge(p, q):
            for _ in range(60):
                m = (p + q) / 2
                if half(np.array([m]))[0] > 0: p = m
                else: q = m
            return p
        l = edge(g[i], g[:i][v[:i] <= 0][-1]); u = edge(g[i], g[i:][v[i:] <= 0][0]); th = np.pi / 4 * (t + 1) * 2 - np.pi / 2
        bb = (l + u) / 2 + (u - l) / 2 * np.sin(th); return float(np.sum(wt * np.pi / 2 * (u - l) / 2 * np.cos(th) * 2 * np.sqrt(np.clip(half(bb), 0, None))))

    for i in range(6):
        while True:
            H = np.linalg.qr(rng.standard_normal((4, 2)))[0]; sn = np.sqrt(1 - np.sum((H.T @ e) ** 2)); S = np.sqrt(1 - sn ** 2)
            if 0.42 < S < 0.82: break
        ph = np.linspace(0, 2 * np.pi, 4001)[:-1]; V = np.cos(ph)[:, None] * H[:, 0] + np.sin(ph)[:, None] * H[:, 1]; yv = V @ e; hh = B.get("H", yv); dh_ = B.get("dH", yv) * (-np.sin(ph) * (H[:, 0] @ e) + np.cos(ph) * (H[:, 1] @ e))
        proj = 0.5 * np.mean(hh ** 2 - dh_ ** 2) * 2 * np.pi
        best = max((minimize(lambda x: -area(H, x), 0.1 * rng.standard_normal(4), method="Nelder-Mead", options=dict(xatol=1e-7, fatol=1e-14, maxiter=2000)) for _ in range(2)), key=lambda q: -q.fun)
        N = best.x - H @ (H.T @ best.x); F = np.linalg.qr(np.column_stack([H, e]))[0]; off = np.linalg.norm(N - F @ (F.T @ N))
        print(f"H with sin(angle) = {sn:.4f}: area(K|H)/pi - 1 = {proj / np.pi - 1:+.1e}, (pi - max area)/(pi eps^2) = {(np.pi - (-best.fun)) / (np.pi * eps ** 2):.6f}, distance of the best translate from the space spanned by H and e: {off:.1e}")
