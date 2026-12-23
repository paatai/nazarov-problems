# Curated by Paata Ivanisvili
# Sanity check of the one-step lemma and of the whole procedure in the near-isometric theorem.
# The body K enters only through an oracle: for every b >= 0 it returns w in K with
# | |w| - b/|b| |_2 <= eta (this is what d(K) >= 1 - eta^2/2 gives).  Here the oracle is
# adversarial: the error e is placed on the coordinates that hurt most, with random signs.
import numpy as np

rng = np.random.default_rng(0)


def phi(mu, r, th):
    return np.minimum(1.0, (np.maximum(r - mu, 0) / th) ** 2)


def oracle(b, v, a, r, rminus, eta, mode):
    m = len(b)
    bh = b / np.linalg.norm(b)
    e = np.zeros(m)
    mu = np.abs(v) / a
    off = b == 0
    if mode == 'reservoir':      # error on coordinates just above the lower threshold
        idx = np.where(off & (mu >= rminus) & (mu < r))[0]
        if len(idx):
            idx = idx[np.argsort(mu[idx])][: max(1, len(idx) // 3)]
            e[idx] = a[idx]
    if mode == 'random' or not e.any():
        e = np.where(off, np.abs(rng.normal(size=m)) * a, 0)
    ang = rng.uniform(0, np.pi / 2)
    # deficit on supp b: |w_j| = 0 on a set T of coordinates with sum_T bh^2 as large as allowed
    f = np.zeros(m)
    on = rng.permutation(np.where(~off)[0])
    budget = (eta * (np.sin(ang) if off.any() else 1.0)) ** 2
    T = on[np.cumsum(bh[on] ** 2) <= budget]
    f[T] = bh[T]
    ne, nf = np.linalg.norm(e), np.linalg.norm(f)
    if ne == 0:
        ang = np.pi / 2
    if nf == 0:
        ang = 0
    e = eta * (np.cos(ang) * e / max(ne, 1e-300) - np.sin(ang) * f / max(nf, 1e-300))
    absw = np.maximum(bh + e, 0)
    assert np.linalg.norm(absw - bh) <= eta + 1e-9
    return absw * rng.choice([-1, 1], size=m)


def step(v, a, r, rminus, eta, mode):
    th = r - rminus
    mu = np.abs(v) / a
    S = mu < rminus
    delta = (a[S] ** 2).sum()
    b = np.where(S, a, 0)
    w = oracle(b, v, a, r, rminus, eta, mode)
    old = (a ** 2 * phi(mu, r, th)).sum()
    cand = [v + s * 3 * r * np.sqrt(delta) * w for s in (1, -1)]
    vals = [(a ** 2 * phi(np.abs(c) / a, r, th)).sum() for c in cand]
    k = int(np.argmin(vals))
    return cand[k], delta, old, vals[k], 3 * r * np.sqrt(delta)


def one_step_tests():
    worst = -np.inf
    for t in range(300):
        m = int(rng.integers(50, 3000))
        a = np.abs(rng.normal(size=m)) + 0.05
        a /= np.linalg.norm(a)
        eta = rng.uniform(0.01, 1 / 12)
        r = rng.uniform(0.2, 2)
        th = 6 * r * eta * rng.uniform(1, 2)
        rminus = r - th
        if rminus <= 0:
            continue
        v = a * rng.choice([-1, 1], size=m) * rng.uniform(0, 1.5 * r, size=m)
        v, delta, old, new, _ = step(v, a, r, rminus, eta, rng.choice(['reservoir', 'random']))
        worst = max(worst, (new - (old - delta / 2)) / delta)
    print('one step: max of (new - (old - delta/2))/delta over tests =', round(worst, 4), '(must be <= 0)')


def full_run(m, eta, mode):
    a = np.full(m, m ** -0.5)
    w = oracle(a, np.zeros(m), a, 2, 1, eta, 'random')
    v = 4 * w
    cost = 4.0
    J = int(1 / (12 * eta))
    levels = [2 - 12 * eta * j for j in range(J + 1)] + [2.0 ** -i for i in range(1, 60)]
    levels = [x for i, x in enumerate(levels) if i == 0 or x < levels[i - 1]]
    for r, rm in zip(levels[:-1], levels[1:]):
        mass0 = (a[np.abs(v) < r * a] ** 2).sum()
        steps = 0
        while True:
            S = np.abs(v) < rm * a
            d = (a[S] ** 2).sum()
            if d <= mass0 ** 1.5:
                break
            v, d, old, new, c = step(v, a, r, rm, eta, mode)
            assert new <= old - d / 2 + 1e-12
            cost += c
            steps += 1
        if not (np.abs(v) < rm * a).any():
            break
    lev = np.min(np.abs(v) / a)
    print(f'full run m={m} eta={eta:.3f} oracle={mode}: K-cost {cost:.2f}, min |v_j|/a_j {lev:.3f}, ratio {cost / lev:.2f}')


one_step_tests()
for m in (1000, 100000):
    for eta in (0.02, 1 / 12):
        for mode in ('reservoir', 'random'):
            full_run(m, eta, mode)
