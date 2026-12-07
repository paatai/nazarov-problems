"""Independent numerics for paper audit 1 (sphere-skeletons).  Single-threaded numpy/scipy.

Configurations are (N,3) arrays of unit vectors.  Critical points of U_A(x) = sum log|x - a_i| are found
(i) as fixed points of f(z) = conj(R(z)), R = p'/(Np - z p'), by Newton's method in a stereographic chart from
grids, over several random rotations, deduplicated on S^2, and (ii) for small N also as roots of the polynomial
numerator of R*(R(z)) - z.  Maxima are cross-checked by iterating f from the critical points of R (Fatou).
Separatrices are integrated on S^2 in R^3.  Evidence only.
"""
import numpy as np
from scipy.integrate import solve_ivp


def rand_rot(rng):
    q, r = np.linalg.qr(rng.standard_normal((3, 3)))
    q = q * np.sign(np.diag(r))
    if np.linalg.det(q) < 0:
        q[:, 0] = -q[:, 0]
    return q


def to_z(x):
    return (x[..., 0] + 1j * x[..., 1]) / (1 - x[..., 2])


def to_x(z):
    z = np.asarray(z, dtype=complex)
    d = 1 + np.abs(z) ** 2
    return np.stack([2 * z.real / d, 2 * z.imag / d, (np.abs(z) ** 2 - 1) / d], axis=-1)


def uniform_points(n, rng):
    v = rng.standard_normal((n, 3))
    return v / np.linalg.norm(v, axis=1, keepdims=True)


def chart_poly(A):
    """A has no point at the north pole.  Returns (P, Q) coefficient arrays (highest degree first):
    P = p', Q = N p - z p'."""
    N = len(A)
    a = to_z(A)
    p = np.poly(a)
    dp = np.polyder(p)
    zdp = np.polymul([1, 0], dp)
    Q = np.polysub(N * p, zdp)
    # strip leading (near-)zero coefficient of Q (degree N-1 at most)
    Q = Q[1:] if abs(Q[0]) < 1e-14 * np.max(np.abs(Q)) else Q
    return dp, Q, a


def R_and_dR(P, Q, z):
    dP, dQ = np.polyder(P), np.polyder(Q)
    Pz, Qz = np.polyval(P, z), np.polyval(Q, z)
    R = Pz / Qz
    dR = (np.polyval(dP, z) * Qz - Pz * np.polyval(dQ, z)) / Qz ** 2
    return R, dR


def newton_chart(P, Q, z0, iters=60):
    z = z0.astype(complex).copy()
    for _ in range(iters):
        R, dR = R_and_dR(P, Q, z)
        F = R - np.conj(z)
        den = np.abs(dR) ** 2 - 1
        den = np.where(np.abs(den) < 1e-14, 1e-14, den)
        step = (-np.conj(F) - np.conj(dR) * F) / den
        # damp large steps
        big = np.abs(step) > 0.5 * (1 + np.abs(z))
        step = np.where(big, step / np.abs(step) * 0.5 * (1 + np.abs(z)), step)
        z = z + step
        z = np.where(np.isfinite(z), z, 0)
    R, dR = R_and_dR(P, Q, z)
    res = np.abs(R - np.conj(z)) / (1 + np.abs(z))
    return z, res, np.abs(dR)


def fib_grid(n):
    i = np.arange(n) + 0.5
    phi = np.arccos(1 - 2 * i / n)
    th = np.pi * (1 + 5 ** 0.5) * i
    return np.stack([np.cos(th) * np.sin(phi), np.sin(th) * np.sin(phi), np.cos(phi)], axis=1)


def crit_points(A, rng, nrot=4, ngrid=1500, tol=1e-10):
    """Critical points of U_A on S^2 (unit vectors) with |R'| (chart-independent)."""
    N = len(A)
    found_x, found_d = [], []
    grid = fib_grid(ngrid)
    for _ in range(nrot):
        Rot = rand_rot(rng)
        B = A @ Rot.T
        if np.max(B[:, 2]) > 0.999:
            continue
        P, Q, a = chart_poly(B)
        g = grid[grid[:, 2] < 0.8]  # starts with |z| <= 3
        iu, ju = np.triu_indices(N, 1)
        mid = B[iu] + B[ju]
        mid = mid[np.linalg.norm(mid, axis=1) > 1e-9]
        mid = mid / np.linalg.norm(mid, axis=1, keepdims=True)
        mid = mid[mid[:, 2] < 0.8]
        z0 = np.concatenate([to_z(g), to_z(mid), a + 0.05 * np.exp(2j * np.pi * rng.random(len(a)))])
        z, res, adR = newton_chart(P, Q, z0, iters=100)
        dmin = np.min(np.abs(z[:, None] - a[None, :]), axis=1)
        ok = (res < tol) & (np.abs(z) < 10) & (dmin > 1e-6)
        xs = to_x(z[ok]) @ Rot  # back to original frame
        found_x.append(xs)
        found_d.append(adR[ok])
    X = np.concatenate(found_x)
    D = np.concatenate(found_d)
    pts, ds = [], []
    for x, d in zip(X, D):
        if all(np.linalg.norm(x - y) > 1e-6 for y in pts):
            pts.append(x)
            ds.append(d)
    return np.array(pts), np.array(ds)


def poly_crit(A, rng):
    """Roots of the numerator of R*(R(z)) - z (degree (N-1)^2+1), Newton-polished, filtered."""
    N = len(A)
    Rot = rand_rot(rng)
    B = A @ Rot.T
    P, Q, a = chart_poly(B)
    n = N - 1
    P = np.concatenate([np.zeros(n + 1 - len(P)), P])
    Q = np.concatenate([np.zeros(n + 1 - len(Q)), Q])
    Pc, Qc = np.conj(P[::-1]), np.conj(Q[::-1])  # ascending coefficients of R*'s parts
    num = np.zeros(1, dtype=complex)
    den = np.zeros(1, dtype=complex)
    for k in range(n + 1):
        term = np.array([1.0 + 0j])
        for _ in range(k):
            term = np.polymul(term, P)
        for _ in range(n - k):
            term = np.polymul(term, Q)
        num = np.polyadd(num, Pc[k] * term)
        den = np.polyadd(den, Qc[k] * term)
    eq = np.polysub(num, np.polymul([1, 0], den))
    roots = np.roots(eq)
    z, res, adR = newton_chart(P, Q, roots, iters=30)
    dmin = np.min(np.abs(z[:, None] - a[None, :]), axis=1)
    ok = (res < 1e-9) & (dmin > 1e-6)
    xs = to_x(z[ok]) @ Rot
    pts, ds = [], []
    for x, d in zip(xs, adR[ok]):
        if all(np.linalg.norm(x - y) > 1e-6 for y in pts):
            pts.append(x)
            ds.append(d)
    return np.array(pts), np.array(ds)


def fatou_maxima(A, rng, iters=3000):
    """Attracting fixed points of f = conj o R, found by iterating f from the critical points of R."""
    N = len(A)
    Rot = rand_rot(rng)
    B = A @ Rot.T
    P, Q, a = chart_poly(B)
    crit = np.roots(np.polysub(np.polymul(np.polyder(P), Q), np.polymul(P, np.polyder(Q))))
    starts = list(crit)
    if len(crit) < 2 * N - 4:  # a critical point at infinity: start at f(inf)
        lead = P[0] / Q[0] if len(P) == len(Q) else 0.0
        starts.append(np.conj(lead))
    z = np.array(starts, dtype=complex)
    for _ in range(iters):
        R, _ = R_and_dR(P, Q, z)
        z = np.conj(R)
        z = np.where(np.isfinite(z) & (np.abs(z) < 1e8), z, 1e8)
    R, dR = R_and_dR(P, Q, z)
    fixed = (np.abs(np.conj(R) - z) < 1e-9 * (1 + np.abs(z))) & (np.abs(dR) < 1)
    xs = to_x(z[fixed]) @ Rot
    pts = []
    for x in xs:
        if all(np.linalg.norm(x - y) > 1e-6 for y in pts):
            pts.append(x)
    return np.array(pts)


def grad_S(x, A):
    """Spherical gradient of U_A at x (unit vector)."""
    d = x[None, :] - A
    g = np.sum(d / np.sum(d * d, axis=1)[:, None], axis=0)
    return g - np.dot(g, x) * x


def hess_S(x, A, h=1e-5):
    """Spherical Hessian at a critical point x, as a 2x2 matrix in an orthonormal tangent basis."""
    e = np.array([1.0, 0, 0]) if abs(x[0]) < 0.9 else np.array([0, 1.0, 0])
    t1 = e - np.dot(e, x) * x
    t1 /= np.linalg.norm(t1)
    t2 = np.cross(x, t1)
    T = [t1, t2]
    H = np.zeros((2, 2))
    U = lambda y: np.sum(np.log(np.linalg.norm(y[None, :] - A, axis=1)))
    for i in range(2):
        for j in range(2):
            def geo(s, t):
                v = s * T[i] + t * T[j]
                nv = np.linalg.norm(v)
                return x if nv == 0 else x * np.cos(nv) + v / nv * np.sin(nv)
            H[i, j] = (U(geo(h, h)) - U(geo(h, -h)) - U(geo(-h, h)) + U(geo(-h, -h))) / (4 * h * h)
    return H, T


def trace_sep(x0, A, maxima, ascending=True, rtol=1e-10, smax=40.0):
    """Follow the (ascending or descending) gradient curve from x0 with unit speed on S^2; return the index of the
    maximum (ascending) or of the point of A (descending) reached, or -1."""
    sgn = 1.0 if ascending else -1.0
    targets = maxima if ascending else A

    def rhs(s, y):
        x = y / np.linalg.norm(y)
        g = sgn * grad_S(x, A)
        ng = np.linalg.norm(g)
        return g / ng if ng > 0 else g

    def hit(s, y):
        x = y / np.linalg.norm(y)
        return np.min(np.linalg.norm(targets - x[None, :], axis=1)) - 2e-3
    hit.terminal = True
    sol = solve_ivp(rhs, (0, smax), x0, method="DOP853", rtol=rtol, atol=1e-12, events=hit, max_step=0.05)
    x = sol.y[:, -1] / np.linalg.norm(sol.y[:, -1])
    dist = np.linalg.norm(targets - x[None, :], axis=1)
    k = int(np.argmin(dist))
    return k if dist[k] < 3e-3 else -1


def skeleton(A, crit, adR):
    """Edges of K_A (pairs of maxima) and of G_A (pairs of points of A), one per saddle."""
    maxima = crit[adR < 1]
    saddles = crit[adR > 1]
    K_edges, G_edges = [], []
    for s in saddles:
        H, T = hess_S(s, A)
        w, V = np.linalg.eigh(H)
        vneg = V[0, 0] * T[0] + V[1, 0] * T[1]  # negative eigenvalue: descending separatrices
        vpos = V[0, 1] * T[0] + V[1, 1] * T[1]  # positive eigenvalue: ascending separatrices
        eps = 1e-4
        ke, ge = [], []
        for sg in (1, -1):
            y = s + sg * eps * vpos
            ke.append(trace_sep(y / np.linalg.norm(y), A, maxima, True))
            y = s + sg * eps * vneg
            ge.append(trace_sep(y / np.linalg.norm(y), A, maxima, False))
        K_edges.append(tuple(ke))
        G_edges.append(tuple(ge))
    return maxima, saddles, K_edges, G_edges
