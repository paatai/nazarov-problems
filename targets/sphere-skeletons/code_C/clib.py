"""Constructor C: floating-point helpers for N = 3 in the w-plane (numerical exploration only; no rigour here).

Parameter: the paper's Klein point c in the chamber Ch, or its upper half-space coordinates (wc, rho):
    wc = (c1 + i c2)/(1 - c3),  rho^2 = (1 - |c|^2)/(1 - c3)^2.
Potential (up to a constant):  Psi(w) = log|w^3 - 1| - (3/2) log(|w - wc|^2 + rho^2).
Descending field (w-plane, up to a positive factor):  V(w) = 3 (w - wc)/D - 3 conj(w^2/(w^3 - 1)),  D = |w - wc|^2 + rho^2.
Ch = {0 < arg wc < pi/3, |wc|^2 + rho^2 > 1}.
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np

OM = np.exp(2j * np.pi / 3)
E60 = np.exp(1j * np.pi / 3)


def klein_to_uhs(c):
    c = np.asarray(c, float)
    wc = (c[0] + 1j * c[1]) / (1 - c[2])
    rho = np.sqrt(1 - c @ c) / (1 - c[2])
    return wc, rho


def uhs_to_klein(wc, rho):
    R2 = abs(wc) ** 2 + rho ** 2
    c3 = (R2 - 1) / (R2 + 1)
    ch = wc * (1 - c3)
    return np.array([ch.real, ch.imag, c3])


def W(w):
    """inverse stereographic chart used in the paper: 0 = south pole."""
    n = abs(w) ** 2
    return np.array([2 * w.real, 2 * w.imag, n - 1]) / (n + 1)


def in_Ch(wc, rho):
    a = np.angle(wc)
    return (0 < a < np.pi / 3) and (abs(wc) ** 2 + rho ** 2 > 1)


def field(w, wc, rho):
    D = np.abs(w - wc) ** 2 + rho ** 2
    return 3 * (w - wc) / D - 3 * np.conj(w ** 2 / (w ** 3 - 1))


def jac_det(w, wc, rho):
    """determinant of the Jacobian of V (as a map R^2 -> R^2): > 0 at maxima, < 0 at saddles."""
    D = abs(w - wc) ** 2 + rho ** 2
    dw = 3 * rho ** 2 / D ** 2
    dwb = -3 * (w - wc) ** 2 / D ** 2 + 3 * np.conj(w * (w ** 3 + 2) / (w ** 3 - 1) ** 2)
    return abs(dw) ** 2 - abs(dwb) ** 2


def crit(wc, rho, tol=1e-9):
    """all critical points: roots of the degree-5 polynomial P(w) = w (Dn^2 - conj(wc) N^2) - wc Dn^2 + R2 N^2,
    N = conj(wc) - R2 w^2, Dn = 1 - wc w^2, filtered by conj(w) = N/Dn (genuine solutions), Newton-polished."""
    R2 = abs(wc) ** 2 + rho ** 2
    N = np.array([-R2, 0, np.conj(wc)], complex)
    Dn = np.array([-wc, 0, 1], complex)
    Dn2 = np.polymul(Dn, Dn); N2 = np.polymul(N, N)
    P = np.polyadd(np.polymul([1, 0], np.polysub(Dn2, np.conj(wc) * N2)), np.polysub(-wc * Dn2, -R2 * N2))
    out = []
    for z in np.roots(P):
        # Newton on V = 0 (real 2D)
        for _ in range(50):
            v = field(z, wc, rho)
            h = 1e-7 * (1 + abs(z))
            J = np.empty((2, 2))
            for k, d in enumerate((h, 1j * h)):
                dv = (field(z + d, wc, rho) - field(z - d, wc, rho)) / (2 * h)
                J[:, k] = [dv.real, dv.imag]
            try:
                s = np.linalg.solve(J, [-v.real, -v.imag])
            except np.linalg.LinAlgError:
                break
            z = z + s[0] + 1j * s[1]
            if abs(s[0] + 1j * s[1]) < 1e-14 * (1 + abs(z)):
                break
        if abs(field(z, wc, rho)) < tol * (1 + abs(z)) ** 2 and all(abs(z - y) > 1e-7 for y in out):
            out.append(z)
    return out


def named_crit(wc, rho):
    """returns dict with m0, m', s', s2, s5 (None if absent) for a parameter in Ch."""
    pts = crit(wc, rho)
    d = dict(m0=None, mp=None, sp=None, s2=None, s5=None, all=pts)
    for z in pts:
        a = np.degrees(np.angle(z)) % 360
        kind = 'max' if jac_det(z, wc, rho) > 0 else 'sad'
        if abs(z) > 1:
            d['m0'] = z
        elif 0 < a < 60:
            d['mp' if kind == 'max' else 'sp'] = z
        elif 150 < a < 180:
            d['s2'] = z
        elif 300 < a < 360:
            d['s5'] = z
    return d


def sample_omega(rng, n, wmin=0.0, wmax=1.0):
    """parameters of Omega via the paper's parametrisation: m' = w0 in S_0^in, c = (1-lam) W(w0) + lam W(1/w0^2),
    0 < lam < 1/(1+k(w0)), kept if c in Ch.  Returns list of (wc, rho, w0, frac) with frac = lam (1+k)."""
    out = []
    while len(out) < n:
        w0 = np.sqrt(rng.uniform(wmin ** 2, wmax ** 2)) * np.exp(1j * rng.uniform(0, np.pi / 3))
        k = 2 * abs(w0) * (1 + abs(w0) ** 2) / (1 + abs(w0) ** 4)
        fr = rng.uniform(0, 1)
        lam = fr / (1 + k)
        c = (1 - lam) * W(w0) + lam * W(1 / w0 ** 2)
        wc, rho = klein_to_uhs(c)
        if in_Ch(wc, rho):
            out.append((wc, rho, w0, fr))
    return out


def chord_ok(theta, r):
    """admissibility of the chord {Re(w e^{-i theta}) = r}: 0 < r < 1/2, 120deg - arccos r < theta < arccos r."""
    if not (0 < r < 0.5):
        return False
    a = np.arccos(r)
    return (2 * np.pi / 3 - a) < theta < a


def chord_margin(theta, r, wc, rho, nt=2000, normalized=True):
    """min over the chord of the crossing quantity (into {Re(w e^{-i theta}) > r}).
    normalized: cosine between V and e^{i theta}; else g = (r - Re(e^{-i th} wc))/D - Re(e^{i th} w^2/(w^3-1))."""
    h = np.sqrt(1 - r * r)
    t = np.linspace(-h, h, nt)
    e = np.exp(1j * theta)
    w = e * (r + 1j * t)
    D = np.abs(w - wc) ** 2 + rho ** 2
    g = (r - (np.conj(e) * wc).real) / D - (e * w ** 2 / (w ** 3 - 1)).real
    if not normalized:
        return g.min()
    V = field(w, wc, rho)
    return (3 * g / np.abs(V)).min()


def best_chord(wc, rho, nth=41, nr=41, refine=True):
    best = (-np.inf, None, None)
    for r in np.linspace(0.01, 0.49, nr):
        a = np.arccos(r)
        for th in np.linspace(2 * np.pi / 3 - a, a, nth + 2)[1:-1]:
            m = chord_margin(th, r, wc, rho, nt=400)
            if m > best[0]:
                best = (m, th, r)
    if refine and best[1] is not None:
        from scipy.optimize import minimize
        f = lambda p: -chord_margin(p[0], p[1], wc, rho, nt=800) if chord_ok(p[0], p[1]) else 10.0
        res = minimize(f, [best[1], best[2]], method='Nelder-Mead', options=dict(xatol=1e-5, fatol=1e-7, maxiter=400))
        if -res.fun > best[0] and chord_ok(*res.x):
            best = (-res.fun, res.x[0], res.x[1])
        best = (chord_margin(best[1], best[2], wc, rho, nt=4000), best[1], best[2])
    return best
