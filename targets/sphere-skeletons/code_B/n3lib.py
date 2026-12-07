"""Small library for N = 3 (constructor B). Numerics only (no rigour claimed here)."""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np
from scipy.integrate import solve_ivp

om = np.exp(2j * np.pi / 3)

def istereo(z):
    z = complex(z)
    if not np.isfinite(abs(z)):
        return np.array([0.0, 0.0, 1.0])
    r2 = abs(z) ** 2
    return np.array([2 * z.real, 2 * z.imag, r2 - 1]) / (1 + r2)

def stereo(x):
    return (x[0] + 1j * x[1]) / (1 - x[2])

def sgrad(x, A):
    d = x - A
    g = np.sum(d / np.sum(d * d, 1)[:, None], 0)
    return g - x * (x @ g)

def tangent_basis(x):
    t = np.array([1.0, 0, 0]) if abs(x[0]) < 0.9 else np.array([0, 1.0, 0])
    e1 = t - x * (x @ t); e1 /= np.linalg.norm(e1)
    return e1, np.cross(x, e1)

def shess(x, A):
    d = x - A
    r2 = np.sum(d * d, 1)
    H = np.sum(np.eye(3)[None] / r2[:, None, None] - 2 * d[:, :, None] * d[:, None, :] / (r2 ** 2)[:, None, None], 0)
    g = np.sum(d / r2[:, None], 0)
    e1, e2 = tangent_basis(x)
    E = np.stack([e1, e2], 1)
    return E.T @ H @ E - (x @ g) * np.eye(2), E

def rot_random(rng):
    q, _ = np.linalg.qr(rng.standard_normal((3, 3)))
    if np.linalg.det(q) < 0:
        q[:, 0] *= -1
    return q

def crit_points(A, rng):
    """critical points of U_A (N=3) as fixed points of conj(R) in a random chart; returns list of (x, |R'|)."""
    Q = rot_random(rng)
    B = A @ Q.T
    al = np.array([stereo(b) for b in B])
    p = np.poly(al)                      # descending
    dp = np.polyder(p)
    num = dp                              # R = p'/(3p - z p')
    den = np.polysub(3 * p, np.polymul([1, 0], dp))
    den = np.trim_zeros(den, 'f')
    # fixed points of conj R: R(z) = conj z ;  apply conj: conj(R(z)) = z  -> R*(R(z)) = z
    numc, denc = np.conj(num), np.conj(den)
    # R*(w) = numc(w)/denc(w) with w = num/den (degree 2):  numc(num/den) * den^2 = z * denc(num/den) * den^2
    def homog(coef, a, b, deg):  # sum coef_k a^k b^(deg-k), coef descending of degree deg
        out = np.zeros(1, complex)
        n = len(coef) - 1
        for i, c in enumerate(coef):
            k = n - i
            term = np.array([c], complex)
            for _ in range(k): term = np.polymul(term, a)
            for _ in range(deg - k): term = np.polymul(term, b)
            out = np.polyadd(out, term)
        return out
    deg = 2
    P1 = homog(np.concatenate([np.zeros(deg + 1 - len(numc)), numc]), num, den, deg)
    P2 = homog(np.concatenate([np.zeros(deg + 1 - len(denc)), denc]), num, den, deg)
    P = np.polysub(P1, np.polymul([1, 0], P2))
    roots = np.roots(P)
    out = []
    for z in roots:
        for _ in range(60):
            Az, Bz = np.polyval(num, z), np.polyval(den, z)
            R = Az / Bz
            Rp = (np.polyval(np.polyder(num), z) * Bz - Az * np.polyval(np.polyder(den), z)) / Bz ** 2
            F = R - np.conj(z)
            J = np.array([[Rp.real - 1, -Rp.imag], [Rp.imag, Rp.real + 1]])
            try:
                h = np.linalg.solve(J, [-F.real, -F.imag])
            except np.linalg.LinAlgError:
                break
            z = z + h[0] + 1j * h[1]
            if abs(h[0] + 1j * h[1]) < 1e-15 * (1 + abs(z)):
                break
        Az, Bz = np.polyval(num, z), np.polyval(den, z)
        R = Az / Bz
        Rp = (np.polyval(np.polyder(num), z) * Bz - Az * np.polyval(np.polyder(den), z)) / Bz ** 2
        chord = 2 * abs(R - np.conj(z)) / np.sqrt((1 + abs(R) ** 2) * (1 + abs(z) ** 2))
        if chord < 1e-8:
            x = istereo(z) @ Q
            if all(np.linalg.norm(x - y) > 1e-6 for y, _ in out):
                out.append((x, abs(Rp)))
    return out

def mob_from3(z, w):
    """2x2 matrix of the Moebius map sending w[k] -> z[k] (finite complex numbers)."""
    def to01inf(a, b, c):
        return np.array([[b - c, -a * (b - c)], [b - a, -c * (b - a)]], complex)
    return np.linalg.inv(to01inf(*z)) @ to01inf(*w)

def mob(M, w):
    if not np.isfinite(abs(w)):
        return M[0, 0] / M[1, 0] if M[1, 0] != 0 else np.inf
    den = M[1, 0] * w + M[1, 1]
    return (M[0, 0] * w + M[0, 1]) / den if den != 0 else np.inf

def circle_plane(P):
    """plane n.x = d (d >= 0) through points P on the sphere; small cap is {n.x > d}."""
    n = np.cross(P[1] - P[0], P[2] - P[0]); n /= np.linalg.norm(n)
    d = n @ P[0]
    if d < 0:
        n, d = -n, -d
    return n, d

def config_from_c(t, zeta, psi=0.0):
    """configuration a_k = M(omega^k), M = k^{-1} o (w -> e^t w) o k, k a rotation with k(zeta) = 0."""
    zeta = complex(zeta)
    k = np.array([[1, -zeta], [np.conj(zeta), 1]], complex)   # w -> (w - zeta)/(1 + conj(zeta) w)
    a = np.diag([np.exp(t / 2), np.exp(-t / 2)]).astype(complex)
    M = np.linalg.inv(k) @ a @ k
    return np.array([istereo(mob(M, om ** j)) for j in range(3)]), M
