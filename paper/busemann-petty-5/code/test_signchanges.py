"""[numerical checks of the two ingredients of Theorem C1]

(G) Crossing lemma: for planar convex bodies M, N containing 0 in the interior,
        S^-_cyc(h_M - h_N) = S^-_cyc(rho_M - rho_N)       (S^- = number of sign changes, cyclic).
    Bodies are convex hulls of finite point sets (polygons; smooth bodies are fine polygons), so that
    h = max over vertices and rho = min over facets (b_i / <theta, n_i>) are both exact.
(G') Bodies symmetric in both axes with R = Z = 1 versus the unit disc, counts on the open quarter.
(V) Variation diminishing of K(s, z) = (s^2 - z^2)_+ on (0, inf):  S^-(J) <= S^-(f), J(s) = int K(s,z) f(z) dz,
    plus random total-positivity determinant checks of K.
Run: nice -n 10 python3 test_signchanges.py   (writes test_signchanges.txt)
"""
import numpy as np
from scipy.spatial import ConvexHull

rng = np.random.default_rng(12345)
NT = 6000
TH = np.linspace(0, 2 * np.pi, NT, endpoint=False)
U = np.stack([np.cos(TH), np.sin(TH)], 1)


def sgn_changes(v, cyclic=True, tol=1e-12):
    s = np.sign(np.where(np.abs(v) < tol, 0, v))
    s = s[s != 0]
    if len(s) == 0:
        return 0
    c = int(np.sum(s[1:] != s[:-1]))
    if cyclic:
        c += int(s[-1] != s[0])
    return c


def h_rho(P, th=None):
    Uu = U if th is None else np.stack([np.cos(th), np.sin(th)], 1)
    hull = ConvexHull(P)
    V = P[hull.vertices]
    h = (Uu @ V.T).max(1)
    n = hull.equations[:, :2]; b = -hull.equations[:, 2]          # <x, n> <= b, |n| = 1, b > 0 (0 interior)
    assert np.all(b > 0)
    d = Uu @ n.T
    with np.errstate(divide="ignore"):
        q = np.where(d > 1e-15, b[None, :] / d, np.inf)
    return h, q.min(1)


def refined_counts(PM, PN, quarter=False, width=3e-3, npts=30001):
    """recount on the uniform grid plus dense local grids (spacing ~2e-7) around all local minima of |h diff|, |rho diff|."""
    hrN = (lambda th: (np.ones_like(th), np.ones_like(th))) if PN is None else (lambda th: h_rho(PN, th))
    hM, rM = h_rho(PM, TH); hN, rN = hrN(TH)
    extra = [TH]
    for d in (hM - hN, rM - rN):
        a = np.abs(d)
        idx = np.where((a <= np.roll(a, 1)) & (a <= np.roll(a, -1)) & (a < 1e-2 * a.max()))[0]
        for i in idx:
            extra.append(TH[i] + np.linspace(-width, width, npts))
    th = np.unique(np.mod(np.concatenate(extra), 2 * np.pi))
    hM, rM = h_rho(PM, th); hN, rN = hrN(th)
    if quarter:
        q = (th > 1e-12) & (th < np.pi / 2 - 1e-12)
        return (sgn_changes((rM - rN)[q], cyclic=False, tol=1e-13), sgn_changes((hM - hN)[q], cyclic=False, tol=1e-13),
                len(th))
    return sgn_changes(rM - rN, tol=1e-13), sgn_changes(hM - hN, tol=1e-13), len(th)


def random_convex(kind):
    if kind == "poly":
        k = rng.integers(3, 12)
        ang = np.sort(rng.uniform(0, 2 * np.pi, k))
        r = rng.uniform(0.5, 2.0, k)
        P = np.stack([r * np.cos(ang), r * np.sin(ang)], 1)
        P = np.vstack([P, 0.3 * U[::300]])                        # makes 0 interior
        return P
    if kind == "smooth":
        j = np.arange(2, 10)
        a = rng.normal(size=8) / j ** 2
        b = rng.normal(size=8) / j ** 2
        lam = rng.uniform(0.3, 0.97) / np.sum((j ** 2 - 1) * (np.abs(a) + np.abs(b)))   # guarantees h + h'' >= 0.03
        a, b = lam * a, lam * b
        C, S = np.cos(np.outer(TH, j)), np.sin(np.outer(TH, j))
        h = 1 + C @ a + S @ b
        hp = -S @ (j * a) + C @ (j * b)
        return np.stack([h * np.cos(TH) - hp * np.sin(TH), h * np.sin(TH) + hp * np.cos(TH)], 1)[::3]
    if kind == "ellipse":
        a, b = rng.uniform(0.4, 2.5, 2)
        t = rng.uniform(0, np.pi)
        c = np.stack([a * np.cos(TH), b * np.sin(TH)], 1)[::3]
        Rm = np.array([[np.cos(t), -np.sin(t)], [np.sin(t), np.cos(t)]])
        return c @ Rm.T + rng.uniform(-0.2, 0.2, 2) * min(a, b)
    if kind == "disc":
        return U[::3] * rng.uniform(0.6, 1.6)


out = []


def P_(s):
    out.append(s)
    print(s, flush=True)


# (G) general pairs
bad = 0
hist = {}
for trial in range(500):
    kinds = [("poly", "disc"), ("smooth", "disc"), ("poly", "ellipse"), ("smooth", "smooth"), ("poly", "poly")][trial % 5]
    PM, PN = random_convex(kinds[0]), random_convex(kinds[1])
    hM, rM = h_rho(PM)
    hN, rN = h_rho(PN)
    a = sgn_changes(rM - rN, tol=1e-10)
    b = sgn_changes(hM - hN, tol=1e-10)
    if a != b:
        P_(f"  coarse-grid mismatch trial {trial} {kinds}: S(rho diff)={a} S(h diff)={b}  "
           f"min|rho diff|={np.min(np.abs(rM - rN)):.2e} min|h diff|={np.min(np.abs(hM - hN)):.2e}")
        a, b, npt = refined_counts(PM, PN)
        P_(f"    after local refinement ({npt} angles): S(rho diff)={a} S(h diff)={b}")
        bad += a != b
    hist[a] = hist.get(a, 0) + 1
P_(f"(G) general pairs: 500 tested, {bad} mismatches between S_cyc(h_M-h_N) and S_cyc(rho_M-rho_N); "
   f"histogram of S_cyc(rho diff): {dict(sorted(hist.items()))}")

# (G') symmetric bodies with R = Z = 1 vs the unit disc, open quarter
bad = 0
hist = {}
for trial in range(500):
    k = rng.integers(1, 7)
    ang = rng.uniform(0.03, np.pi / 2 - 0.03, k)
    r = rng.uniform(0.75, 1.4, k)
    Q = np.vstack([np.stack([r * np.cos(ang), r * np.sin(ang)], 1), [[1, 0], [0, 1]]])
    if rng.uniform() < 0.5:                                    # optional rounding by a disc
        lam = rng.uniform(0.2, 0.9)
        Q = (1 - lam) * Q[:, None, :] + lam * U[None, ::40, :]
        Q = Q.reshape(-1, 2)
    Q = np.vstack([Q, Q * [-1, 1], Q * [1, -1], Q * [-1, -1]])
    hQ, _ = h_rho(Q)
    R, Z = hQ[0], hQ[NT // 4]
    B = Q / [R, Z]
    hM, rM = h_rho(B)
    q = (TH > 1e-12) & (TH < np.pi / 2 - 1e-12)
    a = sgn_changes((rM - 1)[q], cyclic=False, tol=1e-10)
    b = sgn_changes((hM - 1)[q], cyclic=False, tol=1e-10)
    if a != b:
        P_(f"  coarse-grid mismatch (quarter) trial {trial}: S(rho-1)={a} S(h-1)={b}  "
           f"min|rho-1|={np.min(np.abs(rM - 1)[q]):.2e} min|h-1|={np.min(np.abs(hM - 1)[q]):.2e}")
        a, b, npt = refined_counts(B, None, quarter=True)
        P_(f"    after local refinement ({npt} angles): S(rho-1)={a} S(h-1)={b}")
        bad += a != b
    hist[a] = hist.get(a, 0) + 1
P_(f"(G') symmetric bodies with R = Z = 1 vs unit disc: 500 tested, {bad} mismatches; "
   f"histogram of S(rho-1) on the open quarter: {dict(sorted(hist.items()))}")

# (V) variation diminishing of (s^2 - z^2)_+ on (0, inf)
from numpy.polynomial.legendre import leggauss
xg, wg = leggauss(300)
s = np.concatenate([np.linspace(1e-3, 1, 1500), np.linspace(1, 6, 600)[1:]])
viol = 0
eq = 0
for trial in range(300):
    k = rng.integers(1, 8)
    roots = np.sort(rng.uniform(0, 1, k))
    # J(s) = int_0^{min(s,1)} f(z)(s^2 - z^2) dz computed with Gauss nodes on [0, min(s,1)] for each s (smooth integrand)
    J = np.empty_like(s)
    for i, si in enumerate(s):
        L = min(si, 1.0)
        z = 0.5 * L * (xg + 1); w = 0.5 * L * wg
        f = np.prod(z[:, None] - roots[None, :], 1) * np.exp(0.5 * np.sin(5 * z))
        J[i] = np.sum(w * f * (si ** 2 - z ** 2))
    zz = np.linspace(0, 1, 4001)[1:-1]
    Sf = sgn_changes(np.prod(zz[:, None] - roots[None, :], 1), cyclic=False)
    SJ = sgn_changes(J, cyclic=False, tol=1e-14)
    eq += SJ == Sf
    if SJ > Sf:
        viol += 1
        P_(f"  VD violation trial {trial}: S(f)={Sf}, S(J)={SJ}")
P_(f"(V) variation diminishing for (s^2-z^2)_+ : 300 random f (1..7 simple zeros in (0,1)), {viol} violations, "
   f"{eq} cases of equality")

neg = 0
for trial in range(3000):
    m = rng.integers(2, 7)
    ss = np.sort(rng.uniform(0, 3, m)); zz = np.sort(rng.uniform(0, 3, m))
    Km = np.maximum(ss[:, None] ** 2 - zz[None, :] ** 2, 0)
    d = np.linalg.det(Km)
    if d < -1e-9 * max(1.0, np.abs(Km).max()) ** m:
        neg += 1
P_(f"(V') total positivity: 3000 random square minors (orders 2..6) of (s^2 - z^2)_+ with s_1<...<s_m, z_1<...<z_m: "
   f"{neg} negative")
open("test_signchanges.txt", "w").write("\n".join(out) + "\n")
