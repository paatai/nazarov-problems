# Curated by Paata Ivanisvili
# Paper audit 3 (disc-capacity, version 2).  Independent numerical tests with potentials of several atoms (not only the Moebius family):
#   u = sum m_i log|phi_{a_i}| - M,  sum of the masses 1 after adding the harmless part on the circle: a measure sum m_i delta_{a_i} + (1 - sum m_i P_{a_i}) sigma >= 0.
# Logarithmic capacity by a boundary collocation method (tested on discs, two discs, a segment-like ellipse).
import numpy as np
from skimage import measure
rng = np.random.default_rng(147)


def cap(curves):
    """capacity of the set enclosed by closed curves (arrays of complex points)"""
    z, h = [], []
    for c in curves:
        c = c[:-1] if abs(c[0] - c[-1]) < 1e-14 else c
        s = np.abs(np.roll(c, -1) - c); L = s.sum(); n = max(24, min(160, int(L / Ltot(curves) * 420)))
        t = np.concatenate([[0], np.cumsum(s)]); q = np.arange(n) * L / n; cc = np.append(c, c[0])
        z.append(np.interp(q, t, cc.real) + 1j * np.interp(q, t, cc.imag)); h.append(np.full(n, L / n))
    z, h = np.concatenate(z), np.concatenate(h); n = len(z)
    d = np.abs(z[:, None] - z[None]); np.fill_diagonal(d, h / (2 * np.pi)); A = np.zeros((n + 1, n + 1))
    A[:n, :n] = -np.log(d); A[:n, n] = -1; A[n, :n] = 1; b = np.zeros(n + 1); b[n] = 1
    return np.exp(-np.linalg.solve(A, b)[n])


def Ltot(cs): return sum(np.abs(np.diff(np.append(c, c[0]))).sum() for c in cs)


th = np.linspace(0, 2 * np.pi, 400)
print('capacity code: disc r=0.3: %.5f; ellipse half-axes 1, 0.02: %.5f (exact 0.51); two discs r=0.1, distance 0.5: %.5f' % (
    cap([.3 * np.exp(1j * th)]), cap([np.cos(th) + .02j * np.sin(th)]), cap([.1 * np.exp(1j * th), .5 + .1 * np.exp(1j * th)])))


def level_curves(u, t, boxes):
    out = []
    for (x0, y0, w) in boxes:
        g = np.linspace(-w, w, 241); X, Y = np.meshgrid(x0 + g, y0 + g); Z = X + 1j * Y; V = np.where(np.abs(Z) < 1, u(Z), 1.0)
        for c in measure.find_contours(V, -t): out.append((x0 - w + c[:, 1] * w / 120) + 1j * (y0 - w + c[:, 0] * w / 120))
    return out


def rho(d, e): return d / np.log1p(d / e)


worst = {'main (1.2)': 9, 'order (1.4a)': 9, 'large delta (1.6)': 9, 'spreading (1.7): sup over the disc of radius r=B/8 of (u+c delta)/delta': -9}
bad = 0; cnt = 0
for it in range(400):
    k = rng.integers(1, 4); eta = 10 ** rng.uniform(-2.5, -.3); a = (1 - eta * rng.uniform(.5, 1.5, k)) * np.exp(1j * eta * rng.uniform(-4, 4, k)); a = a[np.abs(a) < .999]
    if not len(a): continue
    mm = (1 - np.abs(a)) / (1 + np.abs(a)); w = rng.dirichlet(np.ones(len(a))); m = mm * w                   # sum m_i P_{a_i} <= 1 on the circle
    M = 0 if rng.random() < .7 else rng.exponential(.5)
    u = lambda z: sum(mi * np.log(np.abs((z - ai) / (1 - np.conj(ai) * z)) + 1e-300) for mi, ai in zip(m, a)) - M
    # delta such that the sublevel set is resolved: use one or several boxes around the atoms
    s = 10 ** rng.uniform(-2.5, -.6); d = -float(np.max([u(ai + s * eta * np.exp(1j * th)).max() for ai in a[:1]])); c = rng.uniform(.1, .95)
    if d <= 0: continue
    W = lambda t: level_curves(u, t, [(1 - 8 * eta if False else np.mean(a).real, np.mean(a).imag, W0)])
    res = []
    for t in (d, c * d):
        W0 = 6 * eta; ok = False
        for _ in range(14):
            cs = level_curves(u, t, [(np.mean(a).real, np.mean(a).imag, W0)])
            if cs and all(abs(q[0] - q[-1]) < 1e-9 for q in cs) and max(np.abs(q - np.mean(a)).max() for q in cs) < .97 * W0:
                r = max(np.abs(q - np.mean(a)).max() for q in cs)
                if r > .25 * W0 or W0 < 1e-6: ok = True; break
                W0 = r * 1.5
            else: W0 *= 1.7
        if ok and min(np.abs(q - q.mean()).max() for q in cs) > 5 * W0 / 120: res.append((cap(cs), cs))
    if len(res) < 2: continue
    e, A = res[0][0], res[1][0]; L = np.log(1 / e); cnt += 1
    worst['main (1.2)'] = min(worst['main (1.2)'], A / (e**c * min(1, d / L) ** (1 - c)))
    if d <= L: worst['order (1.4a)'] = min(worst['order (1.4a)'], A / (e**c * rho(d, e) ** (1 - c)))
    worst['large delta (1.6)'] = min(worst['large delta (1.6)'], A / min(1, np.exp((1 - c) * d) * e))
    # spreading: E inside D(z0, r) with r = (cap E)^c min(1, d/L)^(1-c)/8, only if E fits
    pts = np.concatenate(res[0][1]); z0 = pts.mean(); R = np.abs(pts - z0).max(); B = e**c * min(1, d / L) ** (1 - c) / 8
    if R < B:
        zz = z0 + B * np.sqrt(rng.random(4000)) * np.exp(2j * np.pi * rng.random(4000)); zz = zz[np.abs(zz) < 1]; key = [q for q in worst if q.startswith('spreading')][0]
        worst[key] = max(worst[key], float((u(zz) + c * d).max() / d))
    # 6.3: v(a) <= m log(e/m) with v = u - m log|z-a|
    for i in range(len(a)):
        v = sum(mi * np.log(np.abs((a[i] - ai) / (1 - np.conj(ai) * a[i]))) for q, (mi, ai) in enumerate(zip(m, a)) if q != i) - m[i] * np.log(1 - abs(a[i]) ** 2) - M
        bad += v > m[i] * np.log(np.e / m[i]) + 1e-12
print('configurations:', cnt); [print('  %-75s %.4f' % (q, x)) for q, x in worst.items()]; print('  violations of v(a) <= m log(e/m):', bad)
print('proved constants: (1.2) and (1.4a) k_0 e^(-3/2) = %.5f and half of it; (1.6) k_0/2 = %.5f; spreading: must be <= 0 for r <= B/5 (k_1 = 1/40 is B/5 of the tested radius B/8*8/40)' % (2 / 175 * np.exp(-1.5), 1 / 175))
