"""Checks for the potentials of Theorem B (illustration, no part of the proof).

(1) Geometry: on great circles x^perp with |x3| >= r the formula J1 - J2 = 4 (1-E^2) x1 x2/|x3| for
    K = cos(2 phi), compared with the derivatives of K_N at the points of {K_N = E} (error -> 0, N -> oo),
    and the number of points of x^perp on {K_N = E}.
(2) Waves: eigenfunctions of Pi_n V_0 Pi_n are fitted near random points by the two predicted plane
    waves; a_i^2 is compared with 2 c_*/(pi J_i), c_* = 1/(2T), T = period of the flow of K_N on {K_N = E}.
"""
import numpy as np
from scipy.linalg import eigh_tridiagonal
from scipy.optimize import brentq
import nodal_tools as nt
from potentials_B import cluster_matrix

rng = np.random.default_rng(7)


def K(z, N):
    return (z[..., 0] ** 2 - z[..., 1] ** 2) * sum(z[..., 2] ** (2 * i) for i in range(N))


def gradK(z, N):
    s = sum(z[..., 2] ** (2 * i) for i in range(N))
    ds = sum(2 * i * z[..., 2] ** (2 * i - 1) for i in range(1, N)) if N > 1 else 0 * z[..., 2]
    g = np.stack([2 * z[..., 0] * s, -2 * z[..., 1] * s, (z[..., 0] ** 2 - z[..., 1] ** 2) * ds], axis=-1)
    return g - (g * z).sum(-1, keepdims=True) * z


def frame(x):
    f1 = np.cross(x, [0.31, -0.52, 0.79])
    f1 /= np.linalg.norm(f1)
    return f1, np.cross(x, f1)


def crossings(x, E, N, M=2000):
    f1, f2 = frame(x)
    pt = lambda t: np.cos(t) * f1 + np.sin(t) * f2
    F = lambda t: K(pt(t), N) - E
    th = np.linspace(0, np.pi, M + 1)
    v = K(np.cos(th)[:, None] * f1 + np.sin(th)[:, None] * f2, N) - E
    out = []
    for i in range(M):
        if v[i] * v[i + 1] < 0:
            t = brentq(F, th[i], th[i + 1], xtol=1e-14)
            z = pt(t)
            out.append((z, abs(gradK(z, N) @ (-np.sin(t) * f1 + np.cos(t) * f2))))
    return out


def period(E, N, M=20000):
    """T = int dl/|grad K_N| over C_E = {|phi| <= phi_E, z3 = +-(1-E/cos 2phi)^(1/2N)}, E > 0,
    computed as 2 int dphi/|dK_N/dz3| ... replaced by the derivative of the enclosed area: T = -dA/dE."""
    def area(E):
        pe = 0.5 * np.arccos(E)
        u = (np.arange(M) + 0.5) / M * np.pi / 2
        p = pe * np.sin(u)
        return 4 * (np.maximum(1 - E / np.cos(2 * p), 0) ** (1 / (2 * N)) * pe * np.cos(u)).sum() * np.pi / 2 / M
    d = 1e-4
    return -(area(E + d) - area(E - d)) / (2 * d)


print("(1) geometry")
for N in (4, 12, 30, 100):
    err, cnt, tot = [], 0, 0
    for _ in range(300):
        x = rng.normal(size=3)
        x /= np.linalg.norm(x)
        E = rng.uniform(0.1, 0.9)
        if abs(x[2]) < 0.3:
            continue
        c = crossings(x, E, N)
        tot += 1
        cnt += len(c) == 2
        if len(c) == 2:
            a = abs(c[0][1] - c[1][1])
            err.append(abs(a - 4 * (1 - E * E) * abs(x[0] * x[1] / x[2])))
    print(f"  N={N}: |x3|>=0.3: exactly four points in {cnt}/{tot} cases; "
          f"| |J1-J2| - 4(1-E^2)|x1x2/x3| |: median {np.median(err):.1e}, max {np.max(err):.1e}")

print("(2) waves")


def waves(n, N, Et, R=9.0, npts=50):
    ms, al, be = cluster_matrix(n, N, 0, "cos")
    w, U = eigh_tridiagonal(al, be)
    i = int(np.argmin(abs(w - Et)))
    v, E = U[:, i], w[i]
    cs = 1 / (2 * period(E, N))
    h = 1 / np.sqrt(n * (n + 1.0))
    G = np.linspace(-R, R, 13)
    Y = np.array([(a, b) for a in G for b in G if a * a + b * b <= R * R])
    cand = []
    while len(cand) < npts:
        x = rng.normal(size=3)
        x /= np.linalg.norm(x)
        cr = crossings(x, E, N)
        if len(cr) != 2 or min(cr[0][1], cr[1][1]) < 0.2 or abs(x[2]) < 0.35:
            continue
        if abs(np.cross(np.cross(cr[0][0], x), np.cross(cr[1][0], x)) @ x) < 0.3:
            continue
        f1, f2 = frame(x)
        tang = Y[:, :1] * f1 + Y[:, 1:] * f2
        r = np.linalg.norm(tang, axis=1)
        cand.append((x, cr, tang, np.cos(h * r)[:, None] * x + np.sinc(h * r / np.pi)[:, None] * h * tang))
    pts = np.concatenate([c[3] for c in cand])
    P = nt.legendre_table(n, np.arccos(np.clip(pts[:, 2], -1, 1)), n)[ms]
    ph = np.arctan2(pts[:, 1], pts[:, 0])
    nrm = np.where(ms == 0, 1 / np.sqrt(2 * np.pi), 1 / np.sqrt(np.pi))
    val = ((v * nrm)[:, None] * P * np.cos(np.outer(ms, ph))).sum(0)
    rows = []
    for k, (x, cr, tang, _) in enumerate(cand):
        z = val[k * len(Y):(k + 1) * len(Y)]
        A = np.array([f(tang @ np.cross(q, x)) for q, _ in cr for f in (np.cos, np.sin)]).T
        s, *_ = np.linalg.lstsq(A, z, rcond=None)
        pr = [2 * cs / (np.pi * J) for _, J in cr]
        rows.append(((s[0] ** 2 + s[1] ** 2) / pr[0], (s[2] ** 2 + s[3] ** 2) / pr[1], pr[0] / pr[1],
                     np.linalg.norm(A @ s - z) / np.linalg.norm(z)))
    rows = np.array(rows)
    q = lambda c: np.round(np.quantile(rows[:, c], [0.1, 0.5, 0.9]), 3)
    print(f"  n={n} N={N} E={E:.3f}: a_i^2 fitted/predicted (10/50/90%) {q(0)} {q(1)}; "
          f"predicted a1^2/a2^2 {q(2)}; residual {q(3)}", flush=True)


for n in (100, 200, 400):
    waves(n, 8, 0.5)
waves(400, 8, 0.15)
waves(400, 8, 0.85)
