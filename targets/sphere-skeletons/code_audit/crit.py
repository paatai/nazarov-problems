"""Hostile-audit checks for sphere-skeletons (independent of code_A).

U(x) = sum_i log|x - a_i| on the unit sphere S^2 in R^3.
Method B: Newton on grad_S U = 0 from a Fibonacci grid (no use of R).
Method A: fixed points of conj(R), R = p'/(Np - z p'), via roots of R*(R(z)) = z.
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np

# ---------------------------------------------------------------- geometry
def fib_sphere(n):
    i = np.arange(n) + 0.5
    phi = np.arccos(1 - 2 * i / n)
    th = np.pi * (1 + 5 ** 0.5) * i
    return np.stack([np.cos(th) * np.sin(phi), np.sin(th) * np.sin(phi), np.cos(phi)], 1)

def tangent_basis(x):
    t = np.array([1.0, 0, 0]) if abs(x[0]) < 0.9 else np.array([0, 1.0, 0])
    e1 = t - x * (x @ t); e1 /= np.linalg.norm(e1)
    e2 = np.cross(x, e1)
    return e1, e2

def U(x, a):
    return np.sum(np.log(np.linalg.norm(x - a, axis=1)))

def egrad(x, a):
    d = x - a
    return np.sum(d / np.sum(d * d, 1)[:, None], 0)

def sgrad(x, a):
    g = egrad(x, a)
    return g - x * (x @ g)

def shess(x, a):
    """Riemannian Hessian of U|S^2 at x as 2x2 matrix in tangent_basis(x)."""
    d = x - a
    r2 = np.sum(d * d, 1)
    H = np.sum(np.eye(3)[None] / r2[:, None, None] - 2 * d[:, :, None] * d[:, None, :] / (r2 ** 2)[:, None, None], 0)
    g = egrad(x, a)
    e1, e2 = tangent_basis(x)
    E = np.stack([e1, e2], 1)
    return E.T @ H @ E - (x @ g) * np.eye(2), E

def expmap(x, v):
    t = np.linalg.norm(v)
    if t < 1e-300:
        return x
    y = x * np.cos(t) + v / t * np.sin(t)
    return y / np.linalg.norm(y)

def newton_crit(x, a, maxit=60, maxstep=0.25):
    for _ in range(maxit):
        g = sgrad(x, a)
        H, E = shess(x, a)
        gc = E.T @ g
        try:
            dc = -np.linalg.solve(H, gc)
        except np.linalg.LinAlgError:
            return None
        st = np.linalg.norm(dc)
        if st > maxstep:
            dc *= maxstep / st
        x = expmap(x, E @ dc)
        if np.min(np.linalg.norm(x - a, axis=1)) < 1e-6:
            return None
        if st < 1e-14:
            break
    if np.linalg.norm(sgrad(x, a)) < 1e-9:
        return x
    return None

def dedup(pts, tol=1e-7):
    out = []
    for p in pts:
        if all(np.linalg.norm(p - q) > tol for q in out):
            out.append(p)
    return out

def newton_vec(X, a, maxit=80, maxstep=0.2):
    """vectorised Riemannian Newton for grad_S U = 0 from all rows of X."""
    X = X.copy()
    alive = np.ones(len(X), bool)
    for _ in range(maxit):
        d = X[:, None, :] - a[None, :, :]
        r2 = np.sum(d * d, 2)
        g = np.sum(d / r2[:, :, None], 1)
        xg = np.sum(X * g, 1)
        sg = g - X * xg[:, None]
        H = (np.sum(1 / r2, 1)[:, None, None] * np.eye(3)[None]
             - 2 * np.einsum('kni,knj->kij', d / (r2 ** 2)[:, :, None], d))
        t = np.where(np.abs(X[:, :1]) < 0.9, np.array([[1.0, 0, 0]]), np.array([[0, 1.0, 0]]))
        E1 = t - X * np.sum(X * t, 1)[:, None]
        E1 /= np.linalg.norm(E1, axis=1)[:, None]
        E2 = np.cross(X, E1)
        h11 = np.einsum('ki,kij,kj->k', E1, H, E1) - xg
        h22 = np.einsum('ki,kij,kj->k', E2, H, E2) - xg
        h12 = np.einsum('ki,kij,kj->k', E1, H, E2)
        g1 = np.sum(E1 * sg, 1); g2 = np.sum(E2 * sg, 1)
        det = h11 * h22 - h12 ** 2
        det = np.where(np.abs(det) < 1e-300, 1e-300, det)
        d1 = -(h22 * g1 - h12 * g2) / det
        d2 = -(-h12 * g1 + h11 * g2) / det
        st = np.hypot(d1, d2)
        sc = np.where(st > maxstep, maxstep / np.maximum(st, 1e-300), 1.0)
        d1 *= sc; d2 *= sc; st = st * sc
        V = E1 * d1[:, None] + E2 * d2[:, None]
        tt = np.maximum(st, 1e-300)[:, None]
        Xn = X * np.cos(st)[:, None] + V / tt * np.sin(st)[:, None]
        X = Xn / np.linalg.norm(Xn, axis=1)[:, None]
        alive &= np.min(r2, 1) > 1e-12
    d = X[:, None, :] - a[None, :, :]
    r2 = np.sum(d * d, 2)
    g = np.sum(d / r2[:, :, None], 1)
    sg = g - X * np.sum(X * g, 1)[:, None]
    ok = alive & (np.linalg.norm(sg, axis=1) < 1e-8) & (np.min(r2, 1) > 1e-10)
    return X[ok]

def extra_starts(a):
    """midpoints of pairs of zeros and small circles around zeros (resolves clusters)."""
    pts = []
    N = len(a)
    for i in range(N):
        dmin = min([np.linalg.norm(a[i] - a[j]) for j in range(N) if j != i] + [2.0])
        e1, e2 = tangent_basis(a[i])
        for rf in (0.15, 0.35, 0.6):
            for th in np.linspace(0, 2 * np.pi, 16, endpoint=False):
                v = rf * dmin * (np.cos(th) * e1 + np.sin(th) * e2)
                y = a[i] + v; pts.append(y / np.linalg.norm(y))
        for j in range(i + 1, N):
            y = a[i] + a[j]
            if np.linalg.norm(y) > 1e-8:
                pts.append(y / np.linalg.norm(y))
    return np.array(pts)

def crit_newton(a, ngrid=4000):
    X0 = np.vstack([fib_sphere(ngrid), extra_starts(a)])
    X0 = X0[np.min(np.linalg.norm(X0[:, None, :] - a[None], axis=2), 1) > 1e-3]
    Xs = newton_vec(X0, a)
    pts = []
    for x in Xs:
        x = newton_crit(x, a, maxit=5)
        if x is not None and all(np.linalg.norm(x - q) > 1e-7 for q in pts):
            pts.append(x)
    res = []
    for x in pts:
        H, _ = shess(x, a)
        ev = np.linalg.eigvalsh(H)
        res.append((x, ev))
    return res

# ---------------------------------------------------------------- algebraic method
def rot_random(rng):
    q, _ = np.linalg.qr(rng.standard_normal((3, 3)))
    if np.linalg.det(q) < 0:
        q[:, 0] *= -1
    return q

def stereo(x):  # from north pole e3
    return (x[..., 0] + 1j * x[..., 1]) / (1 - x[..., 2])

def istereo(z):
    z = np.asarray(z, dtype=complex)
    r2 = np.abs(z) ** 2
    return np.stack([2 * z.real / (1 + r2), 2 * z.imag / (1 + r2), (r2 - 1) / (1 + r2)], -1)

def R_parts(alpha):
    N = len(alpha)
    p = np.poly(alpha)[::-1]          # ascending coeffs c_0..c_N
    k = np.arange(N + 1)
    A = (k[1:] * p[1:])               # p' ascending, degree N-1
    B = ((N - k[:-1]) * p[:-1])       # N p - z p' ascending, degree <= N-1
    return p, A, B

def peval(c, z):  # ascending coefficients
    return np.polyval(c[::-1], z)

def crit_algebraic(a, rng):
    """critical points as fixed points of conj(R) in a random chart; returns list of (x, |R'|)."""
    N = len(a)
    Q = rot_random(rng)
    b = a @ Q.T
    alpha = stereo(b)
    p, A, B = R_parts(alpha)
    n = N - 1
    # numerator of R*(R(z)) - z :  sum conj(A_k) A^k B^{n-k} - z sum conj(B_k) A^k B^{n-k}
    Pa = np.polynomial.polynomial
    Apow = [np.array([1.0 + 0j])]
    Bpow = [np.array([1.0 + 0j])]
    for _ in range(n):
        Apow.append(Pa.polymul(Apow[-1], A))
        Bpow.append(Pa.polymul(Bpow[-1], B))
    num1 = np.zeros(1, complex); num2 = np.zeros(1, complex)
    for k in range(n + 1):
        t = Pa.polymul(Apow[k], Bpow[n - k])
        num1 = Pa.polyadd(num1, np.conj(A[k]) * t)
        num2 = Pa.polyadd(num2, np.conj(B[k]) * t)
    P = Pa.polysub(num1, Pa.polymul([0, 1], num2))
    roots = Pa.polyroots(P)
    out = []
    dA = np.arange(1, len(A)) * A[1:]
    dB = np.arange(1, len(B)) * B[1:]
    for z in roots:
        # polish with 2D Newton on F = R - zbar
        for _ in range(50):
            Az, Bz = peval(A, z), peval(B, z)
            R = Az / Bz
            Rp = (peval(dA, z) * Bz - Az * peval(dB, z)) / Bz ** 2
            F = R - np.conj(z)
            # F(z+h) ~ F + Rp h - conj(h): solve Rp h - conj(h) = -F
            J = np.array([[Rp.real - 1, -Rp.imag], [Rp.imag, Rp.real + 1]])
            try:
                h = np.linalg.solve(J, [-F.real, -F.imag])
            except np.linalg.LinAlgError:
                break
            z = z + h[0] + 1j * h[1]
            if abs(h[0] + 1j * h[1]) < 1e-15 * (1 + abs(z)):
                break
        Az, Bz = peval(A, z), peval(B, z)
        R = Az / Bz
        chord = 2 * abs(R - np.conj(z)) / np.sqrt((1 + abs(R) ** 2) * (1 + abs(z) ** 2))
        if chord < 1e-9:
            Rp = (peval(dA, z) * Bz - Az * peval(dB, z)) / Bz ** 2
            x = istereo(z) @ Q    # undo rotation (b = a Q^T, so a = b Q)
            out.append((x, abs(Rp)))
    ded = []
    for x, r in out:
        if all(np.linalg.norm(x - y) > 1e-7 for y, _ in ded):
            ded.append((x, r))
    return ded

def random_config(N, rng):
    v = rng.standard_normal((N, 3))
    return v / np.linalg.norm(v, axis=1)[:, None]
