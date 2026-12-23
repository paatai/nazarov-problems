# Curated by Paata Ivanisvili
# The proof of item (x) on the sheet N141, run literally: Step 2 with levels T > t, T - t >= 9 sqrt(eps), g = 3a on the failing set.
# K enters only through Step 1: an oracle returns |w| with | |w| - g |^2 <= 2 eps |g|^2 and arbitrary signs; an adversary places the error.
import numpy as np
rng = np.random.default_rng(2026)
f = lambda x, T, D: np.minimum(1.0, (np.maximum(T - np.abs(x), 0) / D) ** 2)

# concavity of ((T-|x|)_+/D)^2 - x^2/D^2 and the inequality f(x+h)+f(x-h) <= 2f(x)+2h^2/D^2
T = rng.uniform(0.01, 1, 10 ** 6); D = T * rng.uniform(0.001, 1, 10 ** 6); x = rng.uniform(-1.5, 1.5, 10 ** 6); h = rng.normal(size=10 ** 6) * rng.choice([.01, .1, 1], 10 ** 6)
print('max of f(x+h)+f(x-h)-2f(x)-2h^2/D^2 = %.2e (must be <= 0 up to rounding)' % (f(x + h, T, D) + f(x - h, T, D) - 2 * f(x, T, D) - 2 * h ** 2 / D ** 2).max())

def oracle(S, v, a, t, eps):
    g = np.where(S, 3 * a, 0.0); G2 = (g ** 2).sum(); bud = 2 * eps * G2; e = np.zeros(len(a)); sg = rng.choice([-1.0, 1.0], len(a))
    off = np.where(~S)[0]
    if len(off):                       # push coordinates just above t a_j below it, half of them for each sign of w
        need = np.maximum(np.abs(v[off]) - t * a[off], 0) * 1.0001 + 1e-15; o = np.argsort(need / a[off])
        k = np.searchsorted(np.cumsum(need[o] ** 2), rng.uniform(0, 1) * bud); ch = off[o[:k]]; e[ch] = need[o[:k]]
        sg[ch] = -np.sign(v[ch]) * rng.choice([-1.0, 1.0], k); sg[sg == 0] = 1
    on = rng.permutation(np.where(S)[0]); k = np.searchsorted(np.cumsum(g[on] ** 2), bud - (e ** 2).sum()); w = g + e; w[on[:k]] = 0
    return w * sg, np.sqrt(G2)

worst, stages, cost_ratio, nsteps = -9.0, 0, 0.0, 0
def stage(v, a, T, t, V, eps):
    global worst, cost_ratio, nsteps
    D = T - t; cost, n = 0.0, 0
    while True:
        S = np.abs(v) < t * a; mu = (a[S] ** 2).sum()
        if mu <= V ** 1.5: break
        w, c = oracle(S, v, a, t, eps); P = lambda u: (a ** 2 * f(u / a, T, D)).sum()
        p0, p = P(v), (P(v + w), P(v - w)); worst = max(worst, (0.5 * sum(p) - p0 + mu / 2) / mu)
        assert abs(c - 3 * np.sqrt(mu)) < 1e-9; v = v + w if p[0] <= p[1] else v - w; cost += c; n += 1; nsteps += 1
    assert n <= 2 * V ** -0.5 + 1e-9 and cost <= 6 * V ** 0.25 + 1e-9
    cost_ratio = max(cost_ratio, cost / (6 * V ** 0.25)); return v, cost

for r in range(3000):
    m = int(rng.integers(20, 20000)); a = np.abs(rng.normal(size=m)) ** rng.uniform(.3, 3) + 1e-4; a = np.maximum(a / np.linalg.norm(a), m ** -.5); a /= np.linalg.norm(a)
    eps = 10 ** rng.uniform(-6, -2.2); T = rng.uniform(9 * np.sqrt(eps), 1) if rng.uniform() < .7 else 1.0; t = max(T - 9 * np.sqrt(eps) * rng.choice([1, 1.5]), 0)
    if T - t < 9 * np.sqrt(eps) * .999: continue
    # failing coordinates (mass about q), few coordinates between the levels (many of them just above t), the others above T
    q = 10 ** rng.uniform(-3, -.3); mid = q * rng.uniform(0, .6); u = rng.uniform(size=m)
    mult = np.where(u < q, rng.uniform(0, max(t, 1e-9), m), np.where(u < q + mid, t + (T - t) * rng.uniform(0, 1, m) ** 4, T + rng.exponential(.3, m)))
    v = a * rng.choice([-1, 1], m) * mult
    V = min(1.0, (a[np.abs(v) < T * a] ** 2).sum())
    if V > 0: stage(v, a, T, t, V, eps); stages += 1
assert nsteps > 1000, 'vacuous test'
print('Step 2: %d stages, %d correction steps; max of (mean of Phi - (Phi - mu/2))/mu = %.4f (must be <= 0); max cost / (6 V^(1/4)) = %.3f (<= 1)' % (stages, nsteps, worst, cost_ratio))

# the arithmetic of Step 3, in logarithms, for eps -> 0 and the largest m allowed: ln(2m) = exp(c0 eps^(-1/4)), respectively any m
for eps in (1e-8, 1e-12, 1e-16):
    d = eps ** .125; I = np.floor(d / (9 * np.sqrt(eps))); lhs = I * np.log(1.5) + np.log(.75 * np.log(1 / eps) - np.log(2))   # ln of ln(1/M_I)
    c0 = 1e-3; rhs = np.log(np.exp(min(c0 * eps ** -.25, 700)) + .25 * np.log(1 / eps)) if c0 * eps ** -.25 < 700 else c0 * eps ** -.25
    print('second bound, eps=%.0e: T_I = %.4f >= 1-2 delta = %.4f; ln ln(1/M_I) = %.3g > ln ln(2m/eta^2) = %.3g' % (eps, 1 - d - 9 * I * np.sqrt(eps), 1 - 2 * d, lhs, rhs))
lam = 8.0
for i in range(60): assert lam <= 20 * 2.0 ** i; lam = 2 * (lam + 6)
print('first bound: multiples of K in the doubling phase stay <= 20 * 2^i; kappa = ln2/ln(3/2) = %.5f' % (np.log(2) / np.log(1.5)))
