# Curated by Paata Ivanisvili
# Checks, for random symmetric ring measures F with int xi F = int xi^2 F = 1:
#  (a) identity  iint g^2 F F_* = 2 rho m2 - 2
#  (b) exact Y' >= 1/2 m2 - 1/2 - sqrt(2 m2) >= 1/4 m2 - 3      (item (vi))
#  (c) exact W' <= -1/3 int |v|^4 alpha F + 4/(3 rho) m2 m3     (A.5, dense regions)
#  (d) W' = 0 for a Maxwellian (by quadrature)
import numpy as np

rng = np.random.default_rng(12345)
NPHI = 128
phi = (np.arange(NPHI) + 0.5) * 2 * np.pi / NPHI
cphi = np.cos(phi)


def pair_quantities(xi, p):
    X1, X2 = xi[:, None, None], xi[None, :, None]
    P1, P2 = p[:, None, None], p[None, :, None]
    dot = X1 * X2 + P1 * P2 * cphi[None, None, :]
    z1, z2 = X1**2 + P1**2, X2**2 + P2**2
    S = z1 + z2
    g = np.sqrt(np.maximum(S - 2 * dot, 0.0))
    r = g / 2
    m = (X1 + X2) / 2
    am = np.abs(m)
    with np.errstate(divide="ignore", invalid="ignore"):
        E1 = np.where(am >= r, am, (m**2 + r**2) / np.where(r > 0, 2 * r, 1.0))
    Exi = 2 * E1
    E4 = 2 * (S**2 / 4 + (S**2 - 4 * dot**2) / 12)
    return g, r, Exi, E4, z1, z2, np.abs(X1), np.abs(X2)


def evaluate(xi, p, w):
    g, r, Exi, E4, z1, z2, a1, a2 = pair_quantities(xi, p)
    W2 = w[:, None] * w[None, :]
    av = lambda q: (W2 * q.mean(axis=2)).sum()
    rho = w.sum()
    z = xi**2 + p**2
    mom = lambda s: (w * z ** (s / 2)).sum()
    m2, m3 = mom(2), mom(3)
    out = {}
    out["rho"], out["m2"], out["m3"] = rho, m2, m3
    out["g2err"] = av(g**2) - (2 * rho * m2 - 2)
    out["Yp"] = av(g * (Exi - a1 - a2)) / (2 * rho)
    out["Ybound1"] = 0.5 * m2 - 0.5 - np.sqrt(2 * m2)
    out["Ybound2"] = 0.25 * m2 - 3
    out["minErat"] = (Exi - r).min()
    out["Wp"] = av(g * (E4 - (z1**2 + z2**2))) / (2 * rho)
    loss = av(g * z1**2 * np.ones_like(g)) / rho
    out["Wbound"] = -loss / 3 + 4 * m2 * m3 / (3 * rho)
    return out


worst = dict(Y1=np.inf, Y2=np.inf, W=np.inf, E=np.inf, g2=0.0)
rhos = []
for trial in range(1500):
    n = rng.integers(2, 14)
    kind = rng.integers(0, 4)
    xi = rng.normal(size=n) * np.exp(rng.normal(size=n) * rng.uniform(0, 2))
    p = np.abs(rng.normal(size=n)) * np.exp(rng.normal(size=n) * rng.uniform(0, 2))
    w = np.exp(rng.normal(size=n) * rng.uniform(0, 3))
    if kind == 1:  # dense cold part
        xi[0], p[0], w[0] = rng.normal() * 1e-2, abs(rng.normal()) * 1e-2, 10 ** rng.uniform(1, 5)
    if kind == 2:  # hot, small xi
        xi *= 10 ** rng.uniform(-3, 0)
    if kind == 3:  # beam
        xi = 1 + 0.01 * xi
    j0, P0 = (w * xi).sum(), (w * xi**2).sum()
    if j0 < 0:
        xi, j0 = -xi, -j0
    if j0 < 1e-9:
        continue
    a, b = j0 / P0, P0 / j0**2
    xi, p, w = a * xi, a * p, b * w
    o = evaluate(xi, p, w)
    rhos.append(o["rho"])
    scale = 1 + abs(o["m2"]) * o["rho"]
    worst["g2"] = max(worst["g2"], abs(o["g2err"]) / scale)
    worst["Y1"] = min(worst["Y1"], (o["Yp"] - o["Ybound1"]) / (1 + o["m2"]))
    worst["Y2"] = min(worst["Y2"], (o["Yp"] - o["Ybound2"]) / (1 + o["m2"]))
    worst["W"] = min(worst["W"], (o["Wbound"] - o["Wp"]) / (1 + abs(o["Wp"]) + abs(o["Wbound"])))
    worst["E"] = min(worst["E"], o["minErat"])
print("trials", len(rhos), " rho range", min(rhos), max(rhos))
print("max rel error of iint g^2 F F_* = 2 rho m2 - 2 :", worst["g2"])
print("min (E|xi'|+E|xi_*'| - r)                      :", worst["E"])
print("min (Y' - [m2/2-1/2-sqrt(2 m2)])/(1+m2)        :", worst["Y1"])
print("min (Y' - [m2/4-3])/(1+m2)                     :", worst["Y2"])
print("min (bound(W') - W')/(1+|.|)                   :", worst["W"])

t = np.linspace(0, 200, 400001)
print("min over m2 of m2/2-1/2-sqrt(2m2) - (m2/4-3)   :", (t / 2 - 0.5 - np.sqrt(2 * t) - (t / 4 - 3)).min())

for um in (0.65, 0.8, 0.95):
    for u in (um, 1.25 - um):
        T, rho = u * (1 - u), 1 / u
        nx, npp = 41, 24
        gx, wx = np.polynomial.hermite_e.hermegauss(nx)
        xi = u + np.sqrt(T) * gx
        wx = wx / wx.sum()
        gl, wl = np.polynomial.laguerre.laggauss(npp)
        p = np.sqrt(2 * T * gl)
        XI, PP = np.meshgrid(xi, p, indexing="ij")
        WW = rho * wx[:, None] * wl[None, :]
        o = evaluate(XI.ravel(), PP.ravel(), WW.ravel())
        print(f"Maxwellian u={u:.3f} rho={rho:.3f} T={T:.3f}: m2={o['m2']:.4f}  W'={o['Wp']:.2e}  (scale {o['Wbound']:.2e})")
