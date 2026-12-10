"""Independent checks of Lemma 2.2, Remark 2.5, identity (1.2) of Theorem A, and Corollary 2.7(b),(c).

(1) Lemma 2.2 on the tilted double cone K = conv(D u {+p,-p}) in R^3, D the unit disc in {x3 = 0}, p = (p1, p2, 1).
    Its gauge has the closed form g(x) = |x3| + |x' - x3 p'|, so A(theta) = (1/2) int_{S_theta} g^{-2} is a 1-d integral,
    evaluated here in 40-digit arithmetic with the kinks of the integrand as breakpoints.  One-sided derivatives are
    obtained by Richardson extrapolation of difference quotients.
    At u = e3 every xi in S_u is a ridge point; N(xi) = {(xi', s): s in [-1 - <xi',p'>, 1 - <xi',p'>]}, so omega = 2,
    mbar = -<xi',p'>, rho = 1 and Lemma 2.2 predicts A'(e3; w) = -pi <w,p'> - 4|w| (both terms nonzero).
    At a generic u the ridge meets S_u in two points only, and Lemma 2.2 predicts a two-sided derivative
    int rho^3 <xi,w> <grad g(xi), u> d sigma_u, which is evaluated independently by quadrature.
(2) Remark 2.5: section areas of the cube computed by clipping, against (4-|eps|) sqrt(2+eps^2) and slopes -2, -2.
(3) Identity (1.2) on an ellipsoid (smooth; b_u != 0): F(E,u) = h u - (h/A) b_u must be the point D^2 u / |D u|.
(4) Identity (1.2) in the plane (the proof of Lemma 2.2 and Theorem 2.4 does not use n >= 3; sigma_u is then counting
    measure on S_u = {+-xi}): affine images of the regular hexagon are non-smooth solutions of the planar (BP5); for every
    edge the formula must reproduce the edge exactly, including b_u != 0.
(5) Corollary 2.7(b),(c): the faces produced by the two constructions are segments, checked by brute force.
Run: python3 kink_check.py > kink_check.txt
"""
import numpy as np
import mpmath as mp

mp.mp.dps = 40
out = []


def say(s=""):
    print(s, flush=True)
    out.append(s)


# ---------------------------------------------------------------- (1) tilted double cone
P1, P2 = mp.mpf("0.35"), mp.mpf("-0.2")


def gauge_dc(x):
    x1, x2, x3 = x
    return abs(x3) + mp.sqrt((x1 - x3 * P1) ** 2 + (x2 - x3 * P2) ** 2)


def onb(theta):
    t = mp.matrix(theta) / mp.norm(mp.matrix(theta))
    a = mp.matrix([1, 0, 0]) if abs(t[0]) < mp.mpf("0.9") else mp.matrix([0, 1, 0])
    e1 = a - (a.T * t)[0] * t
    e1 = e1 / mp.norm(e1)
    e2 = mp.matrix([t[1] * e1[2] - t[2] * e1[1], t[2] * e1[0] - t[0] * e1[2], t[0] * e1[1] - t[1] * e1[0]])
    return t, e1, e2


def A_dc(x):
    """A(x) = |x|^{-1} vol_2(K cap x^perp), x != 0."""
    t, e1, e2 = onb(x)

    def xi(ph):
        return [mp.cos(ph) * e1[i] + mp.sin(ph) * e2[i] for i in range(3)]

    # kinks: xi3 = 0, i.e. cos(ph) e1[2] + sin(ph) e2[2] = 0
    ph0 = mp.atan2(-e1[2], e2[2])
    pts = sorted({float(mp.fmod(ph0 + k * mp.pi, 2 * mp.pi)) for k in range(-2, 3)})
    pts = [mp.mpf(0)] + [mp.mpf(p) for p in pts if 0 < p < float(2 * mp.pi)] + [2 * mp.pi]
    val = mp.quad(lambda ph: gauge_dc(xi(ph)) ** -2, pts)
    return val / 2 / mp.norm(mp.matrix(x))


def one_sided(fun, u, w, hs=(mp.mpf("1e-3"), mp.mpf("5e-4"), mp.mpf("2.5e-4"), mp.mpf("1.25e-4"))):
    f0 = fun(u)
    q = [(fun([u[i] + h * w[i] for i in range(3)]) - f0) / h for h in hs]
    # Richardson for q(h) = d + c1 h + c2 h^2 + ..., h halving
    T = [q]
    for k in range(1, len(q)):
        prev = T[-1]
        T.append([(2 ** k * prev[i + 1] - prev[i]) / (2 ** k - 1) for i in range(len(prev) - 1)])
    return T[-1][0], abs(T[-1][0] - T[-2][-1])


say("(1) Lemma 2.2 on the tilted double cone conv(D u {+-p}), p = (0.35, -0.2, 1), D = unit disc in x3 = 0")
u = [mp.mpf(0), mp.mpf(0), mp.mpf(1)]
for w in ([1, 0, 0], [0, 1, 0], [mp.mpf("0.6"), mp.mpf("-0.8"), 0], [mp.mpf("-0.28"), mp.mpf("0.96"), 0]):
    w = [mp.mpf(c) for c in w]
    d_num, err = one_sided(A_dc, u, w)
    nw = mp.sqrt(w[0] ** 2 + w[1] ** 2)
    pred = -mp.pi * (w[0] * P1 + w[1] * P2) - 4 * nw
    say(f"  u=e3 w=({float(w[0]):+.2f},{float(w[1]):+.2f},0): finite-difference A'(u;w) = {mp.nstr(d_num, 14)} "
        f"(extrapolation spread {mp.nstr(err, 2)}), Lemma 2.2: -pi<w,p'> - 4|w| = {mp.nstr(pred, 14)}, "
        f"diff {mp.nstr(abs(d_num - pred), 2)}")
w = [mp.mpf(1), 0, 0]
dp, _ = one_sided(A_dc, u, w)
dm, _ = one_sided(A_dc, u, [-c for c in w])
say(f"  kink sum A'(e3;e1) + A'(e3;-e1) = {mp.nstr(dp + dm, 14)}  (Lemma 2.2: -h_Z(e1) = -8)")


def grad_g(x):
    x1, x2, x3 = x
    q1, q2 = x1 - x3 * P1, x2 - x3 * P2
    nq = mp.sqrt(q1 ** 2 + q2 ** 2)
    s = mp.sign(x3)
    return [q1 / nq, q2 / nq, s - (q1 * P1 + q2 * P2) / nq]


def lemma_generic(u, w):
    t, e1, e2 = onb(u)

    def integrand(ph):
        x = [mp.cos(ph) * e1[i] + mp.sin(ph) * e2[i] for i in range(3)]
        g = gauge_dc(x)
        gr = grad_g(x)
        mb = sum(gr[i] * t[i] for i in range(3))
        return g ** -3 * sum(x[i] * w[i] for i in range(3)) * mb

    ph0 = mp.atan2(-e1[2], e2[2])
    pts = sorted({float(mp.fmod(ph0 + k * mp.pi, 2 * mp.pi)) for k in range(-2, 3)})
    pts = [mp.mpf(0)] + [mp.mpf(p) for p in pts if 0 < p < float(2 * mp.pi)] + [2 * mp.pi]
    return mp.quad(integrand, pts)


ug = [mp.mpf("0.3"), mp.mpf("0.5"), mp.mpf("0.81")]
ug = [c / mp.sqrt(sum(cc ** 2 for cc in ug)) for c in ug]
tg, e1g, e2g = onb(ug)
for wv in (e1g, e2g):
    w = [wv[i] for i in range(3)]
    dp, errp = one_sided(A_dc, ug, w)
    dm, errm = one_sided(A_dc, ug, [-c for c in w])
    pred = lemma_generic(ug, w)
    say(f"  generic u: A'(u;w) = {mp.nstr(dp, 14)}, -A'(u;-w) = {mp.nstr(-dm, 14)}, Lemma 2.2 = {mp.nstr(pred, 14)}, "
        f"max diff {mp.nstr(max(abs(dp - pred), abs(dm + pred)), 2)}")


# ---------------------------------------------------------------- (2) cube, Remark 2.5
def section_area_polytope(V, E, theta):
    """Area of conv(V) cap theta^perp for a polytope with vertex array V and edge list E (3-d)."""
    th = theta / np.linalg.norm(theta)
    d = V @ th
    pts = [V[i] for i in range(len(V)) if abs(d[i]) < 1e-15]
    for i, j in E:
        if d[i] * d[j] < 0:
            s = d[i] / (d[i] - d[j])
            pts.append(V[i] + s * (V[j] - V[i]))
    P = np.array(pts)
    a = np.array([1.0, 0, 0]) if abs(th[0]) < 0.9 else np.array([0, 1.0, 0])
    b1 = a - (a @ th) * th
    b1 /= np.linalg.norm(b1)
    b2 = np.cross(th, b1)
    xy = np.stack([P @ b1, P @ b2], 1)
    c = xy.mean(0)
    ang = np.arctan2(xy[:, 1] - c[1], xy[:, 0] - c[0])
    xy = xy[np.argsort(ang)]
    x, y = xy[:, 0], xy[:, 1]
    return 0.5 * abs(np.dot(x, np.roll(y, -1)) - np.dot(y, np.roll(x, -1)))


Vc = np.array([[sx, sy, sz] for sx in (-1, 1) for sy in (-1, 1) for sz in (-1, 1)], float)
Ec = [(i, j) for i in range(8) for j in range(i + 1, 8) if np.sum(np.abs(Vc[i] - Vc[j])) == 2]
say()
say("(2) Remark 2.5: cube [-1,1]^3, u = (1,1,0)/sqrt2, theta_t = u cos t + e3 sin t")
uc = np.array([1, 1, 0]) / np.sqrt(2)
e3 = np.array([0, 0, 1.0])
mx = 0
for t in (-0.3, -0.1, -0.01, 0.0, 0.01, 0.1, 0.3):
    th = uc * np.cos(t) + e3 * np.sin(t)
    eps = np.sqrt(2) * np.tan(t)
    exact = (4 - abs(eps)) * np.sqrt(2 + eps ** 2)
    mx = max(mx, abs(section_area_polytope(Vc, Ec, th) - exact))
say(f"  max |clipped section area - (4-|eps|)sqrt(2+eps^2)| over t in [-0.3,0.3]: {mx:.1e}")
for sgn in (1, -1):
    hs = [1e-3, 5e-4, 2.5e-4]
    q = [(section_area_polytope(Vc, Ec, uc * np.cos(sgn * h) + e3 * np.sin(sgn * h)) - section_area_polytope(Vc, Ec, uc)) / h
         for h in hs]
    r1 = [2 * q[i + 1] - q[i] for i in range(2)]
    say(f"  one-sided slope in direction {'+' if sgn > 0 else '-'}e3: {(4 * r1[1] - r1[0]) / 3:.10f}")
phi0 = np.arctan(1 / np.sqrt(2))
from scipy.integrate import quad as squad
hz = 2 * squad(lambda ph: abs(np.sin(ph)) * (np.sqrt(2) / np.cos(ph)) ** 3 * np.sqrt(2), -phi0, phi0)[0]
say(f"  h_Z(e3) = int |<xi,e3>| rho^3 omega over the two edges = {hz:.12f} (kink sum -h_Z = -4 claimed)")

# ---------------------------------------------------------------- (3) ellipsoid
say()
say("(3) identity (1.2) on the ellipsoid diag(1.0, 1.7, 0.6) B^3 (smooth, b_u != 0)")
D = np.diag([1.0, 1.7, 0.6])
Di = np.linalg.inv(D)
rng = np.random.default_rng(5)
xg, wg = np.polynomial.legendre.leggauss(400)
phq = np.pi * (xg + 1)
wq = np.pi * wg
worst = 0
for _ in range(5):
    uu = rng.normal(size=3)
    uu /= np.linalg.norm(uu)
    a = np.array([1.0, 0, 0]) if abs(uu[0]) < 0.9 else np.array([0, 1.0, 0])
    f1 = a - (a @ uu) * uu
    f1 /= np.linalg.norm(f1)
    f2 = np.cross(uu, f1)
    XI = np.outer(np.cos(phq), f1) + np.outer(np.sin(phq), f2)
    gx = np.linalg.norm(XI @ Di, axis=1)
    rho = 1 / gx
    grad = (XI @ Di @ Di) / gx[:, None]
    mbar = grad @ uu
    bu = ((rho ** 3 * mbar * wq)[:, None] * XI).sum(0)
    A = 0.5 * np.sum(rho ** 2 * wq)
    h = np.linalg.norm(D @ uu)
    F = h * uu - (h / A) * bu
    exact = D @ D @ uu / h
    worst = max(worst, np.max(np.abs(F - exact)), abs(A - np.pi * np.prod(np.diag(D)) / h))
say(f"  max deviation of h u - (h/A) b_u from the support point, and of A from pi det(D)/|Du|, over 5 directions: {worst:.1e}")

# ---------------------------------------------------------------- (4) planar: affine-regular hexagons
say()
say("(4) identity (1.2) in the plane for affine images of the regular hexagon (planar solutions with corners)")


def check_polygon(V):
    """V: vertices (counter-clockwise) of an origin-symmetric polygon.  For every edge normal u: compare the edge with
    h u + (h/A)(Z/2 - b), where S_u = {+-xi}, xi a unit vector orthogonal to u, sigma_u = counting measure."""
    m = len(V)
    worst = 0.0
    for i in range(m):
        a, b = V[i], V[(i + 1) % m]
        nrm = np.array([b[1] - a[1], a[0] - b[0]])
        uu = nrm / np.linalg.norm(nrm)
        h = a @ uu
        xi = np.array([-uu[1], uu[0]])
        tot_Z, bvec, A = 0.0, np.zeros(2), 0.0
        for s in (1, -1):
            x = s * xi
            # boundary point rho(x) x: intersect the ray with the polygon
            best = None
            for k in range(m):
                p, q = V[k], V[(k + 1) % m]
                M = np.array([x, p - q]).T
                if abs(np.linalg.det(M)) < 1e-14:
                    continue
                lam, mu = np.linalg.solve(M, p)
                if lam > 0 and -1e-12 <= mu <= 1 + 1e-12:
                    best = lam if best is None else min(best, lam)
            rho = best
            P = rho * x
            # normalised normals at P: normals of the edges containing P
            ys = []
            for k in range(m):
                p, q = V[k], V[(k + 1) % m]
                d = q - p
                cr = d[0] * (P - p)[1] - d[1] * (P - p)[0]
                tpar = (P - p) @ d / (d @ d)
                if abs(cr) < 1e-12 and -1e-12 <= tpar <= 1 + 1e-12:
                    nn = np.array([q[1] - p[1], p[0] - q[0]])
                    ys.append(nn / (nn @ P))
            ys = np.array(ys)
            mp_, mm_ = (ys @ uu).max(), (ys @ uu).min()
            omega, mbar = mp_ - mm_, (mp_ + mm_) / 2
            A += rho  # A = (1/(n-1)) sum rho^{n-1} with n = 2
            tot_Z += rho ** 2 * omega  # h_Z(xi) = sum |<x,xi>| rho^2 omega = sum rho^2 omega
            bvec += rho ** 2 * mbar * x
        lo = h * uu + (h / A) * (-0.5 * tot_Z * xi - bvec)
        hi = h * uu + (h / A) * (0.5 * tot_Z * xi - bvec)
        e1, e2 = sorted([a, b], key=lambda v: v @ xi)
        worst = max(worst, np.max(np.abs(lo - e1)), np.max(np.abs(hi - e2)))
    return worst


hexv = np.array([[np.cos(k * np.pi / 3), np.sin(k * np.pi / 3)] for k in range(6)])
say(f"  regular hexagon: max deviation over the 6 edges = {check_polygon(hexv):.1e}")
for seed in range(3):
    T = np.random.default_rng(seed).normal(size=(2, 2))
    if np.linalg.det(T) < 0:
        T[:, 0] *= -1
    say(f"  affine image (seed {seed}, det {np.linalg.det(T):.3f}): max deviation = {check_polygon(hexv @ T.T):.1e}")
sq = np.array([[1, 1], [-1, 1], [-1, -1], [1, -1]], float)
say(f"  control, the square (not a solution): max deviation = {check_polygon(sq):.3f}")

# ---------------------------------------------------------------- (5) Corollary 2.7(b),(c)
say()
say("(5) Corollary 2.7(b),(c): brute-force faces of the constructed directions")
rng = np.random.default_rng(7)
tt = np.linspace(0, 2 * np.pi, 20001)[:-1]
Bpts = np.stack([np.cos(tt), np.sin(tt) * 0.6], 1)
Bpts = Bpts / (np.abs(Bpts[:, :1]) ** 3 + np.abs(Bpts[:, 1:]) ** 3) ** (1 / 3)  # boundary of an l_3-type disc
nu = np.array([0.2, -0.1, 1.0])
nu /= np.linalg.norm(nu)
f1 = np.array([1.0, 0, 0]) - nu[0] * nu
f1 /= np.linalg.norm(f1)
f2 = np.cross(nu, f1)
B3 = Bpts[:, :1] * f1 + Bpts[:, 1:] * f2  # B in H = nu^perp
p = np.array([0.4, 0.3, 0.9])
ok_b = True
for _ in range(5):
    ang = rng.uniform(0, 2 * np.pi)
    w = np.cos(ang) * f1 + np.sin(ang) * f2
    hB = np.max(B3 @ w)
    s = (hB - w @ p) / (nu @ p)
    uu = w + s * nu
    vmax = max(np.max(B3 @ uu), p @ uu, -p @ uu)
    ok_b &= bool(abs(p @ uu - vmax) < 1e-12 and abs(np.max(B3 @ uu) - vmax) < 1e-12 and -p @ uu < vmax - 0.1)
say(f"  (b) double cone over an l_3-type disc, apex p = (0.4,0.3,0.9), H = nu^perp tilted: maximizers of <w+s nu,.> "
    f"over B u {{+-p}} are a point of B and p in all 5 random tests: {ok_b}")
v = np.array([0.3, -0.5, 0.8])
ok_c = True
Pm = np.eye(3) - np.outer(nu, nu)
for _ in range(5):
    ang = rng.uniform(0, 2 * np.pi)
    w = np.cos(ang) * f1 + np.sin(ang) * f2
    # u in v^perp with P_H u = w: u = w + c nu, <u,v> = 0
    c = -(w @ v) / (nu @ v)
    uu = w + c * nu
    pts = np.vstack([B3 + v, B3 - v])
    vals = pts @ uu
    top = pts[vals > vals.max() - 1e-9]
    seg = np.ptp(top @ (v / np.linalg.norm(v)))
    ok_c &= abs(seg - 2 * np.linalg.norm(v)) < 1e-9 and abs(uu @ v) < 1e-12
say(f"  (c) cylinder B + [-v,v], v = (0.3,-0.5,0.8): for u in v^perp projecting to w the face is b + [-v,v] "
    f"(length 2|v|) in all 5 random tests: {ok_c}")

open("kink_check.txt", "w").write("\n".join(out) + "\n")
