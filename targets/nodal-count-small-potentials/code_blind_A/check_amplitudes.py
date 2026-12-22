"""Numerical test of the two-wave description (Lemmas 4 and 5 of the report; no part of the proof).

For an eigenfunction phi of Pi_n V_eps Pi_n with eigenvalue E and a random point x whose great circle
x^perp meets {K_eps = E} in four points +-z1, +-z2, the report predicts
    phi(exp_x(h y)) ~ a_1 cos(eta_1.y + th_1) + a_2 cos(eta_2.y + th_2),   eta_i = z_i x x,
    a_i^2 = 2 c_* / (pi J_i),  J_i = |dK_eps/dtau (z_i)|,  c_* = 1/(2T),
T = period of the Hamiltonian flow of K_eps on one of the two antipodal components of {K_eps = E}.
The amplitudes are fitted by least squares on the disc |y| <= R and compared with the prediction.
"""
import sys
import numpy as np
from scipy.linalg import eigh_tridiagonal
from scipy.optimize import brentq
import count_nodal as cn

d = np.array([cn.d1, cn.d2, cn.d3])


def K(z, eps):
    return 0.5 * (d.sum() - (d * z**2).sum(-1)) + 3 * eps / 8 * (1 - z[..., 0] ** 2) ** 2


def gradK(z, eps):
    g = -d * z
    g[..., 0] += 3 * eps / 8 * 2 * (1 - z[..., 0] ** 2) * (-2 * z[..., 0])
    return g - (g * z).sum(-1, keepdims=True) * z


def crossings(x, E, eps, M=400):
    f1 = np.cross(x, [0.31, -0.52, 0.79])
    f1 /= np.linalg.norm(f1)
    f2 = np.cross(x, f1)
    F = lambda t: K(np.cos(t) * f1 + np.sin(t) * f2, eps) - E
    th = np.linspace(0, np.pi, M + 1)
    v = K(np.cos(th)[:, None] * f1 + np.sin(th)[:, None] * f2, eps) - E
    r = [brentq(F, th[i], th[i + 1], xtol=1e-14) for i in range(M) if v[i] * v[i + 1] < 0]
    out = []
    for t in r:
        z = np.cos(t) * f1 + np.sin(t) * f2
        tau = -np.sin(t) * f1 + np.cos(t) * f2
        out.append((z, abs(gradK(z, eps) @ tau)))
    return out


def period(E, eps, axis, N=4000):
    """T = int dl/|grad K| over the component around +axis (star-shaped there)."""
    a = np.zeros(3)
    a[axis] = 1
    b, c = np.roll(a, 1), np.roll(a, 2)
    be = np.linspace(0, 2 * np.pi, N, endpoint=False)
    pts = []
    for t in be:
        u = np.cos(t) * b + np.sin(t) * c
        f = lambda al: K(np.cos(al) * a + np.sin(al) * u, eps) - E
        g = np.linspace(1e-6, np.pi / 2, 60)
        vals = [f(s) for s in g]
        i = next((i for i in range(59) if vals[i] * vals[i + 1] < 0), None)
        if i is None:
            return None
        al = brentq(f, g[i], g[i + 1], xtol=1e-13)
        pts.append(np.cos(al) * a + np.sin(al) * u)
    pts = np.array(pts)
    seg = np.roll(pts, -1, axis=0) - pts
    mid = pts + 0.5 * seg
    mid /= np.linalg.norm(mid, axis=1)[:, None]
    return (np.linalg.norm(seg, axis=1) / np.linalg.norm(gradK(mid.copy(), eps), axis=1)).sum()


def evaluate(n, ms, v, trig, pts):
    x1 = np.clip(pts[:, 0], -1, 1)
    P = cn.legendre_table(n, np.arccos(x1), n)[ms]
    ph = np.arctan2(pts[:, 2], pts[:, 1])
    ang = np.cos(np.outer(ms, ph)) if trig == "cos" else np.sin(np.outer(ms, ph))
    nrm = np.where(ms == 0, 1 / np.sqrt(2 * np.pi), 1 / np.sqrt(np.pi))
    return ((v * nrm)[:, None] * P * ang).sum(0)


def main(n, eps, Et, R=9.0, npts=60, seed=3):
    rng = np.random.default_rng(seed)
    ms, al, be = cn.sector(n, eps, 0, "cos")
    w, U = eigh_tridiagonal(al, be)
    i = int(np.argmin(abs(w - Et)))
    v = cn.eigvec(al, be, w[i], U[:, i])
    # use the semiclassical energy: Pi_n V Pi_n has symbol K at radius n+1/2 up to O(1/n^2)
    E = w[i]
    T = next(t for t in (period(E, eps, ax) for ax in (0, 2, 1)) if t)
    cstar = 1 / (2 * T)
    h = 1 / np.sqrt(n * (n + 1.0))
    G = np.linspace(-R, R, 15)
    Y = np.array([(a, b) for a in G for b in G if a * a + b * b <= R * R])
    cand = []
    while len(cand) < npts:
        x = rng.normal(size=3)
        x /= np.linalg.norm(x)
        cr = crossings(x, E, eps)
        if len(cr) != 2 or min(cr[0][1], cr[1][1]) < 0.15:
            continue
        if abs(np.cross(np.cross(cr[0][0], x), np.cross(cr[1][0], x)) @ x) < 0.3:
            continue
        f1 = np.cross(x, [0.31, -0.52, 0.79])
        f1 /= np.linalg.norm(f1)
        f2 = np.cross(x, f1)
        tang = Y[:, :1] * f1 + Y[:, 1:] * f2
        nr = np.linalg.norm(tang, axis=1)
        pts = np.cos(h * nr)[:, None] * x + np.sinc(h * nr / np.pi)[:, None] * h * tang
        cand.append((x, cr, tang, pts))
    # one Legendre recursion for all points of all patches
    allval = evaluate(n, ms, v, "cos", np.concatenate([c[3] for c in cand]))
    rows = []
    for k, (x, cr, tang, pts) in enumerate(cand):
        val = allval[k * len(Y):(k + 1) * len(Y)]
        cols = []
        for z, J in cr:
            eta = np.cross(z, x)
            p = tang @ eta
            cols += [np.cos(p), np.sin(p)]
        A = np.array(cols).T
        s, *_ = np.linalg.lstsq(A, val, rcond=None)
        a2 = np.array([s[0] ** 2 + s[1] ** 2, s[2] ** 2 + s[3] ** 2])
        pred = np.array([2 * cstar / (np.pi * J) for _, J in cr])
        res = np.linalg.norm(A @ s - val) / np.linalg.norm(val)
        rows.append((a2[0] / pred[0], a2[1] / pred[1], (a2[0] / a2[1]) / (pred[0] / pred[1]), pred[0] / pred[1], res))
    rows = np.array(rows)
    q = lambda c: np.round(np.quantile(rows[:, c], [0.1, 0.5, 0.9]), 3)
    print(f"n={n} eps={eps} E={E:.4f} T={T:.3f}")
    print("  fitted a_i^2 / predicted, quantiles 10/50/90%:", q(0), q(1))
    print("  (a_1^2/a_2^2) / predicted ratio:              ", q(2))
    print("  spread of the predicted ratio a_1^2/a_2^2:    ", q(3))
    print("  relative residual of the two-wave fit:        ", q(4))
    lr, lp = np.log(rows[:, 2] * rows[:, 3]), np.log(rows[:, 3])
    print("  correlation of log fitted ratio with log predicted ratio:", round(np.corrcoef(lr, lp)[0, 1], 4), flush=True)


if __name__ == "__main__":
    for n in (100, 400, 800):
        main(n, 2.0, 1.45)
    main(800, 0.5, 1.45)
    main(800, 0.0, 1.45)
