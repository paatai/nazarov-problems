"""Quadrature tests on the unit sphere S^2 in R^3 (m=2, d=3), evidence only.

mu = f sigma, f = sum_j w_j (1 - (theta_j/a_j)^2)_+^4 (caps), or ring/hemisphere variants.
For each test density and s in (1,2) we report
  Lam        = max over sample points of supp mu of |R^s mu|
  maxS_R     = max over sample points of S of |R^s mu| / Lam    (claim B3: <= sqrt3; reconstruction: <= sqrt2)
  maxS_T     = max over S of |tangential part| / Lam              (reconstruction: <= 1)
  U_ratio    = max_S U / max_supp U                               (claim B3: = 1)
  off_ratio  = max over sample points off S of |R^s mu| / Lam      (reconstruction bound: 2^{s+1} rho_2(s) + 2^s)
Quadrature: geodesic polar coordinates (psi, phi) about the point of S nearest to x; graded Gauss-Legendre panels
in psi (singular first panel handled by psi = h v^k), trapezoid rule in phi.
"""
import sys
import numpy as np
from scipy.special import gamma

np.seterr(all="ignore")


def rho(m, s):
    return gamma((m - s) / 2) * gamma((m + 1) / 2) / (gamma(m / 2) * gamma((m + 1 - s) / 2))


def make_psi_nodes(s, ng=16, nlev=12):
    xg, wg = np.polynomial.legendre.leggauss(ng)
    xg = 0.5 * (xg + 1)
    wg = 0.5 * wg
    edges = np.pi * 0.5 ** np.arange(nlev + 1)  # pi, pi/2, ..., pi/2^nlev
    nodes, weights = [], []
    for j in range(nlev):
        b, a = edges[j], edges[j + 1]
        nodes.append(a + (b - a) * xg)
        weights.append((b - a) * wg)
    h = edges[-1]
    k = 2.0 / (2.0 - s)
    nodes.append(h * xg ** k)
    weights.append(h * k * xg ** (k - 1) * wg)
    return np.concatenate(nodes), np.concatenate(weights)


class Density:
    def __init__(self, centers, radii, weights):
        c = np.asarray(centers, float)
        self.c = c / np.linalg.norm(c, axis=1)[:, None]
        self.a = np.asarray(radii, float)
        self.w = np.asarray(weights, float)

    def __call__(self, Y):  # Y (..., 3) unit vectors
        out = np.zeros(Y.shape[:-1])
        for c, a, w in zip(self.c, self.a, self.w):
            th = np.arccos(np.clip(Y @ c, -1, 1))
            out += w * np.clip(1 - (th / a) ** 2, 0, None) ** 4
        return out


class RingDensity:
    def __init__(self, axis, t1, t2):
        self.ax = np.asarray(axis, float) / np.linalg.norm(axis)
        self.t1, self.t2 = t1, t2

    def __call__(self, Y):
        th = np.arccos(np.clip(Y @ self.ax, -1, 1))
        mid, hw = (self.t1 + self.t2) / 2, (self.t2 - self.t1) / 2
        return np.clip(1 - ((th - mid) / hw) ** 2, 0, None) ** 4


def frame(c):
    a = np.array([1.0, 0, 0]) if abs(c[0]) < 0.9 else np.array([0, 1.0, 0])
    e1 = a - (a @ c) * c
    e1 /= np.linalg.norm(e1)
    e2 = np.cross(c, e1)
    return e1, e2


def field_and_pot(f, X, s, psi, wpsi, nphi=256):
    phi = 2 * np.pi * np.arange(nphi) / nphi
    wphi = 2 * np.pi / nphi
    cp, sp = np.cos(phi), np.sin(phi)
    R = np.zeros((len(X), 3))
    U = np.zeros(len(X))
    for i, x in enumerate(X):
        r = np.linalg.norm(x)
        c = x / r if r > 0 else np.array([0, 0, 1.0])
        if abs(r - 1) < 1e-12:
            r = 1.0
        e1, e2 = frame(c)
        cs, sn = np.cos(psi)[:, None], np.sin(psi)[:, None]
        tang = sn[..., None] * (cp[None, :, None] * e1 + sp[None, :, None] * e2)
        Y = cs[..., None] * c + tang
        fv = f(Y)
        # y - x = (cos psi - r) c + sin psi (cos phi e1 + sin phi e2), computed without cancellation
        D = (cs[..., None] - r) * c + tang
        dist = np.sqrt((1 - r) ** 2 + 4 * r * np.sin(psi / 2)[:, None] ** 2)
        wt = fv * (np.sin(psi) * wpsi)[:, None] * wphi
        R[i] = np.einsum("ij,ijk->k", wt * dist ** (-s - 1), D)
        U[i] = np.sum(wt * dist ** (1 - s))
    return R, U


def fib_sphere(n):
    i = np.arange(n) + 0.5
    phi = np.arccos(1 - 2 * i / n)
    th = np.pi * (1 + 5 ** 0.5) * i
    return np.stack([np.cos(th) * np.sin(phi), np.sin(th) * np.sin(phi), np.cos(phi)], 1)


def test(name, f, s, nS=1500, deltas=(0.02, 0.05, 0.1, 0.2, 0.35, 0.6, 1.0, 2.0), noff=300):
    psi, wpsi = make_psi_nodes(s)
    P = fib_sphere(nS)
    R, U = field_and_pot(f, P, s, psi, wpsi)
    fv = f(P)
    insupp = fv > 1e-12
    nrm = np.linalg.norm(R, axis=1)
    T = R - P * np.sum(R * P, 1)[:, None]
    Lam = nrm[insupp].max()
    normal_err = np.abs(np.sum(R * P, 1) + U / 2).max() / U.max()
    out = dict(Lam=Lam, maxS_R=nrm.max() / Lam, maxS_T=np.linalg.norm(T, axis=1).max() / Lam,
               U_ratio=U.max() / U[insupp].max(), normal_err=normal_err)
    Q = fib_sphere(noff)
    best = 0.0
    for dl in deltas:
        for sgn in (+1, -1):
            if sgn < 0 and dl >= 1:
                continue
            Xo = Q * (1 + sgn * dl)
            Ro, _ = field_and_pot(f, Xo, s, psi, wpsi)
            best = max(best, np.linalg.norm(Ro, axis=1).max())
    out["off_ratio"] = best / Lam
    out["bound"] = 2 ** (s + 1) * rho(2, s) + 2 ** s
    print(f"{name:12s} s={s:.2f}  Lam={Lam:.4e}  maxS|R|/Lam={out['maxS_R']:.4f}  maxS|T|/Lam={out['maxS_T']:.4f}  "
          f"maxS U/maxsupp U={out['U_ratio']:.5f}  off-S ratio={out['off_ratio']:.4f}  (bound {out['bound']:.2f})  "
          f"normal-comp err={normal_err:.1e}", flush=True)
    return out


if __name__ == "__main__":
    rng = np.random.default_rng(7)
    dens = {
        "cap0.5": Density([[0, 0, 1]], [0.5], [1.0]),
        "two-caps": Density([[0, 0, 1], [1, 0, 0.3]], [0.4, 0.15], [1.0, 6.0]),
        "ring": RingDensity([0, 0, 1], 0.6, 0.9),
        "hemisph": Density([[0, 0, 1]], [1.6], [1.0]),
        "6-caps": Density(rng.normal(size=(6, 3)), rng.uniform(0.08, 0.4, 6), rng.uniform(0.5, 5, 6)),
    }
    svals = [float(a) for a in sys.argv[1:]] or [1.2, 1.5, 1.8]
    for s in svals:
        for name, f in dens.items():
            test(name, f, s)
