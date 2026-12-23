# Curated by Paata Ivanisvili
# Second paper audit of version 3: a small independent tool for the flow of -grad U_A on the sphere.
# Critical points: zeros of the field (10.1), found by Newton's method on the sphere from many starting points; the count M - S = 2 - N is used as a completeness test.
# Separatrices: integration of the field in R^3 (unit speed, projected to the sphere).
import numpy as np

np.seterr(divide="ignore", invalid="ignore")


def to_sphere(z):
    z = np.asarray(z, complex)
    n = 1 + np.abs(z) ** 2
    return np.stack([2 * z.real / n, 2 * z.imag / n, (np.abs(z) ** 2 - 1) / n], -1)


def dist2(x, A):
    """1 - x.a = |x-a|^2/2, computed from the difference to avoid cancellation near the points of A."""
    return 0.5 * ((x[..., None, :] - A) ** 2).sum(-1)


def field(x, A):
    """X_A(x) = (1/2) sum P_x(a)/(1 - x.a), formula (10.1); x has shape (..., 3)."""
    d = dist2(x, A)
    v = 0.5 * (1 / d) @ A
    return v - (v * x).sum(-1, keepdims=True) * x


def potential(x, A):
    return 0.5 * np.log(2 - 2 * (x @ A.T)).sum(-1)


def hessian(x, A):
    """2x2 matrix of the derivative of grad U = -X in an orthonormal tangent basis."""
    h = 1e-5
    e = np.linalg.svd(x[None, :])[2][1:]
    H = np.zeros((2, 2))
    for i in range(2):
        for s in (1, -1):
            y = x + s * h * e[i]
            y /= np.linalg.norm(y)
            H[i] += -s * (e @ field(y, A)) / (2 * h)
    return 0.5 * (H + H.T), e


def critical_points(A, rng, starts=4000, near=-3):
    N = len(A)
    x = rng.normal(size=(starts, 3))
    # many starting points close to the points of A as well
    k = starts // 2
    x[:k] = A[rng.integers(0, N, k)] + rng.normal(size=(k, 3)) * (10 ** rng.uniform(near, 0, k))[:, None]
    x /= np.linalg.norm(x, axis=1, keepdims=True)
    # Newton's method in the tangent plane with a limited step
    for _ in range(60):
        F = -field(x, A)
        d = dist2(x, A)
        t = np.where(np.abs(x[:, [2]]) < 0.9, np.array([[0, 0, 1.0]]), np.array([[1.0, 0, 0]]))
        e1 = np.cross(t, x)
        e1 /= np.linalg.norm(e1, axis=1, keepdims=True)
        e2 = np.cross(x, e1)
        # Hess U(u,v) = -(1/2) sum (u.a)(v.a)/(1-x.a)^2 + (1/2) sum (x.a)/(1-x.a) <u,v>
        a1, a2 = e1 @ A.T, e2 @ A.T
        g = 0.5 * ((x @ A.T) / d).sum(1)
        h11 = -0.5 * (a1 * a1 / d ** 2).sum(1) + g
        h22 = -0.5 * (a2 * a2 / d ** 2).sum(1) + g
        h12 = -0.5 * (a1 * a2 / d ** 2).sum(1)
        f1, f2 = (F * e1).sum(1), (F * e2).sum(1)
        det = h11 * h22 - h12 ** 2
        det = np.where(np.abs(det) < 1e-14, 1e-14, det)
        s1 = -(h22 * f1 - h12 * f2) / det
        s2 = -(h11 * f2 - h12 * f1) / det
        dist = np.sqrt(2 * d.min(1))
        step = np.hypot(s1, s2)
        c = np.minimum(1, 0.3 * dist / np.maximum(step, 1e-300))
        x = x + (c * s1)[:, None] * e1 + (c * s2)[:, None] * e2
        x /= np.linalg.norm(x, axis=1, keepdims=True)
    # scale-invariant criterion, because |X| is of the size 1/distance near clusters of points
    good = np.linalg.norm(field(x, A), axis=1) * np.linalg.norm(x[:, None, :] - A[None], axis=2).min(1) < 1e-9
    pts = []
    for y in x[good]:
        if all(np.linalg.norm(y - q) > 1e-3 * min(1e-3, np.linalg.norm(A - y, axis=1).min()) for q in pts):
            pts.append(y)
    maxima, saddles = [], []
    for y in pts:
        H, e = hessian(y, A)
        w, V = np.linalg.eigh(H)
        if w[1] < 0:
            maxima.append(y)
        elif w[0] < 0 < w[1]:
            saddles.append((y, V[:, 0] @ e, V[:, 1] @ e))   # down direction, up direction
    return maxima, saddles


def follow(x, A, targets, sign, hmax=0.01, smax=60.0, tol=1e-3):
    """Follow sign * X_A (unit speed) until x is within tol of a target; returns its index or -1."""
    s = 0.0
    while s < smax:
        d = np.linalg.norm(targets - x, axis=1)
        i = d.argmin()
        if d[i] < tol:
            return i
        da = np.linalg.norm(A - x, axis=1).min()
        h = min(hmax, 0.2 * d[i], 0.2 * da + 1e-5)

        def g(y):
            y = y / np.linalg.norm(y)
            v = sign * field(y, A)
            return v / max(np.linalg.norm(v), 1e-300)
        k1 = g(x); k2 = g(x + h / 2 * k1); k3 = g(x + h / 2 * k2); k4 = g(x + h * k3)
        x = x + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        x /= np.linalg.norm(x)
        s += h
    return -1


def skeleton(A, rng, **kw):
    """maxima, saddles, list of (zero pair, maximum pair) for every saddle."""
    m, s = critical_points(A, rng, **kw)
    M = np.array(m).reshape(-1, 3)
    out = []
    for (y, dn, up) in s:
        eps = 1e-4 * min(1, np.linalg.norm(A - y, axis=1).min())
        z = [follow(y + t * eps * dn, A, A, +1) for t in (1, -1)]
        q = [follow(y + t * eps * up, A, M, -1) for t in (1, -1)]
        out.append((tuple(z), tuple(q)))
    return M, s, out
