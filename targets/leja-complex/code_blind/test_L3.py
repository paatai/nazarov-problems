"""Checks for L3(a) on the unit circle (r=1).

For y_0..y_{q-1} mutually Delta-separated and y_q arbitrary on the circle:
 (a) choose the pole p by the Voronoi rule of the reconstruction (antipode of p in the Voronoi cell of y_0, on the side
     of a separated neighbour, at angular distance >= theta_Delta/8 from all y_i) and check s=min|y_i-p| >= Delta/8 and
     I_tau(y) <= I_tau(phi(y)) (phi real-valued on the circle, pole at p);
 (b) compare I_tau(y) with the bound (2/tau^2)(16 r D/Delta^2)^kappa and with the claimed (2.6/tau^2)(50 pi r^2/Delta^2)^kappa,
     (2.6/tau^2)(17 pi D^2/Delta^2)^kappa.
"""
import numpy as np
from itau import log_I_tau, kappa

rng = np.random.default_rng(7)


def sep_angles(q, theta_min, rng):
    """q angles on the circle with pairwise angular distance >= theta_min (rejection sampling with random gaps)."""
    total = 2 * np.pi
    slack = total - q * theta_min
    assert slack > 0
    gaps = rng.dirichlet(np.ones(q) * rng.uniform(0.2, 3)) * slack + theta_min
    ang = np.cumsum(gaps)
    ang = (ang + rng.uniform(0, 2 * np.pi)) % (2 * np.pi)
    rng.shuffle(ang)
    return ang


def angdist(a, b):
    d = np.abs((a - b) % (2 * np.pi))
    return np.minimum(d, 2 * np.pi - d)


def choose_pole(th, theta_D):
    """Voronoi rule. th[0] = angle of y_0. Returns angle of p, or None."""
    t0 = th[0]
    rel = (th[1:] - t0) % (2 * np.pi)
    sep_rel = rel[:-1]  # y_1..y_{q-1}
    # ccw neighbour and cw neighbour among y_1..y_q
    ccw = np.min(rel)
    cw = np.min(2 * np.pi - rel)
    ccw_is_sep = np.isclose(ccw, np.min(sep_rel)) if len(sep_rel) else False
    # pick a side whose neighbour is separated
    side = 1 if (len(sep_rel) and np.min(sep_rel) == ccw) else -1
    if side == -1:
        assert len(sep_rel) and np.isclose(np.min(2 * np.pi - sep_rel), cw)
    # candidate antipode-of-p angles: t0 + side*t, t in [0, theta_D/2]; p = that + pi
    ts = np.linspace(0, theta_D / 2, 4001)
    pang = (t0 + side * ts + np.pi) % (2 * np.pi)
    dmin = np.min(angdist(pang[:, None], th[None, 1:]), axis=1)
    k = int(np.argmax(dmin))
    return pang[k], dmin[k]


rows = []
worst_ratio_mine = -np.inf
worst_ratio_c1 = -np.inf
worst_ratio_c2 = -np.inf
worst_transfer = -np.inf
min_s_over_D = np.inf
for trial in range(4000):
    q = int(rng.integers(2, 40))
    Delta = rng.uniform(0.01, 2 * np.sin(np.pi / q) * 0.999)
    theta_D = 2 * np.arcsin(Delta / 2)
    th = np.empty(q + 1)
    th[:q] = sep_angles(q, theta_D, rng)
    # y_q: arbitrary, often adversarially close to y_0 or to the antipode
    mode = rng.integers(0, 3)
    if mode == 0:
        th[q] = rng.uniform(0, 2 * np.pi)
    elif mode == 1:
        th[q] = th[0] + rng.normal() * 1e-3
    else:
        th[q] = th[0] + np.pi + rng.normal() * 1e-2
    y = np.exp(1j * th)
    if np.min(np.abs(y[q] - y[:q])) < 1e-12:
        continue
    tau = rng.choice([1.0, rng.uniform(0.3, 1.0)])
    D = np.max(np.abs(y[1:] - y[0]))
    Dsep = np.min(np.abs(y[:q, None] - y[None, :q])[~np.eye(q, dtype=bool)])
    assert Dsep >= Delta * (1 - 1e-9)
    lI = log_I_tau(y, tau)
    k = kappa(tau)
    mine = np.log(2 / tau**2) + k * np.log(16 * D / Delta**2)
    c1 = np.log(2.6 / tau**2) + k * np.log(50 * np.pi / Delta**2)
    c2 = np.log(2.6 / tau**2) + k * np.log(17 * np.pi * D**2 / Delta**2)
    worst_ratio_mine = max(worst_ratio_mine, lI - mine)
    worst_ratio_c1 = max(worst_ratio_c1, lI - c1)
    worst_ratio_c2 = max(worst_ratio_c2, lI - c2)
    pa, dm = choose_pole(th, theta_D)
    p = np.exp(1j * pa)
    s = np.min(np.abs(y[1:] - p))
    min_s_over_D = min(min_s_over_D, s / Delta)
    # Voronoi condition |y_i - p| <= |y_0 - p|
    assert np.max(np.abs(y[1:] - p)) <= abs(y[0] - p) * (1 + 1e-12), "Voronoi condition violated"
    t = (1j * (p + y) / (p - y))
    assert np.max(np.abs(t.imag)) < 1e-6 * (1 + np.max(np.abs(t)))
    lIt = log_I_tau(t.real.astype(complex), tau)
    worst_transfer = max(worst_transfer, lI - lIt)
    # real-line ratio D'/Delta' vs 2 r D/(s Delta)
    tt = t.real
    Dp = np.max(np.abs(tt[1:] - tt[0]))
    Delp = np.min(np.abs(tt[1:q] - tt[0]))
    assert Dp / Delp <= 2 * D / (s * Delta) * (1 + 1e-9)

print("min over trials of s/Delta (proof claims >= 1/8 = 0.125):", min_s_over_D)
print("max of log I(y) - log I(phi(y)) (proof claims <= 0):", worst_transfer)
print("max log(I / (2/tau^2)(16 D/Delta^2)^kappa)            :", worst_ratio_mine)
print("max log(I / claimed (2.6/tau^2)(50 pi/Delta^2)^kappa)  :", worst_ratio_c1)
print("max log(I / claimed (2.6/tau^2)(17 pi D^2/Delta^2)^kappa):", worst_ratio_c2)
