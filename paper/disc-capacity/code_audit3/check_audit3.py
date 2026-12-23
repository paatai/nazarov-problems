# Curated by Paata Ivanisvili
"""Paper audit 3 (disc-capacity, version 2): numerical tests, evidence only.

Test potentials with several atoms (the script in ../code uses one atom):
    u = sum_i m_i log|phi_{a_i}| - M   with   sum_i m_i P_{a_i} <= 1 on the circle,
which is U_mu - M for the probability measure sum m_i delta_{a_i} + (1 - sum m_i P_{a_i}) sigma.

A  small sublevel sets: {u <= -t} is a union of nearly round discs about the atoms; capacity from the energy matrix.
B  sublevel sets of the size of the distance to the circle: level curves on a grid; capacity by collocation.
C  Proposition 3.3 for compact sets K near the circle (K a union of small discs).
D  Proposition 1.7: clusters of 1 to 5 atoms near the circle, E a part of a sublevel set inside a small disc.
E  Section 6.3, v(a) <= m log(e/m).
"""
import numpy as np
from contourpy import contour_generator

rng = np.random.default_rng(147)
th = np.linspace(0, 2 * np.pi, 721)[:-1]
bad_atom = 0


def rho(d, e):
    return d / np.log1p(d / e)


def phi(z, a):
    return np.log(np.abs((z - a) / (1 - np.conj(a) * z)) + 1e-300)


def energy_cap(K):
    """exp(-min w^T K w) over probability vectors, by multiplicative updates (K >= 0 after a shift)"""
    n = len(K)
    if n == 1:
        return np.exp(-K[0, 0])
    s = min(0, K.min()); A = K - s; w = np.linalg.solve(A + 1e-12 * np.eye(n), np.ones(n))
    if w.min() <= 0:
        w = np.ones(n) / n
        for _ in range(4000):
            g = A @ w; w = w * (w @ g) / g; w /= w.sum()
    w /= w.sum()
    return np.exp(-(w @ K @ w))


def random_config(nmax, spread):
    global bad_atom
    n = rng.integers(1, nmax + 1); eta = 10 ** rng.uniform(-3, -.3)
    a = (1 - eta * rng.uniform(.4, 1.6, n)) * np.exp(1j * eta * rng.uniform(-spread, spread, n)); a = a[np.abs(a) < .995 + .0049]
    n = len(a)
    if n == 0:
        return None
    w = rng.dirichlet(np.ones(n) * rng.choice([.5, 1, 5])); z = np.exp(1j * np.concatenate([np.angle(a) + s * eta for s in np.linspace(-6, 6, 241)]))
    P = sum(wi * (1 - abs(ai) ** 2) / np.abs(z - ai) ** 2 for wi, ai in zip(w, a)); m = w / (1.02 * P.max())
    M = 0. if rng.random() < .7 else rng.exponential(.5) * m.sum()
    v = np.array([sum(m[j] * phi(a[i], a[j]) for j in range(n) if j != i) - m[i] * np.log(1 - abs(a[i]) ** 2) - M for i in range(n)])
    bad_atom += int(np.any(v > m * np.log(np.e / m) + 1e-12))
    return a, m, M, v, eta


# ---------------------------------------------------------------- A
best = {}; count = 0
for _ in range(20000):
    q = random_config(12, 8)
    if q is None:
        continue
    a, m, M, v, eta = q; n = len(a); c = rng.uniform(.03, .97)
    D = np.abs(a[:, None] - a[None]) + 9 * np.eye(n); room = .15 * np.minimum(1 - np.abs(a), D.min(1))
    # smallest t for which every disc {v_i + m_i log s <= -t} fits; t = c delta is taken at or above it
    t0 = np.max(-v - m * np.log(room)); t = max(t0, 0) * rng.uniform(1, 1.5) + 1e-9; d = t / c
    caps = []
    for s in (d, t):
        K = -np.log(D); K[np.diag_indices(n)] = (s + v) / m; caps.append(energy_cap(K))
    e, A = caps
    if not (1e-250 < e < 1) or d > np.log(1 / e):
        continue
    count += 1; Q = A / (e ** c * rho(d, e) ** (1 - c)); Q2 = A / (e ** c * (d / np.log(1 / e)) ** (1 - c)); b = int(c * 5)
    r = best.setdefault(b, [9, 9, 0]); r[0] = min(r[0], Q); r[1] = min(r[1], Q2); r[2] += 1
print('A: %d configurations with 1 to 12 atoms, small sublevel sets' % count)
for b in sorted(best):
    print('   c in [%.1f,%.1f): %6d cases, min cap A/(eps^c rho^(1-c)) = %.3f, min cap A/(eps^c (delta/log)^(1-c)) = %.3f' % (b / 5, b / 5 + .2, best[b][2], best[b][0], best[b][1]))


# ---------------------------------------------------------------- B
def colloc_cap(curves):
    z, h = [], []; tot = sum(np.abs(np.diff(c)).sum() for c in curves)
    for c in curves:
        s = np.abs(np.diff(c)); L = s.sum(); n = int(np.clip(500 * L / tot, 40, 400)); t = np.r_[0, np.cumsum(s)]; q = np.arange(n) * L / n
        z.append(np.interp(q, t, c.real) + 1j * np.interp(q, t, c.imag)); h.append(np.full(n, L / n))
    z, h = np.concatenate(z), np.concatenate(h); n = len(z); d = np.abs(z[:, None] - z[None]); np.fill_diagonal(d, h / (2 * np.pi))
    S = np.zeros((n + 1, n + 1)); S[:n, :n] = -np.log(d); S[:n, n] = -1; S[n, :n] = 1; b = np.zeros(n + 1); b[n] = 1
    return np.exp(-np.linalg.solve(S, b)[n])


c1 = np.exp(1j * np.r_[th, 2 * np.pi])
print('B: collocation test: disc of radius .3: %.4f; ellipse with half-axes 1 and .1: %.4f (exact .55)' % (colloc_cap([.3 * c1]), colloc_cap([c1.real + .1j * c1.imag])))
res = []
for _ in range(250):
    q = random_config(5, 3)
    if q is None:
        continue
    a, m, M, v, eta = q; c = rng.uniform(.05, .95); W = rng.uniform(4, 8) * eta; x0 = a.mean()
    g = np.linspace(-W, W, 361); X, Y = np.meshgrid(x0.real + g, x0.imag + g); Z = X + 1j * Y; ins = np.abs(Z) < 1
    u = np.where(ins, sum(mi * phi(Z, ai) for mi, ai in zip(m, a)) - M, 0.); vals = np.sort(-u[ins]); d = vals[-rng.integers(60, 3000)]
    if d <= 0:
        continue
    cg = contour_generator(X[0], Y[:, 0], u); caps = []
    for t in (d, c * d):
        cs = [l[:, 0] + 1j * l[:, 1] for l in cg.lines(-t)]
        if not cs or any(abs(k[0] - k[-1]) > 1e-12 for k in cs) or min(np.ptp(k.real) for k in cs) < 6 * (g[1] - g[0]):
            break
        caps.append(colloc_cap(cs))
    if len(caps) < 2:
        continue
    e, A = caps; L = np.log(1 / e); res.append((A / (e ** c * min(1, d / L) ** (1 - c)), A / (e ** c * rho(d, e) ** (1 - c)) if d <= L else 9, A / min(1, np.exp((1 - c) * d) * e)))
R = np.array(res).min(0)
print('   %d configurations: min of cap A over (1.2): %.3f, over Theorem 1.4(a): %.3f, over Proposition 1.6: %.3f' % (len(res), *R))

# ---------------------------------------------------------------- C
worst = 9
for _ in range(200):
    n = rng.integers(1, 7); eta = 10 ** rng.uniform(-4, -.5); k = (1 - eta * rng.uniform(.001, 1, n)) * np.exp(1j * eta * rng.uniform(-3, 3, n)); s = .4 * (1 - np.abs(k)) * 10 ** rng.uniform(-3, 0)
    D = np.abs(k[:, None] - k[None]); D[np.diag_indices(n)] = 9
    if n > 1:
        s = np.minimum(s, .2 * D.min(1))
    D[np.diag_indices(n)] = s; K = -np.log(D); w = np.linalg.solve(K + 20, np.ones(n))
    if w.min() <= 0:
        continue
    w /= w.sum(); L = np.log(1 / energy_cap(K)); T = rng.uniform(np.log(2), max(L, 1)); W = 1.3 * np.exp(-T) + 4 * eta; x0 = k.mean()
    p = lambda z: sum(wi * -np.log(np.maximum(np.abs(z - ki), si)) for wi, ki, si in zip(w, k, s))
    g = np.linspace(-W, W, 421); X, Y = np.meshgrid(x0.real + g, x0.imag + g); Z = X + 1j * Y; Bset = (np.abs(Z) < 1) & (p(Z) >= T)
    if Bset.sum() < 150:
        continue
    f = np.where(np.abs(Z) < 1, p(Z) - T, -.3); cs = [l[:, 0] + 1j * l[:, 1] for l in contour_generator(X[0], Y[:, 0], f).lines(0)]
    cs = [q for q in cs if abs(q[0] - q[-1]) < 1e-12 and np.ptp(q.real) > 6 * (g[1] - g[0])]
    if cs:
        worst = min(worst, colloc_cap(cs) * np.exp(T))
print('C: Proposition 3.3: smallest cap B * e^T found: %.3f (proved: k_0 = %.4f)' % (worst, 2 / 175))

# ---------------------------------------------------------------- D
kbest = 9; cases = 0; viol = 0
for _ in range(30000):
    n = rng.integers(1, 6); eta = 10 ** rng.uniform(-3, -.3); a0 = 1 - eta; size = eta * 10 ** rng.uniform(-9, -.7); a = a0 + size * np.sqrt(rng.random(n)) * np.exp(2j * np.pi * rng.random(n))
    w = rng.dirichlet(np.ones(n)); m = w * eta / 2 / (1 + 4 * size / eta); v = np.array([sum(m[j] * phi(a[i], a[j]) for j in range(n) if j != i) - m[i] * np.log(1 - abs(a[i]) ** 2) for i in range(n)])
    D = np.abs(a[:, None] - a[None]); D[np.diag_indices(n)] = 9; d = np.max(-v - m * np.log(.1 * np.minimum(D.min(1), eta))) * rng.uniform(1, 3); c = rng.uniform(.02, .98)
    if d <= 0:
        continue
    use = rng.random(n) < .7                                                       # E: the discs about some of the atoms only
    if not use.any():
        continue
    K = -np.log(D); K[np.diag_indices(n)] = (d + v) / m; K = K[np.ix_(use, use)]
    if K.max() > 500:
        continue
    e = energy_cap(K); L = np.log(1 / e); B = e ** c * min(1, d / L) ** (1 - c); z0 = a[use].mean(); rE = (np.abs(a[use] - z0) + np.exp(-(d + v[use]) / m[use])).max()
    if rE > B / 40:
        continue
    cases += 1; r = B / 40; u = lambda s: sum(mi * phi(z0 + s * np.exp(1j * th[::12]), ai) for mi, ai in zip(m, a)).max()
    viol += int(u(r) > -c * d)
    lo, hi = np.log(r), np.log(.5 * eta)                                           # the maximum over the circle increases with r
    for _ in range(30):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if u(np.exp(mid)) <= -c * d else (lo, mid)
    kbest = min(kbest, np.exp(lo) / B)
print('D: Proposition 1.7: %d cases with E in D(z0,r), r = B/40; violations: %d; smallest constant that occurs: %.2f (proved: 1/40)' % (cases, viol, kbest))
print('E: violations of v(a) <= m log(e/m): %d' % bad_atom)
