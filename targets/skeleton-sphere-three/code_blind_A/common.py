# Curated by Paata Ivanisvili
# Three points on the sphere: potential U = sum log|x - a_i|, flow X = -grad U.
# Plane coordinate: stereographic projection; U = log|P(w)| - (3/2) log(1+|w|^2) + const.
import numpy as np
from scipy.integrate import solve_ivp


def stereo(x):
    """S^2 -> C (projection from the north pole)."""
    return (x[..., 0] + 1j * x[..., 1]) / (1 - x[..., 2])


def inv_stereo(w):
    d = 1 + abs(w) ** 2
    return np.stack([2 * np.real(w) / d, 2 * np.imag(w) / d, (abs(w) ** 2 - 1) / d], axis=-1)


def chord(w, v):
    """Chordal distance on the unit sphere."""
    return 2 * abs(w - v) / np.sqrt((1 + abs(w) ** 2) * (1 + abs(v) ** 2))


def critical_points(al, tol=1e-7):
    """All critical points for the points al (3 complex numbers).
    Critical equation: conj(w) = R(w), R = (3w^2+2p2 w+p1)/(p2 w^2+2p1 w+3p0).
    Returns list of (w, |R'(w)|): |R'| < 1 local maximum, |R'| > 1 saddle."""
    p = np.poly(al)                       # w^3 + p2 w^2 + p1 w + p0
    p2, p1, p0 = p[1], p[2], p[3]
    A = np.array([3, 2 * p2, p1], complex)
    B = np.array([p2, 2 * p1, 3 * p0], complex)
    Ac, Bc = A.conj(), B.conj()
    # w = Rbar(R(w)) = (3A^2 + 2 conj(p2) A B + conj(p1) B^2)/(conj(p2) A^2 + 2conj(p1) A B + 3conj(p0) B^2)
    AA, AB, BB = np.polymul(A, A), np.polymul(A, B), np.polymul(B, B)
    num = Ac[0] * AA + Ac[1] * AB + Ac[2] * BB
    den = Bc[0] * AA + Bc[1] * AB + Bc[2] * BB
    pol = np.polysub(np.polymul([1, 0], den), num)
    out = []
    for w in np.roots(pol):
        for _ in range(60):               # Newton for F(w) = conj(w) B(w) - A(w)
            a, b = np.polyval(A, w), np.polyval(B, w)
            F = np.conj(w) * b - a
            Fw = np.conj(w) * np.polyval(np.polyder(B), w) - np.polyval(np.polyder(A), w)
            Fwb = b
            det = abs(Fw) ** 2 - abs(Fwb) ** 2
            if det == 0:
                break
            dw = (-F * np.conj(Fw) + np.conj(F) * Fwb) / det
            if abs(dw) > 0.1 * (1 + abs(w)):
                break
            w = w + dw
            if abs(dw) < 1e-15 * (1 + abs(w)):
                break
        a, b = np.polyval(A, w), np.polyval(B, w)
        scale = (1 + abs(w) ** 2) * (np.abs(A).sum() + np.abs(B).sum()) * (1 + abs(w))
        if abs(np.conj(w) * b - a) < tol * scale:
            Rp = (np.polyval(np.polyder(A), w) * b - a * np.polyval(np.polyder(B), w)) / b ** 2
            if all(chord(w, v) > 1e-8 for v, _ in out):
                out.append((w, abs(Rp)))
    return out


def normal_form(al, s):
    """Rotate the sphere so that the critical point s goes to infinity and the principal axis to R.
    Returns (roots w_j, g = f^2, d, order-preserving list); reflections make Re d <= 0, Im d <= 0."""
    w = (1 + np.conj(s) * al) / (al - s)
    S2 = np.sum(w ** 2)
    w = w * np.exp(-0.5j * np.angle(S2))
    d = -np.prod(w)
    if d.real > 0:
        w = -np.conj(w)
    if d.imag > 0:
        w = np.conj(w)
    return w, abs(S2) / 6, -np.prod(w)


def separatrix(w_roots, g, d, sign, xi0=None, rtol=1e-10, tmax=400.0):
    """Descending separatrix of the saddle at infinity (sign=+1: along +R, -1: along -R).
    Spherical speed = harmonic mean type distance to A (smooth, exponential approach to the sinks).
    Returns (index of the end point or None, trajectory)."""
    dmin = min(chord(w_roots[i], w_roots[j]) for i in range(3) for j in range(i))
    if xi0 is None:
        xi0 = 1e-4 * min(1.0, 1.0 / (1 + abs(d)), 1 / (1 + np.max(abs(w_roots))))
    c = d.imag / (6 * g + 1)
    z = sign * xi0 + 1j * c * xi0 ** 2     # W^u: eta = c xi^2 + O(xi^3) in z = 1/w
    w0 = 1 / z

    def rhs(t, y):
        w = y[0] + 1j * y[1]
        N = w * w - g + 2 * g * abs(w) ** 2 - d * np.conj(w)
        P = w ** 3 - 3 * g * w + d
        V = -P * np.conj(N)
        q = (1 + abs(w) ** 2) / 2
        speed = 1 / sum(1 / chord(w, r) for r in w_roots)
        V = V / abs(V) * q * speed
        return [V.real, V.imag]

    def hit(t, y):
        w = y[0] + 1j * y[1]
        return min(chord(w, r) for r in w_roots) - 1e-3 * dmin
    hit.terminal = True
    sol = solve_ivp(rhs, (0, tmax), [w0.real, w0.imag], method="DOP853", rtol=rtol,
                    atol=1e-2 * rtol * min(abs(w_roots[i] - w_roots[j]) for i in range(3) for j in range(i)),
                    events=hit)
    w = sol.y[0] + 1j * sol.y[1]
    if len(sol.t_events[0]) == 0:
        return None, w
    return int(np.argmin([chord(w[-1], r) for r in w_roots])), w


def random_sphere(rng, n=3):
    x = rng.normal(size=(n, 3))
    return x / np.linalg.norm(x, axis=1)[:, None]
