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

def crit_newton(a, ngrid=4000):
    pts = []
    for x0 in fib_sphere(ngrid):
        if np.min(np.linalg.norm(x0 - a, axis=1)) < 1e-3:
            continue
        x = newton_crit(x0, a)
        if x is not None:
            pts.append(x)
    pts = dedup(pts)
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
            J = np.array([[Rp.real - 1, -Rp.imag], [Rp.imag, -Rp.real - 1]])
            try:
                h = np.linalg.solve(J, [-F.real, -F.imag])
            except np.linalg.LinAlgError:
                break
            z = z + h[0] + 1j * h[1]
            if abs(h[0] + 1j * h[1]) < 1e-15 * (1 + abs(z)):
                break
        Az, Bz = peval(A, z), peval(B, z)
        R = Az / Bz
        if abs(R - np.conj(z)) < 1e-8 * (1 + abs(z)) ** 2:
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
