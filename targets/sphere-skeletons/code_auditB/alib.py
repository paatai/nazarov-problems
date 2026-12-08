"""Independent numerics for audit B (N = 3). Evidence only. Single-threaded numpy/scipy.

Conventions: sigma(z) = (2Re z, 2Im z, |z|^2-1)/(|z|^2+1) (z = 0 south pole); U(x) = sum log|x - a_i| on S^2;
X = -grad_S U.  w-coordinates: phi = sigma o M, M Moebius with M(omega^{k-1}) = alpha_k (chart coordinates of a_k).
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np
from scipy.integrate import solve_ivp

OM = np.exp(2j * np.pi / 3)
ZW = np.array([1.0 + 0j, OM, OM ** 2])          # zeros in w-coordinates


def sig(z):
    z = complex(z)
    if not np.isfinite(abs(z)) or abs(z) > 1e150:
        return np.array([0.0, 0.0, 1.0])
    r2 = abs(z) ** 2
    return np.array([2 * z.real, 2 * z.imag, r2 - 1.0]) / (1.0 + r2)


def isig(x):
    if x[2] > 1 - 1e-15:
        return np.inf
    return (x[0] + 1j * x[1]) / (1.0 - x[2])


def grad_U(x, A):
    """spherical gradient of U at x in R^3 (tangent)."""
    d = x - A
    g = np.sum(d / np.sum(d * d, 1)[:, None], 0)
    return g - x * (x @ g)


def X_field(x, A):
    return -grad_U(x, A)


def hess_U(x, A):
    """spherical Hessian of U at x (2x2 in an orthonormal tangent basis E), valid at any x."""
    d = x - A
    r2 = np.sum(d * d, 1)
    H = np.sum(np.eye(3)[None] / r2[:, None, None] - 2 * d[:, :, None] * d[:, None, :] / (r2 ** 2)[:, None, None], 0)
    g = np.sum(d / r2[:, None], 0)
    t = np.array([1.0, 0, 0]) if abs(x[0]) < 0.9 else np.array([0, 1.0, 0])
    e1 = t - x * (x @ t); e1 /= np.linalg.norm(e1)
    e2 = np.cross(x, e1)
    E = np.stack([e1, e2], 1)
    return E.T @ H @ E - (x @ g) * np.eye(2), E


def rand_rot(rng):
    q, _ = np.linalg.qr(rng.standard_normal((3, 3)))
    if np.linalg.det(q) < 0:
        q[:, 0] *= -1
    return q


def unif_sphere(rng, n):
    v = rng.standard_normal((n, 3))
    return v / np.linalg.norm(v, axis=1)[:, None]


# ---------------------------------------------------------------- critical points (z-chart, degree-5 equation)
def _polyval(c, z):
    return np.polyval(c, z)


def crit_points(A, rng, tries=3):
    """All critical points of U_A (N = 3) as unit vectors, with |R'| and Hessian determinant sign.
    Method: random rotation Q, chart roots al, R = P/Qd with P = p', Qd = 3p - z p'; roots of
    Qd^2 conj(P)(P/Qd) - z Qd^2 conj(Qd)(P/Qd) = 0 (degree <= 5), filtered by R(z) = conj z, Newton-polished.
    Repeated in `tries` charts; union of distinct points."""
    found = []
    for _ in range(tries):
        Qr = rand_rot(rng)
        B = A @ Qr.T
        al = np.array([isig(b) for b in B])
        p = np.poly(al)
        P = np.polyder(p)
        Qd = np.polysub(3 * p, np.polymul([1, 0], P))
        Qd = Qd[-3:] if len(Qd) > 3 else Qd
        Pc, Qc = np.conj(P), np.conj(Qd)

        def comp(cf):  # sum_k cf_k P^k Qd^(2-k), cf descending coefficients of degree <= 2
            cf = np.concatenate([np.zeros(3 - len(cf), complex), cf])
            out = np.zeros(1, complex)
            for i, c in enumerate(cf):
                k = 2 - i
                term = np.array([c], complex)
                for _ in range(k):
                    term = np.polymul(term, P)
                for _ in range(2 - k):
                    term = np.polymul(term, Qd)
                out = np.polyadd(out, term)
            return out
        E = np.polysub(comp(Pc), np.polymul([1, 0], comp(Qc)))
        roots = np.roots(np.trim_zeros(E, 'f'))
        dP, dQ = np.polyder(P), np.polyder(Qd)
        for z in roots:
            for _ in range(80):
                a, b = _polyval(P, z), _polyval(Qd, z)
                R = a / b
                Rp = (_polyval(dP, z) * b - a * _polyval(dQ, z)) / b ** 2
                F = R - np.conj(z)
                J = np.array([[Rp.real - 1, -Rp.imag], [Rp.imag, Rp.real + 1]])
                try:
                    st = np.linalg.solve(J, [-F.real, -F.imag])
                except np.linalg.LinAlgError:
                    break
                z = z + st[0] + 1j * st[1]
                if abs(st[0] + 1j * st[1]) < 1e-16 * (1 + abs(z)):
                    break
            a, b = _polyval(P, z), _polyval(Qd, z)
            if b == 0:
                continue
            R = a / b
            Rp = (_polyval(dP, z) * b - a * _polyval(dQ, z)) / b ** 2
            chord = 2 * abs(R - np.conj(z)) / np.sqrt((1 + abs(R) ** 2) * (1 + abs(z) ** 2))
            if chord < 1e-9:
                x = sig(z) @ Qr
                if np.min(np.linalg.norm(A - x, axis=1)) < 1e-9:
                    continue
                if all(np.linalg.norm(x - y) > 1e-7 for y, _ in found):
                    found.append((x, abs(Rp)))
    return found


# ---------------------------------------------------------------- moduli point c
def mob_matrix(zs, ws):
    """SL(2,C) matrix M with M(ws[k]) = zs[k] (finite points)."""
    def to01inf(a, b, c):  # u -> (u-a)(b-c)/((u-c)(b-a)) sends a,b,c -> 0,1,inf
        return np.array([[b - c, -a * (b - c)], [b - a, -c * (b - a)]], complex)
    M = np.linalg.inv(to01inf(*zs)) @ to01inf(*ws)
    return M / np.sqrt(np.linalg.det(M))


def mob(M, w):
    if not np.isfinite(abs(w)):
        return M[0, 0] / M[1, 0] if M[1, 0] != 0 else np.inf
    den = M[1, 0] * w + M[1, 1]
    return (M[0, 0] * w + M[0, 1]) / den if den != 0 else np.inf


def hyperboloid_from_M(M):
    """X_c = (X0,X1,X2,X3) with Q_c(w) = |aw+b|^2+|cw+d|^2 = -<X_c, n(w)> (M in SL2)."""
    a, b, c, d = M[0, 0], M[0, 1], M[1, 0], M[1, 1]
    Aq = abs(a) ** 2 + abs(c) ** 2
    Bq = abs(b) ** 2 + abs(d) ** 2
    bb = -(np.conj(a) * b + np.conj(c) * d)
    return np.array([(Aq + Bq) / 2, bb.real, bb.imag, (Bq - Aq) / 2])


def ball_from_X(X):
    return X[1:] / (1 + X[0])


def X_from_ball(x):
    r2 = x @ x
    return np.concatenate([[(1 + r2) / (1 - r2)], 2 * x / (1 - r2)])


# D3h as maps of the w-sphere and as orthogonal matrices on sigma-coordinates
def d3h_maps():
    out = []
    for k in range(3):
        u = OM ** k
        out.append(("%d:w" % k, lambda w, u=u: u * w))
        out.append(("%d:1/w" % k, lambda w, u=u: (u / w) if w != 0 else np.inf))
        out.append(("%d:conj" % k, lambda w, u=u: u * np.conj(w)))
        out.append(("%d:1/conj" % k, lambda w, u=u: (u / np.conj(w)) if w != 0 else np.inf))
    return out


def apply_map(g, w):
    if not np.isfinite(abs(w)):
        v = g(1e200)
        return np.inf if abs(v) > 1e100 else (0.0 if abs(v) < 1e-100 else v)
    if w == 0:
        return g(0) if True else None
    return g(w)


def orth_of(g):
    cols = [sig(apply_map(g, isig(e))) for e in np.eye(3)]
    return np.stack(cols, 1)


D3H = [(name, g, orth_of(g)) for name, g in d3h_maps()]


def in_Ch0(x, tol=0.0):
    ang = np.arctan2(x[1], x[0])
    return x[2] > tol and tol < ang < np.pi / 3 - tol


def normalise(A):
    """labelled A (3x3 unit rows) -> (g, M, xc, xg): M w->z (chart z of A), xc ball point of c, g in D3h with
    g(c) in Ch0 (xg = O_g xc)."""
    al = np.array([isig(a) for a in A])
    M = mob_matrix(al, ZW)
    xc = ball_from_X(hyperboloid_from_M(M))
    for name, g, O in D3H:
        xg = O @ xc
        if in_Ch0(xg):
            return (name, g, O), M, xc, xg
    return None, M, xc, None


def w_of_x(x, M, g):
    """w-coordinate (normalised by g) of a point x of S^2 (chart z = isig(x))."""
    z = isig(x)
    Mi = np.linalg.inv(M)
    w = mob(Mi, z)
    return apply_map(g, w)


def region(w):
    """region label of w: ('S', j, 'in'/'out') or 'axis'/'C0'/..."""
    if not np.isfinite(abs(w)):
        return "inf"
    if abs(w) < 1e-12:
        return "zero"
    ang = np.degrees(np.angle(w)) % 360
    j = int(ang // 60)
    io = "in" if abs(w) < 1 else "out"
    return "S%d%s" % (j, io)


# ---------------------------------------------------------------- configuration from a point of H^3 (ball coords)
def config_from_ball(xb):
    """a labelled configuration A (3x3) whose moduli point is xb; uses M = (boost taking xb to 0)^{-1}."""
    X = X_from_ball(xb)
    # find M in SL2 with Q(w) = -<X, n(w)>: take M = [[sqrt(A), -bbar/sqrt(A)... ]] via Cholesky of the Hermitian form
    A_ = X[0] - X[3]
    bb = X[1] + 1j * X[2]
    # Q(w) = A|w|^2 - 2Re(conj(w) bb) + (X0+X3) = |aw+b|^2 + |cw+d|^2 with c = 0: a = sqrt(A), b = -bb/sqrt(A), d = 1/sqrt(A)
    a = np.sqrt(A_)
    M = np.array([[a, -bb / a], [0.0, 1.0 / a]], complex)
    zs = [mob(M, w) for w in ZW]
    return np.array([sig(z) for z in zs]), M


# ---------------------------------------------------------------- separatrices
def integrate_sep(x0, A, saddles, tmax=60.0, ztol=2e-4, stol=2e-4, rtol=1e-10, atol=1e-12):
    """integrate the unit-speed descending field from x0; return ('zero', k) / ('saddle', j) / ('none', None)."""
    def rhs(t, x):
        x = x / np.linalg.norm(x)
        v = X_field(x, A)
        n = np.linalg.norm(v)
        return v / n if n > 0 else v

    evs = []
    for k in range(3):
        def ev(t, x, k=k):
            return np.linalg.norm(x / np.linalg.norm(x) - A[k]) - ztol
        ev.terminal = True
        evs.append(ev)
    for j, s in enumerate(saddles):
        def evs_(t, x, s=s):
            return np.linalg.norm(x / np.linalg.norm(x) - s) - stol
        evs_.terminal = True
        evs.append(evs_)
    sol = solve_ivp(rhs, (0, tmax), x0, method="DOP853", events=evs, rtol=rtol, atol=atol, max_step=0.05)
    for k in range(3):
        if len(sol.t_events[k]) > 0:
            return ("zero", k), sol
    for j in range(len(saddles)):
        if len(sol.t_events[3 + j]) > 0:
            return ("saddle", j), sol
    return ("none", None), sol


def desc_separatrices(s, A, saddles_other, eps=1e-5, **kw):
    H, E = hess_U(s, A)
    lam, V = np.linalg.eigh(H)
    v = E @ V[:, 0]                       # most negative eigenvalue of Hess U: descending direction
    out = []
    for sgn in (1, -1):
        x0 = s * np.cos(eps) + sgn * v * np.sin(eps)
        res, sol = integrate_sep(x0, A, saddles_other, **kw)
        out.append(res)
    return out, lam
