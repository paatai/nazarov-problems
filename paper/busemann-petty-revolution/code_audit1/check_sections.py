"""Independent numerical tests for Sections 2, 3 and 4 of the paper (evidence only).

Bodies of type (p,q) are given by a meridian M: a planar convex body that is symmetric with respect to both axes.
Everything on the left sides is computed from the definition (integration over the hyperplane section in
Cartesian coordinates, or over the boundary), never from the formula under test.
"""
import numpy as np
from scipy.integrate import quad
from scipy.special import gamma
rng = np.random.default_rng(20261221)


def om(m):
    return np.pi ** (m / 2) / gamma(m / 2 + 1)


# ---- meridians: |x/a|^s + |z/b|^t <= 1 and intersections of ellipses (corners) ------------------------------------
class Lp:
    def __init__(s, a, b, k, l):
        s.a, s.b, s.k, s.l = a, b, k, l
        s.R, s.Z = a, b

    def rho(s, be):
        x, z = np.sin(be) / s.a, np.cos(be) / s.b
        lo, hi = np.zeros_like(be), np.full_like(be, 4 * max(s.a, s.b))
        for _ in range(80):
            m = (lo + hi) / 2
            inside = np.abs(m * x) ** s.k + np.abs(m * z) ** s.l <= 1
            lo, hi = np.where(inside, m, lo), np.where(inside, hi, m)
        return lo

    def chi(s, z):
        return s.a * np.maximum(1 - (np.abs(z) / s.b) ** s.l, 0) ** (1 / s.k)

    def zeta(s, x):
        return s.b * np.maximum(1 - (np.abs(x) / s.a) ** s.k, 0) ** (1 / s.l)


class Inter:
    """intersection of ellipses with half axes (a_i,b_i): has corners"""

    def __init__(s, ell):
        s.e = np.array(ell, float)
        s.R, s.Z = s.e[:, 0].min(), s.e[:, 1].min()

    def rho(s, be):
        be = np.asarray(be)[..., None]
        return (1 / np.sqrt((np.sin(be) / s.e[:, 0]) ** 2 + (np.cos(be) / s.e[:, 1]) ** 2)).min(-1)

    def chi(s, z):
        z = np.asarray(z)[..., None]
        return (s.e[:, 0] * np.sqrt(np.maximum(1 - (z / s.e[:, 1]) ** 2, 0))).min(-1)

    def zeta(s, x):
        x = np.asarray(x)[..., None]
        return (s.e[:, 1] * np.sqrt(np.maximum(1 - (x / s.e[:, 0]) ** 2, 0))).min(-1)


def meridian_h(M, phi):
    be = np.linspace(0, np.pi / 2, 200001)
    r = M.rho(be)
    v = r * np.cos(be - phi)
    i = int(np.argmax(v))
    return v[i], r[i] * np.sin(be[i]), r[i] * np.cos(be[i])


# ---- (2.7): a(phi) = E G(S^2 sin^2 phi + (1-S^2) B) against a direct section volume ------------------------------
def sec_direct(M, p, q, phi, N=400000):
    """Monte-Carlo-free: volume of K cap theta^perp by the projection onto (xi,0)^perp, with the inner integral over Y
    in cylindrical coordinates (this is formula (4.2) of the paper and is itself tested below by plain Monte Carlo)."""
    u = np.cos(phi) / np.sin(phi)
    n = p + q
    if q == 1:
        f = lambda t: np.maximum(M.chi(t) ** 2 - (u * t) ** 2, 0) ** ((p - 1) / 2)
        val = 2 * quad(lambda t: float(f(t)), 0, M.Z, limit=400)[0]
    else:
        # Y = |Y|(c eta + ...), density of c on S^{q-1}
        cn = quad(lambda th: np.sin(th) ** (q - 2), 0, np.pi)[0]

        def inner(t):
            g = lambda th: float(np.maximum(M.chi(t) ** 2 - (u * t * np.cos(th)) ** 2, 0) ** ((p - 1) / 2)) * np.sin(th) ** (q - 2)
            return quad(g, 0, np.pi, limit=200)[0] / cn
        val = q * om(q) * quad(lambda t: t ** (q - 1) * inner(t), 0, M.Z, limit=200)[0]
    return om(p - 1) * val / np.sin(phi)


def sec_mc(M, p, q, phi, N=4000000):
    """plain Monte Carlo in an orthonormal basis of theta^perp"""
    n = p + q
    L = np.hypot(M.R, M.Z)
    y = rng.uniform(-L, L, size=(N, n - 1))
    # basis: e = (-cos phi xi, sin phi eta); then xi^perp (p-1 coordinates), eta^perp (q-1 coordinates)
    s = y[:, 0]
    X2 = (s * np.cos(phi)) ** 2 + (y[:, 1:p] ** 2).sum(1)
    Y2 = (s * np.sin(phi)) ** 2 + (y[:, p:] ** 2).sum(1)
    inside = np.sqrt(X2) <= np.where(np.sqrt(Y2) <= M.Z, M.chi(np.sqrt(Y2)), -1)
    m = inside.mean()
    V = (2 * L) ** (n - 1)
    return V * m, V * np.sqrt(m * (1 - m) / N)


def sec_formula(M, p, q, phi, N=4000000):
    """(2.7) by sampling the claimed laws of S and B"""
    n = p + q
    if n == 3:
        S2 = np.cos(rng.uniform(0, np.pi, N)) ** 2
    else:
        S2 = rng.beta(0.5, (n - 2) / 2, N)
    B = np.zeros(N) if q == 1 else (np.ones(N) if p == 1 else rng.beta((q - 1) / 2, (p - 1) / 2, N))
    tau = np.clip(S2 * np.sin(phi) ** 2 + (1 - S2) * B, 0, 1)
    G = M.rho(np.arccos(np.sqrt(tau))) ** (n - 1)
    return om(n - 1) * G.mean(), om(n - 1) * G.std() / np.sqrt(N), S2.mean()


if __name__ == "__main__":
    bodies = [("L(1,1.7;3,1.4)", Lp(1, 1.7, 3, 1.4)), ("L(1.3,.6;1.2,4)", Lp(1.3, .6, 1.2, 4)), ("ellipses", Inter([(1, 2), (2, 1.1), (1.2, 1.3)]))]
    print("section volumes: Monte Carlo | formula (2.7) sampled | formula (4.2) by quadrature; E S^2 (n-1)")
    for (p, q) in [(2, 1), (3, 1), (1, 2), (2, 2), (3, 2), (2, 3), (5, 1), (4, 3)]:
        for name, M in bodies[:3]:
            for phi in (0.35, 1.2):
                a, ea = sec_mc(M, p, q, phi, 1000000)
                b, eb, s2 = sec_formula(M, p, q, phi, 1000000)
                c = sec_direct(M, p, q, phi) if p >= 2 else np.nan   # (4.2) is stated for p >= 2 only
                flag = "" if abs(a - b) < 5 * np.hypot(ea, eb) and (p < 2 or abs(b - c) < 5 * eb + 1e-6 * abs(c)) else "   <-- CHECK"
                print(f"({p},{q}) {name:16s} phi={phi:4.2f}  {a:9.5f}+-{ea:.5f} | {b:9.5f}+-{eb:.5f} | {c:9.5f} | {s2 * (p + q - 1):.4f}{flag}")
