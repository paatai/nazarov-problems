"""Paper auditor 2: independent checks of the constants and formulas of
paper/projection-body-fixed-points/main.tex (version 1).

All projection bodies are computed from scratch: h_{Pi K}(u) = vol_{d-1}(K|u^perp)
either as the area of the convex hull of the projected vertices (d = 3) or by
Cauchy's formula h_{Pi P}(u) = 1/2 sum_F |F| |<u, n_F>| over the facets of a
polytope found by qhull (any d).  Nothing below uses the paper's zonotope or
generating-measure formulas, except where that formula is the object tested.

(1) product formula Pi(K1 x K2) = |K2| Pi K1 x |K1| Pi K2, with the d_i = 1
    convention Pi[alpha,beta] = [-1,1]; non-symmetric factors; d = 2,3,4.
(2) prism: Pi(C x [-h,h]) = diag(4hR, |C|/h)(C x [-h,h]),
    Pi^2(C x [-h,h]) = 16 h |C| (C x [-h,h]).
(3) cylinder: Pi K0 = diag(4,4,pi) K0 (projection areas of B^2 x [-1,1]).
(4) generating measure of Pi Z(mu) in R^3: h = 2 iint |<u, v x w>| dmu dmu
    (random zonotopes; the ball, where it must give pi).
(5) projection lemma (Lemma 4.5): random symmetric polytope K1 (not a zonotope),
    random symmetric polygon C' in n^perp, random n.
(6) face lemma (Lemma 4.6), exact version for zonotopes: the face of Pi L with
    normal n has generating measure s delta_{+-p1} + rho with
    Z(rho) = 4 s0 R_n (Z(nu2)|n^perp); tested through the second difference
    [h(n+ex)+h(n-ex)-2h(n)]/(2e) = h_{Z(nu~|G)}(x) of the support function of
    Pi L computed from projection areas.
(7) Case B bookkeeping identities: |C+I| = |C| + 4 a h_C(e);
    L|n^perp = Pi Z|n^perp + t R_n C + [-tae, tae], t = 4 h_Z(n);
    L_2|n^perp = Pi Z|n^perp + t R_n C;  h_{C''}(e) = t a;
    |sigma R_n C + [-tae,tae]| = sigma^2 |C| + 4 t a sigma h_C(e).
"""
import itertools
import math
import numpy as np
from scipy.spatial import ConvexHull

rng = np.random.default_rng(20261209)
out = []


def say(*a):
    s = " ".join(str(x) for x in a)
    print(s)
    out.append(s)


def unit(v):
    return v / np.linalg.norm(v)


def facets(V):
    """Facets of conv(V) in R^d: list of (unit normal, (d-1)-volume)."""
    hull = ConvexHull(V)
    d = V.shape[1]
    groups = {}
    for simp, eq in zip(hull.simplices, hull.equations):
        n = eq[:d]
        P = V[simp]
        E = P[1:] - P[0]
        vol = np.sqrt(max(np.linalg.det(E @ E.T), 0.0)) / math.factorial(d - 1)
        key = tuple(np.round(n, 9))
        if key in groups:
            groups[key][1] += vol
        else:
            groups[key] = [n, vol]
    return [(g[0], g[1]) for g in groups.values()]


def hPi_cauchy(F, u):
    return 0.5 * sum(a * abs(np.dot(u, n)) for n, a in F)


def volume(V):
    return ConvexHull(V).volume


def hPi_1d(u):
    return abs(u)


def poly2d(m, sym=False):
    t = np.sort(rng.uniform(0, 2 * np.pi, m))
    r = rng.uniform(0.5, 2.0, m)
    P = np.c_[r * np.cos(t), r * np.sin(t)] + (0 if sym else rng.normal(size=2) * 0.2)
    if sym:
        P = np.r_[P, -P]
    return P[ConvexHull(P).vertices]


def poly3d(m, sym=False):
    P = rng.normal(size=(m, 3))
    if sym:
        P = np.r_[P, -P]
    return P[ConvexHull(P).vertices]


def product(V1, V2):
    return np.array([np.r_[a, b] for a in V1 for b in V2])


# ---------------------------------------------------------------- (1)
say("(1) product formula, d_i = 1 convention Pi[alpha,beta] = [-1,1]")
worst = 0.0
cases = []
for trial in range(4):
    # d1 = 2, d2 = 1 (non-symmetric polygon times non-centred segment)
    V1 = poly2d(7)
    al, be = sorted(rng.uniform(-1, 2, 2))
    V2 = np.array([[al], [be]])
    cases.append(("polygon x segment (R^3)", V1, V2, 2, 1))
    # d1 = 1, d2 = 3
    V1b = np.array([[rng.uniform(-2, -0.1)], [rng.uniform(0.1, 2)]])
    V2b = poly3d(9)
    cases.append(("segment x polytope (R^4)", V1b, V2b, 1, 3))
    # d1 = 2, d2 = 2
    cases.append(("polygon x polygon (R^4)", poly2d(6), poly2d(5), 2, 2))
    # d1 = d2 = 1
    cases.append(("segment x segment (R^2)", np.array([[al], [be]]), np.array([[-0.3], [1.7]]), 1, 1))
for name, V1, V2, d1, d2 in cases:
    V = product(V1, V2)
    F = facets(V)
    vol1 = volume(V1) if d1 > 1 else float(V1.max() - V1.min())
    vol2 = volume(V2) if d2 > 1 else float(V2.max() - V2.min())
    F1 = facets(V1) if d1 > 1 else None
    F2 = facets(V2) if d2 > 1 else None
    err = 0.0
    for _ in range(40):
        u = unit(rng.normal(size=d1 + d2))
        lhs = hPi_cauchy(F, u)
        h1 = hPi_cauchy(F1, u[:d1]) if d1 > 1 else hPi_1d(u[0])
        h2 = hPi_cauchy(F2, u[d1:]) if d2 > 1 else hPi_1d(u[d1])
        rhs = vol2 * h1 + vol1 * h2
        err = max(err, abs(lhs - rhs) / abs(lhs))
    worst = max(worst, err)
say("   max relative error over", len(cases), "products x 40 directions:", f"{worst:.2e}")

# ---------------------------------------------------------------- (2)
say("(2) prism C x [-h,h]: Pi = diag(4hR,|C|/h) K and Pi^2 = 16 h |C| K")
R = np.array([[0.0, -1.0], [1.0, 0.0]])
worst1 = worst2 = 0.0
for trial in range(5):
    C = poly2d(5, sym=True)
    h = rng.uniform(0.3, 2.0)
    areaC = volume(C)
    K = product(C, np.array([[-h], [h]]))
    FK = facets(K)
    M = np.zeros((3, 3)); M[:2, :2] = 4 * h * R; M[2, 2] = areaC / h
    TK = K @ M.T
    # Pi K as a polytope: it is a zonotope sum over facet pairs |F| [-n_F, n_F];
    # here we only use its support function, and build Pi K from it as conv of
    # the Minkowski sum of the segments to apply Pi a second time.
    pairs = {}
    for n, a in FK:
        key = tuple(np.round(n if (n[np.argmax(abs(n))] > 0) else -n, 9))
        pairs[key] = (np.array(key), a)
    segs = [a * n for n, a in pairs.values()]
    PK = np.array([sum(s * e for s, e in zip(signs, segs)) for signs in itertools.product([-1, 1], repeat=len(segs))])
    PK = PK[ConvexHull(PK).vertices]
    FPK = facets(PK)
    for _ in range(60):
        u = unit(rng.normal(size=3))
        lhs = hPi_cauchy(FK, u)
        rhs = max(TK @ u)
        worst1 = max(worst1, abs(lhs - rhs) / lhs)
        lhs2 = hPi_cauchy(FPK, u)
        rhs2 = 16 * h * areaC * max(K @ u)
        worst2 = max(worst2, abs(lhs2 - rhs2) / lhs2)
say(f"   Pi K = diag(4hR,|C|/h)K: max rel err {worst1:.2e};  Pi^2 K = 16h|C| K: max rel err {worst2:.2e}")
# cube: Pi Q = 4Q, Pi^2 Q = 64 Q, P(Q) = 8
Q = np.array(list(itertools.product([-1, 1], repeat=3)), float)
FQ = facets(Q)
u = unit(rng.normal(size=3))
say(f"   cube: h_PiQ(u)/h_Q(u) = {hPi_cauchy(FQ, u) / max(Q @ u):.12f} (expect 4)")

# ---------------------------------------------------------------- (3)
say("(3) cylinder K0 = B^2 x [-1,1]: Pi K0 = diag(4,4,pi) K0 (T0 = diag(4,4,pi))")
ph = np.linspace(0, 2 * np.pi, 20000, endpoint=False)
circ = np.c_[np.cos(ph), np.sin(ph)]
K0 = np.r_[np.c_[circ, np.ones(len(ph))], np.c_[circ, -np.ones(len(ph))]]
worst = 0.0
for _ in range(30):
    u = unit(rng.normal(size=3))
    b1 = unit(np.cross(u, rng.normal(size=3))); b2 = np.cross(u, b1)
    P2 = np.c_[K0 @ b1, K0 @ b2]
    area = ConvexHull(P2).volume
    pred = 4 * np.hypot(u[0], u[1]) + np.pi * abs(u[2])      # = h_{K0}(T0 u)
    worst = max(worst, abs(area - pred) / pred)
say(f"   max rel err of |K0|u^perp| vs h_K0(diag(4,4,pi)u): {worst:.2e} (polygonal circles, 20000 vertices)")
say(f"   P(K0) = |Pi K0|/|K0|^2 = {(16*np.pi*2*np.pi)/(2*np.pi)**2:.12f}, P(B^3) = 3pi^2/4 = {3*np.pi**2/4:.6f}")

# ---------------------------------------------------------------- (4)
say("(4) generating measure of Pi Z(mu): h_{Pi Z}(u) = 2 iint |<u, v x w>| dmu dmu")
worst = 0.0
for trial in range(5):
    A = rng.normal(size=(6, 3))
    Zv = np.array([sum(s * a for s, a in zip(signs, A)) for signs in itertools.product([-1, 1], repeat=6)])
    mu_pts, mu_w = [], []
    for a in A:                       # mu = sum |a| delta_{+-a/|a|}, delta_{+-p} = (delta_p + delta_-p)/2
        for s in (1, -1):
            mu_pts.append(s * unit(a)); mu_w.append(np.linalg.norm(a) / 2)
    mu_pts = np.array(mu_pts); mu_w = np.array(mu_w)
    for _ in range(30):
        u = unit(rng.normal(size=3))
        b1 = unit(np.cross(u, rng.normal(size=3))); b2 = np.cross(u, b1)
        area = ConvexHull(np.c_[Zv @ b1, Zv @ b2]).volume
        cr = np.cross(mu_pts[:, None, :], mu_pts[None, :, :])
        val = 2 * np.sum(mu_w[:, None] * mu_w[None, :] * np.abs(cr @ u))
        worst = max(worst, abs(area - val) / area)
say(f"   random zonotopes (6 generators): max rel err {worst:.2e}")
# ball: mu = sigma/(2 pi) (h_{Z(mu)} = 1); 2 iint = 8 E|det(u,v,w)| over uniform v,w, must be pi
Nmc = 2_000_000
v = rng.normal(size=(Nmc, 3)); v /= np.linalg.norm(v, axis=1)[:, None]
w = rng.normal(size=(Nmc, 3)); w /= np.linalg.norm(w, axis=1)[:, None]
u = np.array([0.3, -0.5, 0.8]); u /= np.linalg.norm(u)
val = 8 * np.mean(np.abs(np.cross(v, w) @ u))
say(f"   ball: 2 iint |<u,v x w>| dmu dmu = {val:.4f} (Monte Carlo, 2e6 pairs; exact pi = {np.pi:.4f})")
disc = 2 * (1 / 16) * 2 * np.pi * 4       # 2 iint |v x w| d(lam_E/4)^2 = 2/16 * 2pi * int_0^{2pi}|sin|
say(f"   unit disc Z(lam_E/4): area formula of Lemma 2.4(a) gives {disc:.12f} (exact pi)")

# ---------------------------------------------------------------- (5)
say("(5) projection lemma: Pi(K1+C')|n^perp = Pi K1|n^perp + 4 h_K1(n) R_n C'")
worst = 0.0
for trial in range(6):
    n = unit(rng.normal(size=3))
    b1 = unit(np.cross(n, rng.normal(size=3))); b2 = np.cross(n, b1)
    K1 = poly3d(6, sym=True)
    C2 = poly2d(4, sym=True)
    Cp = np.array([x * b1 + y * b2 for x, y in C2])
    S = np.array([a + c for a in K1 for c in Cp])
    hK1n = max(K1 @ n)
    for _ in range(25):
        ang = rng.uniform(0, 2 * np.pi)
        x = np.cos(ang) * b1 + np.sin(ang) * b2
        c1 = unit(np.cross(x, n)); c2 = np.cross(x, c1)
        lhs = ConvexHull(np.c_[S @ c1, S @ c2]).volume
        a1 = ConvexHull(np.c_[K1 @ c1, K1 @ c2]).volume
        RnInv_x = -np.cross(n, x)                     # R_n y = n x y, R_n^{-1} x = -n x x
        rhs = a1 + 4 * hK1n * max(Cp @ RnInv_x)
        worst = max(worst, abs(lhs - rhs) / lhs)
say(f"   max rel err {worst:.2e} (6 random K1, C', n; 25 directions each)")


# ---------------------------------------------------------------- (6)
def zono_vertices(G):
    return np.array([sum(s * g for s, g in zip(signs, G)) for signs in itertools.product([-1, 1], repeat=len(G))])


def hPi_zono(Zv, u):
    """h_{Pi Z}(u) for u not necessarily unit: |u| * area(Z|u^perp)."""
    nu = np.linalg.norm(u); uu = u / nu
    b1 = unit(np.cross(uu, [0.3, 0.7, -0.2] if abs(uu[2]) > 0.9 else [0, 0, 1])); b2 = np.cross(uu, b1)
    return nu * ConvexHull(np.c_[Zv @ b1, Zv @ b2]).volume


say("(6) face lemma (exact zonotope version): second differences of h_{Pi L} at n")
worst = 0.0
for trial in range(5):
    n = unit(rng.normal(size=3))
    p1 = unit(np.cross(n, rng.normal(size=3)))          # pole of l1; l1 = p1^perp contains n
    q = np.cross(p1, n)                                 # n, q span the plane of l1
    s0 = rng.uniform(0.5, 2)
    G1 = [rng.uniform(0.2, 1) * (np.cos(t) * n + np.sin(t) * q) for t in rng.uniform(0.2, 2.9, 3)]
    G2 = list(rng.normal(size=(4, 3)))
    G = [s0 * n] + G1 + G2
    Lv = zono_vertices(G)
    # predicted atom mass at +-p1: |Z(nu1)| + 4 s0 int |n x w| dnu1  (nu1 = sum |g| delta_{+-g/|g|})
    zon1 = 4 * sum(abs(np.dot(np.cross(a, b), p1)) for a, b in itertools.combinations(G1, 2))
    s_pred = zon1 + 4 * s0 * sum(np.linalg.norm(np.cross(n, g)) for g in G1)
    h0 = hPi_zono(Lv, n)
    eps = 1e-6
    b1 = unit(np.cross(n, rng.normal(size=3))); b2 = np.cross(n, b1)
    for _ in range(12):
        ang = rng.uniform(0, 2 * np.pi)
        x = np.cos(ang) * b1 + np.sin(ang) * b2
        sd = (hPi_zono(Lv, n + eps * x) + hPi_zono(Lv, n - eps * x) - 2 * h0) / (2 * eps)
        # Z(rho) = 4 s0 R_n(Z(nu2)|n^perp): h(x) = 4 s0 h_{Z(nu2)}(R_n^{-1} x) = 4 s0 sum |<g, n x x>|
        pred = s_pred * abs(np.dot(x, p1)) + 4 * s0 * sum(abs(np.dot(g, np.cross(n, x))) for g in G2)
        worst = max(worst, abs(sd - pred) / pred)
say(f"   max rel err of face support (finite differences, eps=1e-6): {worst:.2e}")

# ---------------------------------------------------------------- (7)
say("(7) Case B bookkeeping identities (n = e3, w in n^perp, I = [-aw,aw])")
n = np.array([0.0, 0.0, 1.0])
worstA = worstB = worstC = worstD = worstE = 0.0
for trial in range(5):
    Gz = list(rng.normal(size=(5, 3)))
    Zv = zono_vertices(Gz)
    th = rng.uniform(0, np.pi)
    w = np.array([np.cos(th), np.sin(th), 0.0]); e = np.cross(n, w)   # e in G, e orthogonal to w
    a = rng.uniform(0.2, 1.5)
    C2 = poly2d(5, sym=True)
    C = np.c_[C2, np.zeros(len(C2))]
    areaC = volume(C2)
    hCe = max(C @ e)
    CI = np.array([c + s * a * w for c in C for s in (-1, 1)])
    areaCI = ConvexHull(CI[:, :2]).volume
    worstA = max(worstA, abs(areaCI - (areaC + 4 * a * hCe)) / areaCI)
    K = np.array([z + c for z in Zv for c in CI])
    hZn = max(Zv @ n); t = 4 * hZn
    ZC = np.array([z + c for z in Zv for c in C])
    for _ in range(15):
        ang = rng.uniform(0, 2 * np.pi)
        x = np.array([np.cos(ang), np.sin(ang), 0.0])
        hL = hPi_zono(K, x)                                   # h_L(x) = h_{L|n^perp}(x)
        hPiZ = hPi_zono(Zv, x)
        RnInv_x = -np.cross(n, x)
        pred = hPiZ + t * max(C @ RnInv_x) + t * a * abs(np.dot(e, x))
        worstB = max(worstB, abs(hL - pred) / hL)
        hL2 = hPi_zono(ZC, x)                                 # L_2|n^perp = Pi(Z+C)|n^perp
        pred2 = hPiZ + t * max(C @ RnInv_x)
        worstC = max(worstC, abs(hL2 - pred2) / hL2)
    # C'' = 4a R_w (Z|w^perp): h_{C''}(e) = 4a h_Z(R_w^{-1} e) = 4a h_Z(-w x e)
    hCpp_e = 4 * a * max(Zv @ (-np.cross(w, e)))
    worstD = max(worstD, abs(hCpp_e - t * a) / (t * a))
    sig = rng.uniform(0.5, 3)
    RnC = C @ np.array([[0, 1, 0], [-1, 0, 0], [0, 0, 1.0]])  # rotation by pi/2 about e3 (rows: C R^T)
    S = np.array([sig * c + s * t * a * e for c in RnC for s in (-1, 1)])
    areaS = ConvexHull(S[:, :2]).volume
    worstE = max(worstE, abs(areaS - (sig ** 2 * areaC + 4 * t * a * sig * hCe)) / areaS)
say(f"   |C+I| = |C|+4a h_C(e): {worstA:.1e};  L|n^perp = PiZ|n^perp + tR_nC + [-tae,tae]: {worstB:.1e}")
say(f"   L_2|n^perp = PiZ|n^perp + tR_nC: {worstC:.1e};  h_C''(e) = ta: {worstD:.1e};  area identity: {worstE:.1e}")

# Remark 4.? (R4): predicted face radius for t = 0.3
tt = 0.3
say(f"(8) Remark R4: 4 pi t^2 (pi+4t) at t=0.3 = {4*np.pi*tt**2*(np.pi+4*tt):.4f} (paper: 4.91); "
    f"h_Pi2K(e3) = pi(pi+4t)^2 = {np.pi*(np.pi+4*tt)**2:.4f}")

with open(__file__.replace(".py", ".txt"), "w") as fh:
    fh.write("\n".join(out) + "\n")
