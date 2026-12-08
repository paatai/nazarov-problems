"""Blind reconstruction B: N = 3 critical points and skeletons (evidence only).

Parameter c = (zc, t) in the upper half-space model of H^3, boundary = w-sphere.
Configuration: a_k = (zeta_k - zc)/t in the standard chart of the round sphere, zeta_k = omega^(k-1).
Critical points in the w-picture: fixed points of F_c = sigma_c o h0, h0(w) = 1/w^2,
i.e. conj(w) = G(w) = conj(zc) - t^2 w^2/(1 - zc w^2); maximum iff |G'(w)| < 1.
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1")
import numpy as np
from numpy.polynomial import polynomial as P
from scipy.integrate import solve_ivp

OM = np.exp(2j * np.pi / 3)
ZETA = np.array([1.0, OM, OM ** 2])


def G(w, zc, t):
    return np.conj(zc) - t * t * w * w / (1 - zc * w * w)


def Gp(w, zc, t):
    return -2 * t * t * w / (1 - zc * w * w) ** 2


def crit_w(zc, t, tol=1e-7):
    """Critical points (finite w) for parameter c=(zc,t); returns list of (w, |G'(w)|)."""
    T2 = abs(zc) ** 2 + t * t
    Pp = np.array([np.conj(zc), 0, -T2], dtype=complex)  # P(w) = conj(zc) - T2 w^2
    Qp = np.array([1, 0, -zc], dtype=complex)            # Q(w) = 1 - zc w^2
    P2 = P.polymul(Pp, Pp)
    Q2 = P.polymul(Qp, Qp)
    # w (Q^2 - conj(zc) P^2) - zc Q^2 + T2 P^2 = 0
    poly = P.polyadd(P.polymul([0, 1], P.polysub(Q2, np.conj(zc) * P2)), P.polysub(T2 * P2, zc * Q2))
    poly = np.trim_zeros(poly, 'b')
    roots = P.polyroots(poly)
    out = []
    for w in roots:
        # polish with Newton on the real 2x2 system conj(w) - G(w) = 0
        for _ in range(30):
            g = np.conj(w) - G(w, zc, t)
            gp = Gp(w, zc, t)
            # Newton step x for conj(w) - G(w) = 0: conj(x) - gp x = -g, as a real 2x2 system
            gr, gi = gp.real, gp.imag
            Mat = np.array([[1 - gr, gi], [-gi, -1 - gr]])
            rhs = np.array([-g.real, -g.imag])
            try:
                uv = np.linalg.solve(Mat, rhs)
            except np.linalg.LinAlgError:
                break
            w = w + uv[0] + 1j * uv[1]
            if abs(uv[0]) + abs(uv[1]) < 1e-15 * (1 + abs(w)):
                break
        if abs(np.conj(w) - G(w, zc, t)) < tol * (1 + abs(w)) and np.isfinite(w):
            if all(abs(w - u[0]) > 1e-6 * (1 + abs(w)) for u in out):
                out.append((w, abs(Gp(w, zc, t))))
    # w = infinity is a fixed point iff zc == 0 (then a superattracting maximum)
    return out


def config_from_c(zc, t):
    """Points of S^2 (unit vectors) for a_k = (zeta_k - zc)/t in the standard chart."""
    return np.array([chart_to_s2((z - zc) / t) for z in ZETA])


def chart_to_s2(z):
    # stereographic chart x -> (x1 + i x2)/(1 - x3), north pole -> infinity
    if not np.isfinite(z):
        return np.array([0.0, 0.0, 1.0])
    r2 = abs(z) ** 2
    return np.array([2 * z.real, 2 * z.imag, r2 - 1]) / (r2 + 1)


def s2_to_chart(x):
    return (x[0] + 1j * x[1]) / (1 - x[2])


def mobius_from_three(src, dst):
    """Matrix of the Moebius map sending src[k] -> dst[k] (finite points)."""
    def to01inf(z):
        z1, z2, z3 = z
        # maps z1->0, z2->1, z3->inf : (w - z1)(z2 - z3)/((w - z3)(z2 - z1))
        return np.array([[z2 - z3, -z1 * (z2 - z3)], [z2 - z1, -z3 * (z2 - z1)]], dtype=complex)
    A = to01inf(src)
    B = to01inf(dst)
    M = np.linalg.inv(B) @ A
    return M / np.sqrt(np.linalg.det(M))


def mob(M, z):
    return (M[0, 0] * z + M[0, 1]) / (M[1, 0] * z + M[1, 1])


def c_of_config(a_chart):
    """Parameter c = phi^{-1}(o) for the configuration with chart coordinates a_chart (finite)."""
    phi = mobius_from_three(ZETA, a_chart)     # phi(zeta_k) = a_k
    Mi = np.linalg.inv(phi)
    Mi = Mi / np.sqrt(np.linalg.det(Mi))
    a, b, c, d = Mi[0, 0], Mi[0, 1], Mi[1, 0], Mi[1, 1]
    den = abs(c) ** 2 + abs(d) ** 2
    return (a * np.conj(c) + b * np.conj(d)) / den, 1.0 / den


# ---------- direct computation on the round sphere (paper's R formula) ----------
def crit_direct(a_chart):
    p = np.poly(a_chart)[::-1]  # increasing coefficients
    N = len(a_chart)
    dp = P.polyder(p)
    den = P.polysub(N * p, P.polymul([0, 1], dp))
    # R = dp/den ; fixed points of conj(R): conj(z) = R(z) ; R^*(R(z)) = z
    num_c = np.conj(dp)
    den_c = np.conj(den)
    # R^*(u) = num_c(u)/den_c(u), u = dp/den ; homogenise
    def compose(nc, dc, n, d):
        deg = max(len(nc), len(dc)) - 1
        Nn = np.zeros(1, complex); Dd = np.zeros(1, complex)
        for k in range(deg + 1):
            term = P.polymul(P.polypow(n, k), P.polypow(d, deg - k))
            if k < len(nc):
                Nn = P.polyadd(Nn, nc[k] * term)
            if k < len(dc):
                Dd = P.polyadd(Dd, dc[k] * term)
        return Nn, Dd
    Nn, Dd = compose(num_c, den_c, dp, den)
    poly = P.polysub(Nn, P.polymul([0, 1], Dd))
    roots = P.polyroots(np.trim_zeros(poly, 'b'))
    out = []
    for z in roots:
        R = P.polyval(z, dp) / P.polyval(z, den)
        if abs(np.conj(z) - R) < 1e-6 * (1 + abs(z)):
            Rp = (P.polyval(z, P.polyder(dp)) * P.polyval(z, den) - P.polyval(z, dp) * P.polyval(z, P.polyder(den))) / P.polyval(z, den) ** 2
            if all(abs(z - u[0]) > 1e-6 for u in out):
                out.append((z, abs(Rp)))
    return out


# ---------- flow on S^2 ----------
def gradU(x, A):
    """Spherical gradient of U = sum log|x - a_i| at x in S^2."""
    g = np.zeros(3)
    for a in A:
        d = x - a
        g += d / np.dot(d, d)
    return g - np.dot(g, x) * x


def hessU(x, A):
    e1 = np.cross(x, [0.3, 0.5, 0.81]); e1 /= np.linalg.norm(e1)
    e2 = np.cross(x, e1)
    E = [e1, e2]
    H = np.zeros((2, 2))
    for a in A:
        u = np.dot(x, a)
        for j in range(2):
            for k in range(2):
                H[j, k] += (u / (2 * (1 - u))) * (1.0 if j == k else 0.0) - np.dot(E[j], a) * np.dot(E[k], a) / (2 * (1 - u) ** 2)
    return H, E


def polish_crit(x, A, it=50):
    for _ in range(it):
        H, E = hessU(x, A)
        g = gradU(x, A)
        gv = np.array([np.dot(g, E[0]), np.dot(g, E[1])])
        try:
            st = np.linalg.solve(H, -gv)
        except np.linalg.LinAlgError:
            break
        x = x + st[0] * E[0] + st[1] * E[1]
        x /= np.linalg.norm(x)
        if np.linalg.norm(st) < 1e-15:
            break
    return x
