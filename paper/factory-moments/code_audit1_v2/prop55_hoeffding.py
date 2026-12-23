"""Checks for Proposition 5.5 and for inequality (1.6) on random algorithms (floating point; evidence only).

A random algorithm of horizon H is given by numbers a[m][k], b[m][k]: the probabilities of the events
"N = m, output 0" and "N = m, output 1", given k heads among the first m tosses of the p-coin.  They are
produced by a random adapted rule on the binary tree, so that they come from a real stopping rule.
Run: nice -n 10 python3 prop55_hoeffding.py
"""
import math
import numpy as np

rng = np.random.default_rng(3)


def random_rule(H):
    """stop/output probabilities depend on the whole word; returns, for m <= H, vectors q0[m][k], q1[m][k]
    with P_p(N=m, output i) = sum_k q_i[m][k] p^k (1-p)^(m-k) (binomial factor included)"""
    alive = {(): 1.0}
    q0 = [np.zeros(m + 1) for m in range(H + 1)]; q1 = [np.zeros(m + 1) for m in range(H + 1)]
    style = rng.integers(3)
    for m in range(1, H + 1):
        new = {}
        for w, pr in alive.items():
            for x in (0, 1):
                ww = w + (x,)
                k = sum(ww)
                s = 1.0 if m == H else (rng.random() ** 3 if style == 0 else (rng.random() < 0.3) * 1.0 if style == 1 else 0.5 * (abs(k - m / 2) > math.sqrt(m) / 2))
                o = rng.random() if style != 2 else 1.0 * (k > m / 2)
                q1[m][k] += pr * s * o; q0[m][k] += pr * s * (1 - o)
                if s < 1:
                    new[ww] = pr * (1 - s)
        alive = new
    return q0, q1


def val(c, p):
    m = len(c) - 1; k = np.arange(m + 1)
    return float(np.sum(c * p ** k * (1 - p) ** (m - k)))


worst = {'tilt': 1e9, 'sum': 1e9, 'hoeff': 1e9}
for trial in range(120):
    H = int(rng.integers(3, 12))
    q0, q1 = random_rule(H)
    pr = lambda q, p: [val(q[m], p) for m in range(1, H + 1)]
    ms = np.arange(1, H + 1)
    h0, h1 = np.array(pr(q0, 0.5)), np.array(pr(q1, 0.5))
    assert abs(h0.sum() + h1.sum() - 1) < 1e-9
    for v in (0.05, 0.2, 0.5, 1.0):
        x = math.exp(v) / (1 + math.exp(v))
        a, b = np.array(pr(q0, x)), np.array(pr(q0, 1 - x))
        worst['tilt'] = min(worst['tilt'], float(np.min(a + b - 2 * np.exp(-ms * v * v / 8) * h0)))
        for n in range(1, H + 1):
            lhs = (a + b)[:n].sum()
            rhs = 2 * h0[:n].sum() - v * v / 4 * np.sum((ms * (h0 + h1))[:n])
            worst['sum'] = min(worst['sum'], lhs - rhs)
    for _ in range(20):
        p1, p, p2 = np.sort(rng.random(3))
        EN = float(np.sum(ms * (np.array(pr(q0, p)) + np.array(pr(q1, p)))))
        worst['hoeff'] = min(worst['hoeff'], (p2 - p1) * EN - abs(sum(pr(q1, p2)) - sum(pr(q1, p1))))
print('smallest value of (left - right) over 120 random algorithms:', {k: round(v, 12) for k, v in worst.items()})
assert min(worst.values()) > -1e-10
vv = np.linspace(1e-6, 1, 100001)
print('min over 0<v<=1 of (x_v - 1/2)/v =', float(np.min(0.5 * np.tanh(vv / 2) / vv)), '(needed: 0.2)')
print('x_1 =', math.e / (1 + math.e), ' 7/8 =', 7 / 8)
for al in (0.1, 0.3, 0.5, 0.7, 0.9, 0.99):
    r1 = max(sum(2 ** (j * al) for j in range(40) if 2 ** j < N) / (N ** al / (1 - 2 ** -al)) for N in list(range(1, 300)) + [2 ** 20, 2 ** 20 + 1])
    r2 = max(sum(2 ** (-j * (1 - al)) for j in range(4000) if 2 ** j >= N) / (N ** (al - 1) / (1 - 2 ** (al - 1))) for N in list(range(1, 300)))
    print('alpha=%.2f  geometric sums / bounds: %.4f  %.4f' % (al, r1, r2))
    assert r1 <= 1 + 1e-9 and r2 <= 1 + 1e-9
