# Curated by Paata Ivanisvili
# Audit 1: direct numerical test of Lemmas 3.1-3.4 of main.tex on random polynomials (G(0)=0), and of
# Lemma 2.1/2.2 (equation for w and |s| <= sup|grad log phi|) for an explicit pair (phi,u).
# Evidence only, never part of a proof.
import numpy as np

rng = np.random.default_rng(5)
NT = 4096
th = 2 * np.pi * np.arange(NT + 1) / NT
bad = 0


def data(zer, r):
    """n(r), osc Im h_r, omega(r) for G = prod (z-zeta)"""
    z = r * np.exp(1j * th)
    ins = zer[np.abs(zer) < r]
    out = zer[np.abs(zer) > r]
    h = np.zeros(NT + 1)
    for a in out:
        h += np.unwrap(np.angle(z - a))
    osc = h.max() - h.min()
    a = h.copy()
    for b in ins:
        a += np.unwrap(np.angle(z - b))
    # largest increment over arcs of length <= full circle, traversed counterclockwise
    tot = a[-1] - a[0]
    ext = np.concatenate([a, a[1:] + tot])
    step = 8
    e = ext[::step]
    m = NT // step
    om = max((e[i:i + m + 1] - e[i]).max() for i in range(m))
    return len(ins), osc, om


def maxmod(zer, r):
    z = r * np.exp(1j * th)
    return np.sum([np.log(np.abs(z - a)) for a in zer], axis=0).max()


for trial in range(40):
    N = int(rng.integers(1, 60))
    mode = trial % 4
    if mode == 0:
        zer = 0.6 * np.sqrt(rng.random(N)) * np.exp(2j * np.pi * rng.random(N))
    elif mode == 1:
        zer = (0.24 + 0.02 * rng.random(N)) * np.exp(0.3j * rng.random(N))
    elif mode == 2:
        zer = (0.3 + 0.9 * rng.random(N)) * np.exp(2j * np.pi * rng.random(N))
    else:
        zer = 0.02 * rng.random(N) + 0j
    zer = np.concatenate([[0j], zer])
    rs = np.linspace(0.03, 0.25, 12) + 1e-4 * rng.random(12)
    Om, om = [], []
    for r in rs:
        n, osc, w = data(zer, r)
        Om.append(2 * np.pi * n + osc)
        om.append(w)
    Om, om = np.array(Om), np.array(om)
    tol = 0.02
    c1 = np.all(np.diff(Om) >= -tol)
    c2 = np.all(om <= Om + tol) and np.all(om >= Om / 2 - tol) and np.all(om >= 2 * np.pi - tol)
    beta = maxmod(zer, 0.5) - maxmod(zer, 0.125)
    c3 = np.all(Om <= 160 * beta + tol)
    # Lemma 3.4 with r_0 = rs[-1]
    r0 = rs[-1]
    c4 = all(maxmod(zer, ra) - maxmod(zer, rb) <= (2 + np.log(ra / rb)) * Om[-1] + tol
             for ra in (r0 / 2, r0 / 3) for rb in (ra / 2, ra / 20))
    # Lemma 3.2, gamma = pi/3, annulus rs[4] < |z| < rs[-1]
    M = 400000
    rad = np.sqrt(rng.uniform(rs[4] ** 2, r0 ** 2, M))
    z = rad * np.exp(2j * np.pi * rng.random(M))
    ph = np.zeros(M)
    for a in zer:
        ph += np.angle(z - a)
    frac = np.mean(np.cos(ph) > 0.5)
    area = frac * np.pi * (r0 ** 2 - rs[4] ** 2)
    low = (np.pi / 3) ** 2 / 6400 * (r0 - rs[4]) ** 2 / (2 + np.log2(Om[-1] / Om[4]))
    c5 = area >= low
    ok = c1 and c2 and c3 and c4 and c5
    bad += not ok
    print('%2d mode %d N=%2d  Omega %.1f..%.1f  max Omega/beta=%.1f  area/lower bound=%.0f  %s'
          % (trial, mode, len(zer), Om[0], Om[-1], (Om / beta).max(), area / low, 'ok' if ok else 'FAIL'))

# equation for w: phi = exp(k x) up to normalisation solves Delta phi = k^2 phi; u = F/phi with F = sinh-type solution
k = 0.5
F = lambda x, y: np.sin(np.sqrt(1.0) * y) * np.exp(np.sqrt(k * k + 1.0) * x)      # Delta F = k^2 F
phi = lambda x, y: np.exp(k * x)                                                    # |grad log phi| = 1/2
# conjugate function by quadrature of v_x = -phi^2 u_y along y = const from a base line
hh = 1e-4
u = lambda x, y: F(x, y) / phi(x, y)
a = np.sqrt(k * k + 1.0) - k
# u = sin(y) e^{a x}; phi^2 u_y = cos(y) e^{(a+2k)x}; v = -cos(y) e^{(a+2k)x}/(a+2k) + const, v_y = sin(y) e^{..}/(a+2k)
v = lambda x, y: -np.cos(y) * np.exp((a + 2 * k) * x) / (a + 2 * k) + 1 / (a + 2 * k)
P = rng.uniform(-0.6, 0.6, (200, 2))
err = 0
for x, y in P:
    vy = (v(x, y + hh) - v(x, y - hh)) / (2 * hh)
    ux = (u(x + hh, y) - u(x - hh, y)) / (2 * hh)
    err = max(err, abs(vy - phi(x, y) ** 2 * ux))
    w = lambda s, t: F(s, t) + 1j * v(s, t) / phi(s, t)
    db = 0.5 * ((w(x + hh, y) - w(x - hh, y)) / (2 * hh) + 1j * (w(x, y + hh) - w(x, y - hh)) / (2 * hh))
    err = max(err, abs(db - 0.5 * k * np.conj(w(x, y))))
print('Lemma 2.1, |grad log phi| = 1/2: largest residual %.1e' % err)
bad += err > 1e-5
print('FAILURES:', bad)
