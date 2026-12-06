"""Exact-ish geometry for the NRY auxiliary inequality (**).

Q = {(x,y): -1 <= x <= 0, Lo(x) <= y <= Up(x)}, Up concave, Lo convex, both piecewise linear,
right side E = {0} x [Lo(0), Up(0)] of length ell, strip condition Lo'(0-) <= Up'(0-).
c_a, c_p = x-coordinates of the centroids of Q and of dQ (dQ includes E and the left side at x=-1).

Functions here work with mpmath mpf (any precision) or floats.
"""
import mpmath as mp


def polygon_from_profiles(xs, up, lo):
    """xs: increasing breakpoints from -1 to 0; up, lo: values at breakpoints.
    Returns counterclockwise vertex list (lower chain left->right, upper chain right->left)."""
    V = [(xs[i], lo[i]) for i in range(len(xs))]
    V += [(xs[i], up[i]) for i in reversed(range(len(xs)))]
    out = []
    for p in V:
        if not out or (out[-1][0] != p[0] or out[-1][1] != p[1]):
            out.append(p)
    if out[0] == out[-1]:
        out.pop()
    return out


def centroids_polygon(V, sqrt=mp.sqrt):
    """V: list of vertices (counterclockwise). Returns (A, cx_area, P, cx_perimeter)."""
    n = len(V)
    A2 = 0
    Mx6 = 0
    P = 0
    Mp = 0
    for i in range(n):
        x0, y0 = V[i]
        x1, y1 = V[(i + 1) % n]
        cr = x0 * y1 - x1 * y0
        A2 += cr
        Mx6 += (x0 + x1) * cr
        L = sqrt((x1 - x0) ** 2 + (y1 - y0) ** 2)
        P += L
        Mp += L * (x0 + x1) / 2
    A = A2 / 2
    return A, Mx6 / (6 * A), P, Mp / P


def value_polygon(V, sqrt=mp.sqrt):
    A, ca, P, cp = centroids_polygon(V, sqrt)
    return cp - ca


def value_via_reduction(xs, up, lo):
    """Computes c_p - c_a through the reduction of Lemma R1 (normalized, h* construction).
    Uses W = (Up-Lo)/ell and h* = (g1(U')+g2(L'))/2 with eps = 1/ell, all piecewise constant."""
    ell = up[-1] - lo[-1]
    eps = 1 / mp.mpf(ell)
    A = 0
    Ma = 0
    H = 0
    X = 0
    for i in range(len(xs) - 1):
        a, b = mp.mpf(xs[i]), mp.mpf(xs[i + 1])
        du = (up[i + 1] - up[i]) / (b - a) / ell
        dl = (lo[i + 1] - lo[i]) / (b - a) / ell
        W0 = (up[i] - lo[i]) / ell
        W1 = (up[i + 1] - lo[i + 1]) / ell
        # W linear on [a,b]
        A += (W0 + W1) / 2 * (b - a)
        Ma += (b - a) * (a * (2 * W0 + W1) + b * (W0 + 2 * W1)) / 6
        hs = ((mp.sqrt(eps ** 2 + du ** 2) - du) + (mp.sqrt(eps ** 2 + dl ** 2) + dl)) / 2
        H += hs * (b - a)
        X += hs * (b * b - a * a) / 2
    cp = (-A / 2 + X) / (1 + H)
    return cp - Ma / A


def check_admissible(xs, up, lo):
    """Checks: xs[0]=-1, xs[-1]=0, Up concave, Lo convex, Up>=Lo at -1, strip condition."""
    ok = (xs[0] == -1) and (xs[-1] == 0)
    su = [(up[i + 1] - up[i]) / (xs[i + 1] - xs[i]) for i in range(len(xs) - 1)]
    sl = [(lo[i + 1] - lo[i]) / (xs[i + 1] - xs[i]) for i in range(len(xs) - 1)]
    ok = ok and all(su[i + 1] <= su[i] for i in range(len(su) - 1))
    ok = ok and all(sl[i + 1] >= sl[i] for i in range(len(sl) - 1))
    ok = ok and (up[0] >= lo[0]) and (up[-1] > lo[-1])
    ok = ok and (sl[-1] <= su[-1])
    return ok
