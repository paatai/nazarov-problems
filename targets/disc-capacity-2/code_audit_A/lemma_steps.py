"""Step-by-step numerical check of the proof (Lemmas 1-4, Proposition 5) on random and structured data.

(a) Lemma 1 for random measures with atoms inside, on and outside the circle;
(b) (4.1) for the extremal functions u_K (worst case), K close to the circle;
(c) Lemma 3: cap S >= e^{-T} for S = K u {U^w >= T}, and S in B(0,1+R);
(d) Lemma 4 (ii), (iii) on random samples, with the worst observed constants;
(e) Proposition 5: the moved set F: cap F >= e^{-T-2 log 5} (cap F from below by the energy of the moved measure).
"""
import sys
import numpy as np
from potcap import Elements, arc_elements, circle_elements, equilibrium, cap_sublevel
from envelope_attack import Env, random_K

rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 5)
ntr = int(sys.argv[2]) if len(sys.argv) > 2 else 60

# ---------------------------------------------------------------- (a)
worst = -np.inf
for _ in range(400):
    n = rng.integers(1, 12)
    kind = rng.integers(0, 3, n)
    rad = np.where(kind == 0, 1 - 10 ** rng.uniform(-6, 0, n), np.where(kind == 1, 1.0, 1 + 10 ** rng.uniform(-6, 1, n)))
    z = rad * np.exp(1j * rng.uniform(-np.pi, np.pi, n) * 10 ** rng.uniform(-4, 0))
    w = rng.dirichlet(np.ones(n)) * (1.0 if rng.random() < .5 else rng.random())
    # M = sup over the circle: sample finely near the projections of the atoms
    th = np.concatenate([np.linspace(-np.pi, np.pi, 4001)] + [np.angle(q) + s * 10 ** np.linspace(-8, 0.3, 200) for q in z for s in (-1, 1)])
    with np.errstate(divide='ignore'):
        U = lambda x: (np.log(np.abs(x[:, None] - z[None, :])) * w).sum(1)
        M = U(np.exp(1j * th)).max()
        r = 1 + 10 ** rng.uniform(-8, 3, 4000)
        x = r * np.exp(1j * rng.choice(th, 4000))
        d = U(x) - M - np.log(r)
    worst = max(worst, d.max())
print("(a) Lemma 1: max of u - log|z| outside D over 400 random measures: %.3e (<= 0 up to the sampling of M)" % worst)

# ---------------------------------------------------------------- (d)
w2 = w3 = 0.0
for _ in range(300):
    N = 20000
    d = 10 ** rng.uniform(-8, np.log10(0.5))
    R = d if rng.random() < .3 else min(.5, d * 10 ** rng.uniform(0, 4))
    zr = 1 + R * rng.random(N) ** rng.choice([.2, 1, 5])
    h = zr - 1 + d
    b = 1 - h
    zp = b + h / 2 * np.exp(1j * np.pi * rng.random(N) * rng.choice([1e-3, 1.0]))
    y = (1 - d) * np.exp(1j * 10 ** rng.uniform(-9, .5, N)) * np.where(rng.random(N) < .5, 1.0, rng.random(N))
    w2 = max(w2, (np.abs(zp - y) / np.abs(zr - y)).max())
    yy = np.where(rng.random(N) < .5, b, zr) + h * (rng.normal(size=N) + 1j * rng.normal(size=N)) * 10 ** rng.uniform(-3, 1, N)
    w3 = max(w3, (np.abs(zr - yy) / np.maximum(h / 2, np.abs(yy - b))).max())
print("(d) Lemma 4: sup |z'-y|/|z-y| = %.4f (claimed <= 3.5);  sup |z-y|/max(h/2,|y-b|) = %.4f (claimed <= 5)" % (w2, w3))

# ---------------------------------------------------------------- (b), (c), (e)
viol = capS = capF = -np.inf
cnt = 0
fails = 0
while cnt < ntr:
    comps = random_K(rng)
    if len(comps) > 6:
        continue
    delta = 10 ** rng.uniform(-3, 1)
    c = rng.uniform(.05, .95)
    e = Env(comps, delta)
    if len(e.all) > 900:
        continue
    K = e.K
    qk, MK = equilibrium(e.CK)
    L = -MK
    R = min(.5, (1 - c) * delta) * 10 ** rng.uniform(-3, 0)
    l = -np.log(R)
    if L <= l + 1e-6:
        continue
    cnt += 1
    cp = c + R / delta
    Uw = lambda z: -K.potsum(z, qk)
    # (b): sample points of B \ K at all scales around K
    cen = np.array([x[0] for x in comps])
    rr = np.array([x[1] for x in comps])
    j = rng.integers(0, len(comps), 6000)
    z = cen[j] + rr[j] * 10 ** (rng.random(6000) * np.log10(4 / rr[j])) * np.exp(2j * np.pi * rng.random(6000))
    z = z[np.abs(z) < 1 + R]
    z = z[(np.abs(z[:, None] - cen[None, :]) > 1.02 * rr[None, :]).all(1)]
    v = e.u(z) - (R - delta + delta * (L - Uw(z)) / (L - l))
    viol = max(viol, v.max())
    # (c)
    T = cp * L + (1 - cp) * l + np.log(3.5)
    if T > L + 0.02:           # S = K
        continue
    S = cap_sublevel(lambda z: T - Uw(z), cen, rr, eps=.15, inside=lambda z: np.ones(np.shape(z), bool), box=(0.0, 1.6), info=True)
    cS, tr = S
    pts = np.concatenate([tr.bc, tr.ic])
    if (np.abs(pts) > 1 + R + 2 * np.concatenate([tr.bh, tr.ih])).any():
        fails += 1
    capS = max(capS, -np.log(cS) - T)
    # (e): move the equilibrium-type measure of S (boundary cells) into D and compute the energy of the result
    P = tr.refine_points() if False else tr.bc
    rad = 0.5 * tr.bh
    E1 = Elements(P, np.ones(len(P)), rad, np.ones(len(P), int))
    q, M = equilibrium(E1.pot(P))
    d0 = min(R, 1 - max(abs(x[0]) + x[1] for x in comps))
    out = np.abs(P) >= 1
    newp, neww, newr = [P[~out]], [q[~out]], [rad[~out]]
    if out.any():
        zz, qq = P[out], q[out]
        keep = qq > 1e-12
        zz, qq = zz[keep], qq[keep]
        h = np.abs(zz) - 1 + d0
        b = (1 - h) * zz / np.abs(zz)
        # ring C_z of radius h/2 as one ring element: its potential is log max(h/2,|.-b|), so mutual energies are bounded by collocation at b
        newp.append(b); neww.append(qq); newr.append(h / 2)
    p2, w2_, r2 = np.concatenate(newp), np.concatenate(neww), np.concatenate(newr)
    dist = np.abs(p2[:, None] - p2[None, :])
    G = -np.log(np.maximum(dist, np.maximum(r2[:, None], r2[None, :])))   # >= true mutual energy of two rings
    en = w2_ @ G @ w2_
    capF = max(capF, en - T - 2 * np.log(5))
# ---------------------------------------------------------------- (f) u <= u_K for admissible u with u <= -delta on K
wf = -np.inf
nf = 0
while nf < ntr:
    n = int(rng.integers(1, 6))
    eta = 10 ** rng.uniform(-4, -0.3, n)
    z = (1 - eta) * np.exp(1j * rng.normal(size=n) * 10 ** rng.uniform(-3, .3))
    nb = int(rng.integers(0, 30))
    zb = (1 + 10 ** rng.uniform(-5, 1, nb)) * np.exp(1j * rng.uniform(-np.pi, np.pi, nb))
    w = np.concatenate([rng.dirichlet(np.ones(n)) * 10 ** rng.uniform(-3, 0), 10 ** rng.uniform(-3, 0, nb)])
    w = w / max(1.0, w.sum()) if rng.random() < .5 else w / w.sum()
    zz = np.concatenate([z, zb])
    th = np.concatenate([np.linspace(-np.pi, np.pi, 4001)] + [np.angle(q) + s * 10 ** np.linspace(-8, 0.3, 200) for q in zz for s in (-1, 1)])
    U = lambda x: (np.log(np.abs(np.asarray(x)[:, None] - zz[None, :])) * w).sum(1)
    M = U(np.exp(1j * th)).max()
    j = int(rng.integers(n))
    delta = -(U(np.array([z[j] + eta[j] * .5]))[0] - M) * rng.uniform(1.2, 6)
    if not delta > 0:
        continue
    comps = []
    for a, e0 in zip(z, eta):
        r = e0 * .9
        cc = np.exp(2j * np.pi * np.arange(24) / 24)
        while r > 1e-12 and (U(a + r * cc) - M).max() > -delta:
            r *= .7
        if r > 1e-12 and all(abs(a - b) > 1.2 * (r + s) for b, s in comps):
            comps.append((a, r))
    if not comps:
        continue
    nf += 1
    e = Env(comps, delta)
    x = (1 - 10 ** rng.uniform(-5, 0, 3000)) * np.exp(1j * (rng.choice(np.angle(zz), 3000) + rng.normal(size=3000) * 10 ** rng.uniform(-4, .5, 3000)))
    wf = max(wf, (U(x) - M - e.u(x)).max())
# ---------------------------------------------------------------- (g) the disc form of the spreading lemma (auditor's addition)
wg = np.inf
ng = 0
while ng < ntr:
    comps = random_K(rng)
    if len(comps) > 6:
        continue
    cen = np.array([x[0] for x in comps]); rr = np.array([x[1] for x in comps])
    z0 = cen.mean()
    rK = (np.abs(cen - z0) + rr).max()
    delta = 10 ** rng.uniform(-3, 1)
    c = rng.uniform(.05, .95)
    e = Env(comps, delta)
    if len(e.all) > 900:
        continue
    Lam = -np.log(e.capK)
    # smallest r >= rK (on a grid) such that u_K <= -c delta fails on D n D(z0,r)
    rs = rK * 10 ** np.linspace(0, np.log10(2.5 / rK), 160)
    ph = np.exp(2j * np.pi * np.arange(180) / 180)
    rfail = None
    for r in rs:
        x = np.concatenate([z0 + r * ph, z0 + r * ph * .8, np.exp(1j * (np.angle(z0) + r * np.linspace(-1, 1, 61))) * (1 - 1e-9)])
        x = x[(np.abs(x) < 1) & (np.abs(x - z0) <= r * (1 + 1e-12))]
        x = x[(np.abs(x[:, None] - cen[None, :]) > rr[None, :]).all(1)]
        if len(x) and e.u(x).max() > -c * delta:
            rfail = r
            break
    if rfail is None:
        continue
    ng += 1
    wg = min(wg, rfail / (np.exp(-c * Lam) * min(1.0, delta / Lam) ** (1 - c)))
print("(g) spreading: min over %d random K of r_fail/((cap K)^c min(1,delta/Lam)^{1-c}) = %.4f (claimed >= 1/(2e^2) = %.4f); r_fail = smallest r >= size of K with u_K > -c delta somewhere on D n D(z0,r)" % (ng, wg, 1 / (2 * np.e ** 2)))
print("(f) max of u - u_K for %d random admissible u (<= 0 up to the mesh error of u_K): %.3e" % (nf, wf))
print("(b) (4.1): max of u_K - [R - delta + delta (L-U)/(L-l)] over %d random K: %.3e (must be <= 0)" % (cnt, viol))
print("(c) Lemma 3: max of log 1/cap S - T: %.4f (must be <= 0 up to 2%%); S outside B(0,1+R): %d times" % (capS, fails))
print("(e) Prop. 5: max of I(nu') - T - 2 log 5: %.4f (must be <= 0)" % capF)
