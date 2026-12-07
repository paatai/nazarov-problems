"""Skeletons of the gradient flow of V(z) = sum_i log|z-a_i| - (N/2) log(1+|z|^2) on the Riemann sphere.

Numerical evidence only (double precision, adaptive RK45); nothing here is a proof.

Pipeline for one configuration a_1..a_N (unit vectors in R^3):
  1. critical points: in a random stereographic chart they are the solutions of conj(z) = R(z),
     R = p'/(N p - z p'), i.e. fixed points of the anti-holomorphic map z -> conj(R(z)); we take the
     fixed points of the rational map R* o R (polynomial of degree (N-1)^2+1), keep those with
     R(z) = conj(z), polish by Newton.  Maxima <=> |R'| < 1, saddles <=> |R'| > 1.
     Check: #saddles - #maxima = N - 2 (Poincare-Hopf).
  2. separatrices: traced on S^2 in R^3 with the field X = -grad_S V
        X(x) = sum_i (a_i - x (x.a_i)) / (2 (1 - x.a_i)),
     ascending ones to maxima (trapping disks), descending ones to zeros.
  3. rotation system of the skeleton K (darts ordered by their entry points on the trapping circles),
     face tracing (check: #faces = N, every face carries exactly one zero, consistent with the
     descending separatrices), canonical code of the planar map up to homeomorphism of S^2.
"""
import numpy as np
from numba import njit

# ----------------------------------------------------------------------------- geometry

def random_config(N, rng):
    x = rng.standard_normal((N, 3))
    return x / np.linalg.norm(x, axis=1)[:, None]


def rot_to_north(c):
    """Rotation matrix Q with Q c = (0,0,1)."""
    c = c / np.linalg.norm(c)
    z = np.array([0.0, 0.0, 1.0])
    v = np.cross(c, z)
    s = np.linalg.norm(v)
    cth = float(np.dot(c, z))
    if s < 1e-14:
        return np.eye(3) if cth > 0 else np.diag([1.0, -1.0, -1.0])
    vx = np.array([[0, -v[2], v[1]], [v[2], 0, -v[0]], [-v[1], v[0], 0]])
    return np.eye(3) + vx + vx @ vx * ((1 - cth) / s**2)


def to_plane(x):
    """Stereographic projection from the north pole (0,0,1): x -> z (north pole -> infinity)."""
    return (x[..., 0] + 1j * x[..., 1]) / (1.0 - x[..., 2])


def to_sphere(z):
    r2 = np.abs(z) ** 2
    return np.stack([2 * z.real / (1 + r2), 2 * z.imag / (1 + r2), (r2 - 1) / (1 + r2)], axis=-1)


@njit(cache=True)
def field(x, A, sgn):
    """sgn * X(x), X = -grad_S V (descending field), tangent to S^2 at x."""
    N = A.shape[0]
    out = np.zeros(3)
    for i in range(N):
        d = x[0] * A[i, 0] + x[1] * A[i, 1] + x[2] * A[i, 2]
        den = 2.0 * (1.0 - d)
        out[0] += (A[i, 0] - x[0] * d) / den
        out[1] += (A[i, 1] - x[1] * d) / den
        out[2] += (A[i, 2] - x[2] * d) / den
    return sgn * out


@njit(cache=True)
def unit_dir(x, A, sgn):
    f = field(x, A, sgn)
    n = np.sqrt(f[0] ** 2 + f[1] ** 2 + f[2] ** 2)
    return f / n


@njit(cache=True)
def rk5_step(x, h, A, sgn):
    k1 = unit_dir(x, A, sgn)
    k2 = unit_dir(x + h * 0.2 * k1, A, sgn)
    k3 = unit_dir(x + h * (3.0 / 40 * k1 + 9.0 / 40 * k2), A, sgn)
    k4 = unit_dir(x + h * (0.3 * k1 - 0.9 * k2 + 1.2 * k3), A, sgn)
    k5 = unit_dir(x + h * (-11.0 / 54 * k1 + 2.5 * k2 - 70.0 / 27 * k3 + 35.0 / 27 * k4), A, sgn)
    k6 = unit_dir(x + h * (1631.0 / 55296 * k1 + 175.0 / 512 * k2 + 575.0 / 13824 * k3
                           + 44275.0 / 110592 * k4 + 253.0 / 4096 * k5), A, sgn)
    y = x + h * (37.0 / 378 * k1 + 250.0 / 621 * k3 + 125.0 / 594 * k4 + 512.0 / 1771 * k6)
    return y / np.sqrt((y ** 2).sum())


@njit(cache=True)
def trace(x0, A, sgn, targets, radii, Z, max_len, tol, hmax):
    """Integrate dx/ds = sgn X/|X| (arclength) from x0 with adaptive RK45 (Cash-Karp) on S^2.
    Stop when x reaches a circle |x - targets[k]| = radii[k] (the crossing point is located by
    bisection on the last step); return (k, x_end, length, min distance to Z (points to monitor,
    e.g. other saddles), status). status 0 ok, 1 too long, 2 stalled."""
    x = x0.copy()
    xprev = x0.copy()
    s = 0.0
    h = min(hmax, 1e-3)
    hlast = 0.0
    mind = 1e9
    nT = targets.shape[0]
    nZ = Z.shape[0]
    b21 = 0.2
    b31, b32 = 3.0 / 40, 9.0 / 40
    b41, b42, b43 = 0.3, -0.9, 1.2
    b51, b52, b53, b54 = -11.0 / 54, 2.5, -70.0 / 27, 35.0 / 27
    b61, b62, b63, b64, b65 = 1631.0 / 55296, 175.0 / 512, 575.0 / 13824, 44275.0 / 110592, 253.0 / 4096
    c1, c3, c4, c6 = 37.0 / 378, 250.0 / 621, 125.0 / 594, 512.0 / 1771
    d1, d3, d4, d5, d6 = 2825.0 / 27648, 18575.0 / 48384, 13525.0 / 55296, 277.0 / 14336, 0.25
    nsteps = 0
    while s < max_len:
        nsteps += 1
        if nsteps > 2000000:
            return -1, x, s, mind, 2
        for k in range(nT):
            dx = x - targets[k]
            if dx[0] ** 2 + dx[1] ** 2 + dx[2] ** 2 < radii[k] ** 2:
                if hlast > 0.0:
                    lo, hi = 0.0, hlast
                    for _ in range(50):
                        mid = 0.5 * (lo + hi)
                        y = rk5_step(xprev, mid, A, sgn)
                        dy = y - targets[k]
                        if dy[0] ** 2 + dy[1] ** 2 + dy[2] ** 2 < radii[k] ** 2:
                            hi = mid
                        else:
                            lo = mid
                    x = rk5_step(xprev, hi, A, sgn)
                return k, x, s, mind, 0
        for k in range(nZ):
            dz = x - Z[k]
            dd = np.sqrt(dz[0] ** 2 + dz[1] ** 2 + dz[2] ** 2)
            if dd < mind:
                mind = dd
        k1 = unit_dir(x, A, sgn)
        k2 = unit_dir(x + h * b21 * k1, A, sgn)
        k3 = unit_dir(x + h * (b31 * k1 + b32 * k2), A, sgn)
        k4 = unit_dir(x + h * (b41 * k1 + b42 * k2 + b43 * k3), A, sgn)
        k5 = unit_dir(x + h * (b51 * k1 + b52 * k2 + b53 * k3 + b54 * k4), A, sgn)
        k6 = unit_dir(x + h * (b61 * k1 + b62 * k2 + b63 * k3 + b64 * k4 + b65 * k5), A, sgn)
        y5 = x + h * (c1 * k1 + c3 * k3 + c4 * k4 + c6 * k6)
        y4 = x + h * (d1 * k1 + d3 * k3 + d4 * k4 + d5 * k5 + d6 * k6)
        err = np.sqrt(((y5 - y4) ** 2).sum())
        if err <= tol * h or h < 1e-12:
            nn = np.sqrt((y5 ** 2).sum())
            xprev = x.copy()
            hlast = h
            x = y5 / nn
            s += h
            if err > 0:
                h = min(hmax, 0.9 * h * (tol * h / err) ** 0.2, 4 * h)
            else:
                h = min(hmax, 4 * h)
        else:
            h = max(0.25 * h, 0.9 * h * (tol * h / err) ** 0.25)
    return -1, x, s, mind, 1


# ----------------------------------------------------------------------------- critical points

def polyval_c(c, z):
    return np.polyval(c, z)


def chart_candidates(A, c):
    """Critical points found in the stereographic chart sending c to infinity (unit vectors)."""
    N = A.shape[0]
    Qr = rot_to_north(c)
    B = A @ Qr.T
    a = to_plane(B)
    p = np.poly(a)
    dp = np.polyder(p)
    zp = np.concatenate([dp, [0.0]])
    Qp = np.trim_zeros(np.polysub(N * p, zp), 'f')
    P = dp
    n = N - 1
    Pc = np.conj(P)[::-1]
    Qc = np.conj(Qp)[::-1]
    powP = [np.array([1.0 + 0j])]
    powQ = [np.array([1.0 + 0j])]
    for k in range(n + 1):
        powP.append(np.polymul(powP[-1], P))
        powQ.append(np.polymul(powQ[-1], Qp))
    S1 = np.array([0j]); S2 = np.array([0j])
    for k in range(n + 1):
        term = np.polymul(powP[k], powQ[n - k])
        if k < len(Pc):
            S1 = np.polyadd(S1, Pc[k] * term)
        if k < len(Qc):
            S2 = np.polyadd(S2, Qc[k] * term)
    F = np.polysub(S1, np.polymul([1.0, 0.0], S2))
    roots = np.roots(F)
    dP_ = np.polyder(P); dQ_ = np.polyder(Qp)
    out = []
    for z in roots:
        if not np.isfinite(z) or abs(z) > 1e3:
            continue
        for it in range(60):
            Pz = np.polyval(P, z); Qz = np.polyval(Qp, z)
            R = Pz / Qz
            Rp = (np.polyval(dP_, z) * Qz - Pz * np.polyval(dQ_, z)) / Qz**2
            h = R - np.conj(z)
            den = abs(Rp) ** 2 - 1
            if abs(den) < 1e-14:
                break
            delta = -(np.conj(h) + np.conj(Rp) * h) / den
            z = z + delta
            if abs(delta) < 1e-15 * (1 + abs(z)):
                break
        Pz = np.polyval(P, z); Qz = np.polyval(Qp, z)
        R = Pz / Qz
        if abs(R - np.conj(z)) < 1e-8 * (1 + abs(z)) ** 2:
            Rp = (np.polyval(dP_, z) * Qz - Pz * np.polyval(dQ_, z)) / Qz**2
            out.append((to_sphere(np.array([z]))[0] @ Qr, abs(Rp)))
    return out


def newton_from(A, x0, iters=80):
    """Newton for conj(z) = R(z) in the chart centred at x0 (x0 -> z = 0)."""
    N = A.shape[0]
    Qr = rot_to_north(-x0)
    a = to_plane(A @ Qr.T)
    p = np.poly(a); dp = np.polyder(p)
    Qp = np.trim_zeros(np.polysub(N * p, np.concatenate([dp, [0.0]])), 'f')
    P = dp; dP_ = np.polyder(P); dQ_ = np.polyder(Qp)
    z = 0j
    for it in range(iters):
        Pz = np.polyval(P, z); Qz = np.polyval(Qp, z)
        R = Pz / Qz
        Rp = (np.polyval(dP_, z) * Qz - Pz * np.polyval(dQ_, z)) / Qz**2
        h = R - np.conj(z)
        den = abs(Rp) ** 2 - 1
        if abs(den) < 1e-14 or abs(z) > 10:
            return None
        delta = -(np.conj(h) + np.conj(Rp) * h) / den
        if abs(delta) > 0.5:
            delta *= 0.5 / abs(delta)
        z = z + delta
        if abs(delta) < 1e-15 * (1 + abs(z)):
            break
    Pz = np.polyval(P, z); Qz = np.polyval(Qp, z)
    if abs(Pz / Qz - np.conj(z)) > 1e-10:
        return None
    Rp = (np.polyval(dP_, z) * Qz - Pz * np.polyval(dQ_, z)) / Qz**2
    return to_sphere(np.array([z]))[0] @ Qr, abs(Rp)


def winding_seeds(A, n=600, L=1.6):
    """Centres of grid cells (two charts) around which grad V winds nontrivially."""
    N = A.shape[0]
    out = []
    for c in (np.array([0, 0, 1.0]), np.array([0, 0, -1.0])):
        Qr = rot_to_north(c)
        a = to_plane(A @ Qr.T)
        xs = np.linspace(-L, L, n + 1)
        X, Y = np.meshgrid(xs, xs); Z = X + 1j * Y
        G = np.zeros_like(Z)
        for ai in a:
            G += 1 / (Z - ai)
        G = G - N * np.conj(Z) / (1 + abs(Z) ** 2)
        ang = np.angle(np.conj(G))
        d = lambda a1, a2: (a2 - a1 + np.pi) % (2 * np.pi) - np.pi
        w = (d(ang[:-1, :-1], ang[:-1, 1:]) + d(ang[:-1, 1:], ang[1:, 1:]) + d(ang[1:, 1:], ang[1:, :-1])
             + d(ang[1:, :-1], ang[:-1, :-1])) / (2 * np.pi)
        for i, j in zip(*np.nonzero(np.round(w))):
            zc = (xs[j] + xs[j + 1]) / 2 + 1j * (xs[i] + xs[i + 1]) / 2
            out.append(to_sphere(np.array([zc]))[0] @ Qr)
    return out


def critical_points(A, rng, tries=4):
    """All critical points of V on S^2: union over random charts of the algebraic candidates, then Newton
    from midpoints of pairs of zeros and, if needed, from winding-number grid cells.  Returns
    (X3, kind (+1 max, -1 saddle), |R'|, ok); ok iff Poincare-Hopf (#saddles - #maxima = N - 2) holds."""
    N = A.shape[0]
    found = []

    def add(x, r):
        if np.linalg.norm(field(x, A, 1.0)) > 1e-6 * (1 + 1 / np.min(np.linalg.norm(A - x, axis=1))):
            return
        if all(np.linalg.norm(x - y) > 1e-6 for y, _ in found):
            found.append((x, r))

    def check():
        kinds = np.array([1 if r < 1 else -1 for _, r in found])
        nmax = int((kinds == 1).sum()); nsad = len(found) - nmax
        return nsad - nmax == N - 2 and nmax >= 1, kinds

    for attempt in range(tries):
        while True:
            c = rng.standard_normal(3); c /= np.linalg.norm(c)
            if np.min(np.linalg.norm(A - c, axis=1)) > 0.3:
                break
        for x, r in chart_candidates(A, c):
            add(x, r)
        if attempt >= 1:
            ok, kinds = check()
            if ok:
                break
    ok, kinds = check()
    if not ok:
        for i in range(N):
            for j in range(i):
                m = A[i] + A[j]
                if np.linalg.norm(m) < 1e-9:
                    continue
                res = newton_from(A, m / np.linalg.norm(m))
                if res is not None:
                    add(*res)
        ok, kinds = check()
    if not ok:
        for x0 in winding_seeds(A):
            res = newton_from(A, x0)
            if res is not None:
                add(*res)
        ok, kinds = check()
    if not ok:
        return None, None, None, False
    X3 = np.array([x for x, _ in found])
    return X3, kinds, np.array([r for _, r in found]), True


def hessian_dirs(s, A, h=1e-5):
    """Eigen-directions of D X at a critical point s (tangent basis). Returns (lam_u, v_u, lam_s, v_s)."""
    t = np.array([1.0, 0, 0]) if abs(s[0]) < 0.9 else np.array([0, 1.0, 0])
    e1 = t - s * np.dot(t, s); e1 /= np.linalg.norm(e1)
    e2 = np.cross(s, e1)
    J = np.zeros((2, 2))
    for k, e in enumerate((e1, e2)):
        xp = np.cos(h) * s + np.sin(h) * e
        xm = np.cos(h) * s - np.sin(h) * e
        fp = field(xp, A, 1.0); fm = field(xm, A, 1.0)
        J[0, k] = np.dot(e1, fp - fm) / (2 * h)
        J[1, k] = np.dot(e2, fp - fm) / (2 * h)
    J = 0.5 * (J + J.T)
    w, V = np.linalg.eigh(J)
    vs = V[0, 0] * e1 + V[1, 0] * e2   # eigenvalue w[0] < 0 (stable for X)
    vu = V[0, 1] * e1 + V[1, 1] * e2
    return w[1], vu, w[0], vs, e1, e2


# ----------------------------------------------------------------------------- skeleton

def tangent_angle(m, x):
    t = np.array([1.0, 0, 0]) if abs(m[0]) < 0.9 else np.array([0, 1.0, 0])
    e1 = t - m * np.dot(t, m); e1 /= np.linalg.norm(e1)
    e2 = np.cross(m, e1)            # (e1, e2, m) positively oriented: counterclockwise seen from outside
    d = x - m
    return np.arctan2(np.dot(d, e2), np.dot(d, e1))


def skeleton(A, rng, eps=1e-6, tol=1e-10):
    """Compute the skeleton. Returns dict or None (failure)."""
    N = A.shape[0]
    X3, kinds, rps, ok = critical_points(A, rng)
    if not ok:
        return None
    maxima = X3[kinds == 1]
    saddles = X3[kinds == -1]
    M = maxima.shape[0]
    nS = saddles.shape[0]
    allpts = np.vstack([X3, A])
    # trapping radii for maxima and zeros
    def nearest(p, others):
        d = np.linalg.norm(others - p, axis=1)
        d = d[d > 1e-12]
        return d.min() if d.size else 2.0
    # largest (in a geometric sequence) chordal radius whose circle is crossed inward by grad V:
    # entry points on such a circle give the cyclic order of the darts at the maximum
    rmax = np.array([min(0.6, 0.45 * nearest(m, allpts)) for m in maxima])
    for k, m in enumerate(maxima):
        t = np.array([1.0, 0, 0]) if abs(m[0]) < 0.9 else np.array([0, 1.0, 0])
        e1 = t - m * np.dot(t, m); e1 /= np.linalg.norm(e1); e2 = np.cross(m, e1)
        for _ in range(60):
            okt = True
            rg = 2 * np.arcsin(min(1.0, rmax[k] / 2))
            for th in np.linspace(0, 2 * np.pi, 360, endpoint=False):
                x = np.cos(rg) * m + np.sin(rg) * (np.cos(th) * e1 + np.sin(th) * e2)
                g = -field(x, A, 1.0)
                if np.dot(g, m - x) <= 1e-9 * np.linalg.norm(g):
                    okt = False; break
            if okt:
                break
            rmax[k] *= 0.85
    rzero = np.array([min(0.05, 0.2 * nearest(a, allpts)) for a in A])
    res = dict(N=N, M=M, nS=nS, maxima=maxima, saddles=saddles, rps=rps, kinds=kinds)
    darts = []   # per saddle: (max index, entry angle) for sigma_1, sigma_2
    desc = []    # per saddle: zero index for delta_1, delta_2
    mind_all = 9.0
    for j, s in enumerate(saddles):
        lu, vu, ls, vs, e1, e2 = hessian_dirs(s, A)
        others = np.delete(saddles, j, axis=0) if nS > 1 else np.zeros((0, 3))
        dd = []
        for sg in (1.0, -1.0):
            x0 = s + sg * eps * vs; x0 /= np.linalg.norm(x0)
            k, xe, L, md, st = trace(x0, A, -1.0, maxima, rmax, others, 50.0, tol, 0.05)
            if st != 0 or k < 0:
                return None
            mind_all = min(mind_all, md)
            dd.append((k, tangent_angle(maxima[k], xe)))
        darts.append(dd)
        de = []
        for sg in (1.0, -1.0):
            x0 = s + sg * eps * vu; x0 /= np.linalg.norm(x0)
            k, xe, L, md, st = trace(x0, A, 1.0, A, rzero, others, 50.0, tol, 0.05)
            if st != 0 or k < 0:
                return None
            mind_all = min(mind_all, md)
            de.append(k)
        # which descending separatrix is on the left of the edge traversed sigma_1 -> s -> sigma_2 ?
        # traversal direction at s is -vs (from the +vs side to the -vs side); left = s x (-vs)
        left = np.cross(s, -vs)
        if np.dot(vu, left) > 0:
            desc.append((de[0], de[1]))   # (left zero, right zero)
        else:
            desc.append((de[1], de[0]))
    res['mind_saddle'] = mind_all
    # rotation system: darts numbered 2j (sigma_1 end), 2j+1 (sigma_2 end); alpha(d) = d ^ 1
    nd = 2 * nS
    vert = np.zeros(nd, dtype=int)
    ang = np.zeros(nd)
    for j in range(nS):
        for i in range(2):
            vert[2 * j + i], ang[2 * j + i] = darts[j][i]
    orders = []
    deg = np.zeros(M, dtype=int)
    for v in range(M):
        ds = [d for d in range(nd) if vert[d] == v]
        deg[v] = len(ds)
        ds.sort(key=lambda d: ang[d])
        orders.append(ds)
    mp = build_map(nd, orders, desc, N)
    res['ambiguous'] = 0
    if not mp['ok']:
        # resolve near-ties (separatrices merging along a ridge) by the zero labels of the faces:
        # clusters = maximal runs of cyclically consecutive darts with angular gaps < tie
        from itertools import permutations, product
        found = []
        for tie in (2e-2, 1e-1):
            choices = []
            for v in range(M):
                ds = orders[v]
                k = len(ds)
                if k < 2:
                    choices.append([ds]); continue
                gaps = [(ang[ds[(i + 1) % k]] - ang[ds[i]]) % (2 * np.pi) for i in range(k)]
                big = [i for i in range(k) if gaps[i] >= tie]
                if not big:
                    runs = [ds]
                else:
                    s0 = (big[0] + 1) % k
                    rot = ds[s0:] + ds[:s0]
                    g2 = gaps[s0:] + gaps[:s0]
                    runs, cur = [], [rot[0]]
                    for i in range(1, k):
                        if g2[i - 1] < tie:
                            cur.append(rot[i])
                        else:
                            runs.append(cur); cur = [rot[i]]
                    runs.append(cur)
                opts = [list(permutations(r)) for r in runs]
                vs = []
                for combo in product(*opts):
                    vs.append([d for r in combo for d in r])
                    if len(vs) > 2000:
                        break
                choices.append(vs)
            total = 1
            for c in choices:
                total *= len(c)
            if total > 20000:
                continue
            for combo in product(*choices):
                m2 = build_map(nd, list(combo), desc, N)
                if m2['ok']:
                    found.append(m2)
            if found:
                break
        if not found:
            res['labels_ok'] = False
            return res
        codes = set(f['code'] for f in found)
        res['ambiguous'] = len(codes) - 1
        mp = found[0]
    res.update(mp)
    res['deg'] = deg
    res['vert'] = vert
    res['labels_ok'] = mp['ok']
    res['loop_saddles'] = sum(1 for j in range(nS) if desc[j][0] == desc[j][1])
    res['loops'] = sum(1 for j in range(nS) if vert[2 * j] == vert[2 * j + 1])
    res['desc'] = desc
    return res


def build_map(nd, orders, desc, N):
    """Rotation system from cyclic orders; faces by phi = sigma o alpha (traverse dart d from its vertex
    along the edge, arrive at alpha(d), turn to the next dart counterclockwise: the face is on the right).
    Dart d = (saddle j, end i): traversing from the end i=0 the right side carries desc[j][1]; from i=1
    it carries desc[j][0]."""
    sigma = np.zeros(nd, dtype=int)
    for ds in orders:
        for i, d in enumerate(ds):
            sigma[d] = ds[(i + 1) % len(ds)]
    alpha = np.arange(nd) ^ 1
    seen = np.zeros(nd, dtype=bool)
    faces = []
    for d0 in range(nd):
        if seen[d0]:
            continue
        f = []
        d = d0
        while not seen[d]:
            seen[d] = True
            f.append(d)
            d = sigma[alpha[d]]
        faces.append(f)
    nF = len(faces) if nd > 0 else 1
    ok = (nF == N)
    zs_all = []
    for f in faces:
        zs = set((desc[d // 2][1] if d % 2 == 0 else desc[d // 2][0]) for d in f)
        if len(zs) != 1:
            ok = False
        zs_all.extend(zs)
    if nd > 0 and len(set(zs_all)) != N:
        ok = False
    return dict(ok=ok, sigma=sigma, faces=faces, nF=nF, code=canonical_code(nd, sigma, alpha),
                face_deg=sorted(len(f) for f in faces) if nd > 0 else [0])


def canonical_code(nd, sigma, alpha):
    """Canonical code of a connected combinatorial map (sigma, alpha) up to isomorphism and reflection."""
    if nd == 0:
        return ()
    sig_inv = np.zeros(nd, dtype=int)
    for d in range(nd):
        sig_inv[sigma[d]] = d
    best = None
    for rot in (sigma, sig_inv):
        for d0 in range(nd):
            lab = {d0: 0}
            order = [d0]
            code = []
            i = 0
            while i < len(order):
                d = order[i]
                for e in (rot[d], alpha[d]):
                    if e not in lab:
                        lab[e] = len(order)
                        order.append(e)
                    code.append(lab[e])
                i += 1
            code = tuple(code)
            if best is None or code < best:
                best = code
    return best


def describe(code):
    """Readable invariants from a canonical code."""
    nd = len(code) // 2
    sigma = np.array(code[0::2]); alpha = np.array(code[1::2])
    return nd, sigma, alpha


if __name__ == "__main__":
    import sys, time
    N = int(sys.argv[1]); n = int(sys.argv[2]); seed = int(sys.argv[3])
    rng = np.random.default_rng(seed)
    t0 = time.time()
    fails = 0
    for it in range(n):
        A = random_config(N, rng)
        r = skeleton(A, rng)
        if r is None or not r['labels_ok']:
            fails += 1
            continue
        print(r['M'], list(r['deg']), r['face_deg'], r['loops'], r['loop_saddles'])
    print('fails', fails, 'time', time.time() - t0)
