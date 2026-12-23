# Curated by Paata Ivanisvili
"""Check of the ingredients of Theorem B of blind_reconstruction_A.md (Problem 5 for O(p)xO(q)-invariant bodies without smoothness).  Evidence only.
(1) (1.4), (3.1), (3.2) for bodies whose meridian is a POLYGON (corners, edges, facets), against each other.
(2) Step 2: for h~ = 1/A_K and any K, mu~ = z~/cos(phi) >= c > 0 up to phi = pi/2, also for double cones and cylinders (mu = 0, resp. infinite there).
(3) Step 5a: for p,q >= 2 ONE turn h~ = 1/A maps [inf kappa, sup kappa] strictly inside, uniformly up to phi = 0 and pi/2; random bodies with corners.
kappa = x/(z tan phi)."""
import numpy as np
from math import gamma, pi
import loops as L

om = lambda m: pi ** (m / 2) / gamma(m / 2 + 1)
area = lambda m: 2 * pi ** (m / 2) / gamma(m / 2)          # |S^{m-1}|


def sphere_nodes(p, q, Na=240, Nb=160):
    """nodes for (|b|^2, c^2) on S^{n-2} in R^{p-1}xR^{q-1}xR, weights = probability"""
    n = p + q
    al = (np.arange(Na) + .5) * pi / 2 / Na
    if q == 1:
        w = np.sin(al) ** (n - 3)
        return np.zeros(Na), np.cos(al) ** 2, w / w.sum()
    if p == 1:
        w = np.sin(al) ** (n - 3)
        return np.sin(al) ** 2, np.cos(al) ** 2, w / w.sum()
    be = (np.arange(Nb) + .5) * pi / 2 / Nb
    A, B = np.meshgrid(al, be, indexing="ij")
    w = np.sin(A) ** (n - 3) * np.cos(B) ** (p - 2) * np.sin(B) ** (q - 2)
    return (np.sin(A) ** 2 * np.sin(B) ** 2).ravel(), (np.cos(A) ** 2).ravel(), (w / w.sum()).ravel()


class Poly:
    """meridian polygon, vertices in the first quadrant from (0,P) or (r,P) to (Q,0) or (Q,H)"""
    def __init__(self, V):
        self.V = np.array(V, float); d = np.diff(self.V, axis=0)
        self.nu = np.arctan2(-d[:, 1], d[:, 0])             # normal angle of each edge from the t-axis: normal = (-dt, ds)
        self.off = np.sin(self.nu) * self.V[:-1, 0] + np.cos(self.nu) * self.V[:-1, 1]
        lines = [(self.nu[i], self.off[i]) for i in range(len(self.nu))]
        if self.V[0, 0] > 0: lines.append((0.0, self.V[0, 1]))
        if self.V[-1, 1] > 0: lines.append((pi / 2, self.V[-1, 0]))
        self.lines = np.array(lines)

    def rho_nu(self, v):
        s, t = np.sqrt(1 - v), np.sqrt(v)
        den = np.sin(self.lines[:, 0])[:, None] * s.ravel() + np.cos(self.lines[:, 0])[:, None] * t.ravel()
        R = self.lines[:, 1][:, None] / np.maximum(den, 1e-300)
        k = R.argmin(0)
        return R[k, np.arange(R.shape[1])].reshape(v.shape), self.lines[k, 0].reshape(v.shape)

    def r(self, t):
        z = self.V[:, 1][::-1]; x = self.V[:, 0][::-1]
        return np.interp(t, z, x)


def gdg(body, v, n):
    rho, nu = body.rho_nu(v)
    psi = np.arccos(np.sqrt(v))
    g = rho ** (n - 1)
    return g, (n - 1) * g * np.tan(nu - psi) / (2 * np.sin(psi) * np.cos(psi))


def A_dA(body, phi, p, q, nodes):
    n = p + q; b2, c2, w = nodes; s = np.sin(phi) ** 2
    v = np.clip(b2 + c2 * s, 1e-12, 1 - 1e-12)
    g, dg = gdg(body, v, n)
    return area(n - 1) / (n - 1) * (g @ w), area(n - 1) / (n - 1) * 2 * np.sin(phi) * np.cos(phi) * ((c2 * dg) @ w), (g @ w), ((c2 * dg) @ w)


def A32(body, phi, p, q, N1=1500, N2=600):
    """(3.2): sections as graphs over R^{p-1}xR^q (p >= 2)"""
    P = body.V[0, 1]; tau = 1 / np.tan(phi) ** 2
    t = (np.arange(N1) + .5) * P / N1; r2 = body.r(t) ** 2
    if q == 1:
        G = 2 * (np.maximum(r2 - tau * t ** 2, 0) ** ((p - 1) / 2)).sum() * P / N1
    else:
        ga = (np.arange(N2) + .5) * pi / N2
        I = np.maximum(r2[:, None] - tau * (t[:, None] * np.cos(ga)) ** 2, 0) ** ((p - 1) / 2) * np.sin(ga) ** (q - 2) * t[:, None] ** (q - 1)
        G = I.sum() * P / N1 * pi / N2 * area(q - 1)
    return om(p - 1) * G / np.sin(phi)


if __name__ == "__main__":
    oct_ = Poly([(0.35, 1.1), (0.8, 0.7), (1.0, 0.3)]); cone = Poly([(0, 1.0), (1.3, 0)]); cyl = Poly([(1.0, 0.8), (1.0, 0.8 - 1e-9)]); poly = Poly([(0, 1.2), (0.5, 1.0), (0.9, 0.5), (1.0, 0)])
    print("(1) A by (1.4), by (3.2); A' by (3.1), by differences of (3.2)")
    for name, K in (("octagon with facet and edge", oct_), ("double cone", cone), ("polygon with vertices on the axes", poly)):
        for p, q in ((2, 1), (3, 1), (2, 2), (3, 2), (2, 3)):
            nd = sphere_nodes(p, q, 6000 if q == 1 else 900, 600); ph = 0.8
            a, da, _, _ = A_dA(K, ph, p, q, nd); e = 0.01
            print("  %-34s (p,q)=(%d,%d): %.5f %.5f ; %.4f %.4f" % (name, p, q, a, A32(K, ph, p, q), da, (A32(K, ph + e, p, q) - A32(K, ph - e, p, q)) / 2 / e))
    print("(2) mu~ of h~ = 1/A_K at angles approaching pi/2 (Step 2: bounded below)")
    for name, K in (("double cone", cone), ("polygon", poly), ("cylinder", cyl)):
        for p, q in ((2, 1), (2, 2), (3, 2)):
            nd = sphere_nodes(p, q, 20000 if q == 1 else 900, 600); out = []
            for ph in (1.2, 1.4, 1.5, 1.55):
                _, _, g0, I = A_dA(K, ph, p, q, nd)
                out.append((1 + 2 * np.sin(ph) ** 2 * I / g0))          # mu~/h~
            print("  %-12s (p,q)=(%d,%d): mu~/h~ = " % (name, p, q) + "  ".join("%.4f" % o for o in out))
    print("(3) one turn h~ = 1/A for p,q >= 2, random bodies (step curvature, corners allowed)")

    class Prof:
        def __init__(self, x, z):
            self.t2 = (z / np.hypot(x, z))[::-1] ** 2; self.rho = np.hypot(x, z)[::-1]; self.ph = L.ph[::-1]

        def rho_nu(self, v):
            return np.interp(v, self.t2, self.rho), np.interp(v, self.t2, self.ph)

    phs = np.concatenate([[0.004, 0.02], np.linspace(0.05, pi / 2 - 0.05, 25), [pi / 2 - 0.02, pi / 2 - 0.004]])
    for p, q in ((2, 2), (3, 2), (2, 3), (4, 2), (3, 3), (2, 6)):
        nd = sphere_nodes(p, q); ex = -9.; rat = 0.; c = 0
        while c < 40:
            r = L.body("step" if c % 2 else "smooth"); x, z = L.profile(r)
            kap = np.log(L.ghat(x, z)); Len = np.ptp(kap)
            if Len < .05: continue
            c += 1; K = Prof(x, z); kn = []
            for ph in phs:
                _, _, g0, I = A_dA(K, ph, p, q, nd)
                kn.append(np.log((1 - 2 * np.cos(ph) ** 2 * I / g0) / (1 + 2 * np.sin(ph) ** 2 * I / g0)))
            kn = np.array(kn); ex = max(ex, max(kn.max() - kap.max(), kap.min() - kn.min()) / Len); rat = max(rat, np.ptp(kn) / Len)
        print("  (p,q)=(%d,%d), %d bodies: largest excess/length %.4f (claim < 0), largest ratio of lengths %.3f" % (p, q, c, ex, rat), flush=True)
