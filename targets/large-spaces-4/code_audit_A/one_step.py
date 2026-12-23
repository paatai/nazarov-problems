# Curated by Paata Ivanisvili
# Lemma 3.2 and the iteration, own code.  K enters only through an oracle that returns, for b >= 0,
# a vector |w| with | |w| - b/|b| |_2 <= eta and arbitrary signs.  The errors are chosen by an adversary:
# (A) off supp b, on the coordinates just above the lower threshold, with |p_j| equal to the margin
#     (cheapest way to push a coordinate below the threshold);
# (B) on supp b, w_j = 0 on a set of coordinates.
# Two schedules of thresholds are compared: the one of the report (equal decrements, then halving) and the
# geometric one r_i = (1 - 6 eta)^i of the audit.
import numpy as np
rng = np.random.default_rng(12345)

def phi(mu, r, th):
    return np.minimum(1.0, (np.maximum(r - mu, 0) / th) ** 2)

def oracle(b, v, a, rlow, T, eta, split):
    """T = multiplier 3 r sqrt(delta); returns |w| and signs that push v_j towards 0 for the harmed j"""
    m = len(b); nb = np.linalg.norm(b); bh = b / nb
    off = b == 0
    e = np.zeros(m); sg = rng.choice([-1.0, 1.0], size=m)
    budget = eta ** 2
    # (A) harm coordinates just above rlow: need T e_j >= (|v_j| - rlow a_j)+ , both signs of w occur, so each harmed
    #     coordinate is harmed for one of the two signs only
    boff = split * budget
    idx = np.where(off)[0]
    if len(idx):
        need = np.maximum(np.abs(v[idx]) - rlow * a[idx], 0) * 1.0001 / T
        gain = a[idx] ** 2 / np.maximum(need, 1e-300) ** 2      # harmed mass per unit of budget
        order = np.argsort(-gain)
        c = np.cumsum(need[order] ** 2)
        k = np.searchsorted(c, boff)
        ch = idx[order[:k]]
        e[ch] = need[order[:k]]
        # half of the harmed set is harmed for +w, the other half for -w
        half = rng.choice([-1.0, 1.0], size=len(ch))
        sg[ch] = -np.sign(v[ch]) * half
        sg[sg == 0] = 1.0
    absw = bh + e
    # (B) on the support
    bon = budget - (e ** 2).sum()
    on = rng.permutation(np.where(~off)[0])
    k = np.searchsorted(np.cumsum(bh[on] ** 2), bon)
    absw[on[:k]] = 0.0
    assert np.linalg.norm(absw - bh) <= eta * (1 + 1e-9)
    return absw * sg

def step(v, a, r, rl, eta, split):
    th = r - rl
    S = np.abs(v) < rl * a
    d = (a[S] ** 2).sum(); T = 3 * r * np.sqrt(d)
    w = oracle(np.where(S, a, 0.0), v, a, rl, T, eta, split)
    old = (a ** 2 * phi(np.abs(v) / a, r, th)).sum()
    cand = [v + s * T * w for s in (1, -1)]
    val = [(a ** 2 * phi(np.abs(c) / a, r, th)).sum() for c in cand]
    mean = 0.5 * sum(val)
    k = int(np.argmin(val))
    return cand[k], d, old, val[k], mean, T

# --- one step, random data -------------------------------------------------------------------------
worst = -9.0
for t in range(4000):
    m = int(rng.integers(5, 4000))
    a = np.abs(rng.normal(size=m)) ** rng.uniform(0.3, 3) + 1e-3
    a *= rng.uniform(0.3, 1) / np.linalg.norm(a)
    eta = rng.uniform(1e-3, 1 / 6)
    r = rng.uniform(0.05, 2)
    th = min(6 * r * eta * rng.choice([1.0, rng.uniform(1, 3)]), r)
    if 6 * r * eta > r: continue
    rl = r - th
    if rl <= 0: continue
    # many coordinates exactly at or slightly above the lower threshold
    fr = rng.uniform(0, 1, size=m)
    lo = rng.uniform(0, 0.5)
    v = np.where(fr < lo, rng.uniform(0, rl, size=m) if rl > 0 else 0.0,
                 rl + (r - rl) * rng.uniform(0, 1.3, size=m) ** rng.uniform(0.3, 4)) * a * rng.choice([-1, 1], size=m)
    if not (np.abs(v) < rl * a).any(): continue
    v2, d, old, new, mean, T = step(v, a, r, rl, eta, rng.choice([0.0, 0.5, 0.9, 1.0]))
    worst = max(worst, (mean - (old - d / 2)) / d)
print('one step: max over tests of (mean of Phi(v+), Phi(v-) minus (Phi(v)-delta/2)) / delta = %.4f  (must be <= 0)' % worst)

# --- whole procedure ---------------------------------------------------------------------------------
def run(m, eta, schedule, split, profile):
    j = np.arange(1, m + 1)
    if profile == 'flat': a = np.full(m, m ** -0.5)
    else: a = 1 / np.sqrt(j * np.log(np.e * j)) ; a /= np.linalg.norm(a)
    a = np.maximum(a, m ** -0.5) / 2 ** 0.5
    if schedule == 'report':
        J = int(1 / (12 * eta)); lev = [2 - 12 * eta * i for i in range(J + 1)]
        lev += [2.0 ** -i for i in range(1, 80)]; start = 4.0
    else:
        lev = [2 * (1 - 6 * eta) ** i for i in range(400)]; start = 4.0
    v = start * oracle(a, np.zeros(m), a, 0.0, 1.0, eta, 0.0); cost = start
    scales = 0
    for r, rl in zip(lev[:-1], lev[1:]):
        M0 = (a[np.abs(v) < r * a] ** 2).sum()
        if M0 == 0: rl = r; break
        while True:
            S = np.abs(v) < rl * a; d = (a[S] ** 2).sum()
            if d <= M0 ** 1.5: break
            v, d, old, new, mean, T = step(v, a, r, rl, eta, split)
            assert mean <= old - d / 2 + 1e-12
            cost += T
        scales += 1
        if not S.any(): break
    return cost, np.min(np.abs(v) / a), scales
print('whole procedure: cost of K, min |v_j|/a_j, their quotient, number of scales')
for m in (10 ** 3, 10 ** 5, 10 ** 6):
    for eta in (1 / 12, 0.02):
        for prof in ('flat', 'log'):
            out = []
            for sch in ('report', 'geometric'):
                res = [run(m, eta, sch, s, prof) for s in (0.0, 0.5, 1.0)]
                c = max(res, key=lambda t: t[0] / t[1])
                out.append('%s: %.2f %.3f -> %.2f (%d)' % (sch, c[0], c[1], c[0] / c[1], c[2]))
            print('m=%d eta=%.3f %s | ' % (m, eta, prof) + ' | '.join(out))
