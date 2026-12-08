"""Blind reconstruction B2 (evidence only): the N = 3 flow on the w-sphere in the Klein model.

w-sphere: W(w) = (2Re w, 2Im w, |w|^2 - 1)/(|w|^2 + 1); zeros Z_k = W(omega^(k-1)) on the equator.
Parameter c in the open unit ball (Klein model of H^3).  Up to an additive constant,
    U_c(xi) = sum_k log|xi - Z_k| - (3/2) log(1 - c.xi),      xi in S^2,
and the gradient curves of U_A (A = phi_c(zeros)) are the phi_c-images of those of U_c.
Chamber K = {c2 > 0, (sqrt3/2) c1 - c2/2 > 0, c3 < 0}.
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np
from numpy.polynomial import polynomial as P
from scipy.integrate import solve_ivp

OM = np.exp(2j * np.pi / 3)
ZETA = np.array([1.0, OM, OM ** 2])
NP = np.array([0.0, 0.0, 1.0])


def W(w):
    if not np.isfinite(w):
        return NP.copy()
    r2 = abs(w) ** 2
    return np.array([2 * w.real, 2 * w.imag, r2 - 1]) / (r2 + 1)


def Winv(x):
    if x[2] > 1 - 1e-15:
        return np.inf
    return (x[0] + 1j * x[1]) / (1 - x[2])


Z = np.array([W(z) for z in ZETA])


# ---------- Klein <-> upper half-space (o = (0,1); boundary point W(w) <-> (w, 0)) ----------
def klein_to_uhs(X):
    Pb = X / (1 + np.sqrt(1 - X @ X))
    I = NP + 2 * (Pb - NP) / ((Pb - NP) @ (Pb - NP))
    return complex(I[0], I[1]), -I[2]


def uhs_to_klein(zc, t):
    I = np.array([zc.real, zc.imag, -t])
    Pb = NP + 2 * (I - NP) / ((I - NP) @ (I - NP))
    return 2 * Pb / (1 + Pb @ Pb)


def in_K(c):
    return c[1] > 0 and np.sqrt(3) / 2 * c[0] - c[1] / 2 > 0 and c[2] < 0 and c @ c < 1


# ---------- potential, gradient, Hessian on the w-sphere ----------
def U(x, c):
    return sum(np.log(np.linalg.norm(x - z)) for z in Z) - 1.5 * np.log(1 - c @ x)


def grad_ext(x, c):
    g = 1.5 * c / (1 - c @ x)
    for z in Z:
        d = x - z
        g = g + d / (d @ d)
    return g


def gradS(x, c):
    g = grad_ext(x, c)
    return g - (g @ x) * x


def tangent_basis(x):
    a = np.array([0.3, 0.5, 0.81]) if abs(x @ np.array([0.3, 0.5, 0.81])) < 0.9 * np.linalg.norm([0.3, 0.5, 0.81]) else np.array([1.0, 0.0, 0.0])
    e1 = np.cross(x, a); e1 /= np.linalg.norm(e1)
    e2 = np.cross(x, e1)
    return e1, e2


def hessS(x, c):
    """Riemannian Hessian of U_c at x in an orthonormal tangent basis (valid at critical points;
    elsewhere it is the Hessian along great circles)."""
    e1, e2 = tangent_basis(x)
    E = (e1, e2)
    ge = grad_ext(x, c)
    H = np.zeros((2, 2))
    for j in range(2):
        for k in range(2):
            v, u = E[j], E[k]
            s = 0.0
            for z in Z:
                d = x - z; dd = d @ d
                s += (v @ u) / dd - 2 * (d @ v) * (d @ u) / dd ** 2
            s += 1.5 * (c @ v) * (c @ u) / (1 - c @ x) ** 2
            s -= (x @ ge) * (v @ u)
            H[j, k] = s
    return H, E


def polish(x, c, it=60):
    for _ in range(it):
        H, E = hessS(x, c)
        g = gradS(x, c)
        gv = np.array([g @ E[0], g @ E[1]])
        try:
            st = np.linalg.solve(H, -gv)
        except np.linalg.LinAlgError:
            break
        x = x + st[0] * E[0] + st[1] * E[1]
        x /= np.linalg.norm(x)
        if np.linalg.norm(st) < 1e-15:
            break
    return x


# ---------- critical points via the upper half-space polynomial (level-1 method), polished on S^2 ----------
def _G(w, zc, t):
    return np.conj(zc) - t * t * w * w / (1 - zc * w * w)


def _Gp(w, zc, t):
    return -2 * t * t * w / (1 - zc * w * w) ** 2


def crit_w(zc, t):
    T2 = abs(zc) ** 2 + t * t
    Pp = np.array([np.conj(zc), 0, -T2], dtype=complex)
    Qp = np.array([1, 0, -zc], dtype=complex)
    P2 = P.polymul(Pp, Pp); Q2 = P.polymul(Qp, Qp)
    poly = P.polyadd(P.polymul([0, 1], P.polysub(Q2, np.conj(zc) * P2)), P.polysub(T2 * P2, zc * Q2))
    poly = np.trim_zeros(poly, 'b')
    out = []
    for w in P.polyroots(poly):
        for _ in range(40):
            g = np.conj(w) - _G(w, zc, t); gp = _Gp(w, zc, t)
            Mat = np.array([[1 - gp.real, gp.imag], [-gp.imag, -1 - gp.real]])
            try:
                uv = np.linalg.solve(Mat, [-g.real, -g.imag])
            except np.linalg.LinAlgError:
                break
            w = w + uv[0] + 1j * uv[1]
            if abs(uv[0]) + abs(uv[1]) < 1e-15 * (1 + abs(w)):
                break
        if np.isfinite(w) and abs(np.conj(w) - _G(w, zc, t)) < 1e-7 * (1 + abs(w)):
            if all(abs(w - u) > 1e-6 * (1 + abs(w)) for u in out):
                out.append(w)
    return out


def critical_points(c):
    """List of dicts: x (unit vector on the w-sphere), w, kind ('max'/'sad'/'deg'), eigen-data."""
    zc, t = klein_to_uhs(c)
    pts = []
    for w in crit_w(zc, t):
        x = polish(W(w), c)
        if np.linalg.norm(gradS(x, c)) > 1e-8:
            continue
        H, E = hessS(x, c)
        ev, V = np.linalg.eigh(H)
        kind = 'max' if ev[1] < -1e-9 else ('sad' if ev[0] < -1e-9 < 1e-9 < ev[1] else 'deg')
        vecs = [V[0, k] * E[0] + V[1, k] * E[1] for k in range(2)]
        if all(np.linalg.norm(x - p['x']) > 1e-7 for p in pts):
            pts.append(dict(x=x, w=Winv(x), kind=kind, ev=ev, vneg=vecs[0], vpos=vecs[1]))
    return pts


def tile(x):
    """Name of the open tile I_j / O_j containing x (None if within 1e-9 of a mirror circle)."""
    w = Winv(x)
    if not np.isfinite(w):
        return None
    r = abs(w); th = np.angle(w) % (2 * np.pi)
    j = int(th // (np.pi / 3))
    if abs(r - 1) < 1e-9 or min(th % (np.pi / 3), np.pi / 3 - th % (np.pi / 3)) < 1e-9:
        return None
    return ('I' if r < 1 else 'O') + str(j)


# ---------- integration of gradient curves ----------
def follow(x0, c, sign, targets, radii, Lmax=60.0, rtol=1e-10, atol=1e-12, max_step=0.01, record=False):
    """Follow sign * grad_S U_c (unit speed) from x0 until within radii[j] of targets[j].
    Returns (index, endpoint, path or None)."""
    def f(s, x):
        y = x / np.linalg.norm(x)
        g = sign * gradS(y, c)
        n = np.linalg.norm(g)
        return g / n if n > 0 else g
    evs = []
    for (y, r) in zip(targets, radii):
        ev = (lambda y, r: (lambda s, x: np.linalg.norm(x / np.linalg.norm(x) - y) - r))(y, r)
        ev.terminal = True; ev.direction = -1
        evs.append(ev)
    sol = solve_ivp(f, (0, Lmax), x0, events=evs, rtol=rtol, atol=atol, max_step=max_step, dense_output=False)
    path = (sol.y / np.linalg.norm(sol.y, axis=0)).T if record else None
    for j in range(len(targets)):
        if len(sol.t_events[j]) > 0:
            xe = sol.y_events[j][0]
            return j, xe / np.linalg.norm(xe), path
    return None, sol.y[:, -1] / np.linalg.norm(sol.y[:, -1]), path


def zero_radius(c, cap=0.02):
    """A radius r such that on the circle of radius r about each zero the flow points strictly inward
    (checked on 720 points); halves r until the check passes."""
    r = cap
    for _ in range(30):
        ok = True
        for z in Z:
            e1, e2 = tangent_basis(z)
            for a in np.linspace(0, 2 * np.pi, 720, endpoint=False):
                v = np.cos(a) * e1 + np.sin(a) * e2
                x = np.cos(r) * z + np.sin(r) * v
                g = -gradS(x, c)
                inward = -(np.cos(r) * v - np.sin(r) * z)   # minus the outward tangent of the circle at x
                if g @ inward <= 0:
                    ok = False; break
            if not ok:
                break
        if ok:
            return r
        r /= 2
    return r


def descending_ends(s, c, others, rz, eps=1e-7, rsad=2e-3, record=False):
    """Endpoints of the two descending separatrices of the saddle s: list of ('zero', k) or ('saddle', i)."""
    out = []; paths = []
    targets = list(Z) + [o['x'] for o in others]
    radii = [rz] * 3 + [rsad] * len(others)
    for sg in (1, -1):
        x0 = s['x'] + sg * eps * s['vneg']; x0 /= np.linalg.norm(x0)
        j, xe, path = follow(x0, c, -1, targets, radii, record=record)
        if j is None:
            out.append(('fail', None))
        elif j < 3:
            out.append(('zero', j))
        else:
            out.append(('saddle', j - 3))
        paths.append(path)
    return out, paths
