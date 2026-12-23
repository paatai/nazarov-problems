# Audit stress test of Lemmas 3 and 4 of constructor_A.md (numerical evidence only).
# Lemma 4: F = prod (z - zeta_i), m = L K zeros, conjugation-symmetric, many adversarial configurations.
#   For t in [-1/4,1/4] compute  Y(t) = log sup_{|z-t| <= A/K} |F(z)/F(t)|  and its quantiles; they must stay
#   bounded when K grows (with A, L fixed).
# Lemma 3: maximise the drop  avg_{[-1/4,1/4]} v - max_{[-1,-1/2]} v  of v = K^{-1} log|F| under the constraint
#   |v'| <= s off a set of small measure: here simply measure |{t in [-1,1]: |v'| >= c}| for functions F that
#   satisfy the hypotheses (normalised drop 1/10), with zeros placed to hide the slope.
import numpy as np

rng = np.random.default_rng(7)


def conf(name, m):
    """zeros (complex array) symmetric about the real axis, inside a neighbourhood of [-1/2,1/2]"""
    if name == 'random real':
        return rng.uniform(-.5, .5, m) + 0j
    if name == 'equispaced real':
        return np.linspace(-.5, .5, m) + 0j
    if name == 'one cluster':
        return rng.normal(0, .02, m) + 0j
    if name == 'multiple zero at 0':
        return np.zeros(m) + 0j
    if name == 'Cantor':
        x = np.zeros(m)
        for k in range(1, 14):
            x += 2 * rng.integers(0, 2, m) / 3. ** k
        return x - .5 + 0j
    if name == 'parallel to the axis':          # zeros on two lines Im = +-h, h ~ 2/K: strong oscillation of F
        t = np.linspace(-.6, .6, m // 2)
        h = 2.0 / m
        return np.concatenate([t + 1j * h, t - 1j * h])
    if name == 'half cluster far':
        a = rng.uniform(-.1, .1, m // 4) + 1j * rng.uniform(0, .1, m // 4)
        b = rng.uniform(-.5, .5, m // 2) + 0j
        return np.concatenate([a, a.conj(), b])
    raise ValueError(name)


names = ['random real', 'equispaced real', 'one cluster', 'multiple zero at 0', 'Cantor', 'parallel to the axis', 'half cluster far']
A = 2.0
print('Lemma 4, A = 2, m = K zeros: quantiles (50%, 90%, 97%) of log sup_{|z-t|<=A/K}|F(z)|/|F(t)| over t in [-1/4,1/4]')
ph = np.exp(2j * np.pi * np.arange(48) / 48)
for name in names:
    row = []
    for K in (50, 200, 800, 3200):
        z = conf(name, K)
        t = rng.uniform(-.25, .25, 1500)
        lt = np.array([np.sum(np.log(np.abs(s - z))) for s in t])
        best = np.full(t.size, -np.inf)
        for p in ph:
            w = t + A / K * p
            best = np.maximum(best, np.array([np.sum(np.log(np.abs(s - z))) for s in w]))
        q = np.quantile(best - lt, [.5, .9, .97])
        row.append('(%.1f %.1f %.1f)' % tuple(q))
    print('  %-22s' % name, ' K=50,200,800,3200: ', '  '.join(row))

print('Lemma 3: v = (1/K) log|F| with drop 1/10 between [-1,-1/2] and [-1/4,1/4]; measure of {|v\'| >= c}, c = .02, .05, .1')
tt = np.linspace(-1, 1, 20001)
for name, hd, zs in [
    ('linear exponent (no zeros)', lambda t: 0.16 * t, None),
    ('steep analytic step', lambda t: 0.1 / (1 + np.exp(-20 * (t + .4))), None),
    ('real zeros on [-1,-1/2] pull v down', lambda t: 0 * t, ('real', -1.0, -0.5, 0.12)),
    ('zeros above [-1,-1/2], height 0.05', lambda t: 0 * t, ('line', -1.0, -0.5, 0.12, .05)),
]:
    v = hd(tt)
    dv = np.gradient(v, tt)
    if zs is not None:
        mass = zs[3]
        K = 4000
        m = int(mass * K)
        x = np.linspace(zs[1], zs[2], m)
        zz = x + (0 if zs[0] == 'real' else 1j * zs[4])
        for a in zz:
            d = tt - a
            v = v + np.log(np.maximum(np.abs(d), 1e-12)) / K
            dv = dv + np.real(1 / np.where(np.abs(d) < 1e-9, 1e-9, d)) / K
    drop = np.mean(v[np.abs(tt) <= .25]) - np.quantile(v[(tt >= -1) & (tt <= -.5)], .98)
    f = .1 / drop
    print('  %-40s drop %.3f (rescaled to 0.1):' % (name, drop),
          ' '.join('%.3f' % (2 * np.mean(np.abs(dv) * f >= c)) for c in (.02, .05, .1)))
