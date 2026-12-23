"""Sanity checks for Section 3 of the blind reconstruction A (Theorem 1).

1. Inequality (1): f(x+h) + f(x-h) <= 2 f(x) + 2 h^2/D^2 for random x, h, t < T.
2. Lemma 2 / Lemma 3 with an adversarial oracle in place of Lemma 1.  The proof uses
   only that for g >= 0 the oracle returns w with  sum_j (|w_j| - g_j)^2 <= 2 eps |g|^2.
   The adversary spends exactly this budget: half of it on failures inside the set S
   (|w_j| just below 2 a_j), half on pushing coordinates outside S that lie just above
   the lower threshold below it, with random signs so that neither choice of s helps.
   Checked in every step: Phi(v') <= Phi(v) - m/2.  Checked per stage:
   final M_t <= M^{3/2} and total cost <= 6 M^{1/4}.
"""
import numpy as np

rng = np.random.default_rng(4)


def f(x, t, T):
    D = T - t
    q = (np.maximum(T - np.abs(x), 0.0) / D) ** 2
    return np.minimum(1.0, q)


# --- 1. inequality (1)
worst = -np.inf
for _ in range(200000):
    T = rng.uniform(1e-3, 1)
    t = rng.uniform(0, T) if rng.random() < 0.9 else 0.0
    D = T - t
    x = rng.uniform(-1.5 * T, 1.5 * T)
    h = rng.uniform(-2 * T, 2 * T)
    lhs = f(x + h, t, T) + f(x - h, t, T)
    rhs = 2 * f(x, t, T) + 2 * h * h / D ** 2
    worst = max(worst, lhs - rhs)
print("inequality (1): max(lhs - rhs) =", worst, "(must be <= 0 up to rounding)")


# --- 2. adversarial oracle
def oracle(g, v, a, t, eps, fail_share=0.5):
    """Returns w with sum(|w|-g)^2 <= 2 eps |g|^2, adversarial for thresholds t."""
    budget = 2 * eps * np.sum(g ** 2)
    S = g > 0
    w = g * rng.choice([-1.0, 1.0], size=g.size)
    b1 = budget * fail_share
    idx = np.nonzero(S)[0]
    rng.shuffle(idx)
    cost_fail = (g[idx] - 1.99 * a[idx]) ** 2
    c = np.cumsum(cost_fail)
    fail = idx[c <= b1]
    w[fail] = 1.99 * a[fail] * np.sign(w[fail])
    b2 = budget - np.sum(cost_fail[c <= b1])
    out = np.nonzero(~S)[0]
    gap = np.abs(v[out]) - t * a[out]          # >= 0 outside S
    order = out[np.argsort(gap / a[out])]
    need = (np.abs(v[order]) - t * a[order]) * (1 + 1e-9) + 1e-15
    c = np.cumsum(need ** 2)
    push = order[c <= b2]
    w[push] = -np.sign(v[push]) * need[c <= b2] * rng.choice([-1.0, 1.0], size=push.size)
    assert np.sum((np.abs(w) - g) ** 2) <= budget * (1 + 1e-9)
    return w


def phi(v, a, t, T):
    return np.sum(a ** 2 * f(v / a, t, T))


def mass_below(v, a, s):
    return np.sum(a[np.abs(v) < s * a] ** 2)


def run_stage(v, a, t, T, eps, fail_share=0.5):
    M = mass_below(v, a, T)
    cost = 0.0
    steps = 0
    while True:
        m_k = mass_below(v, a, t)
        if m_k <= M ** 1.5:
            break
        S = np.abs(v) < t * a
        g = 3 * a * S
        w = oracle(g, v, a, t, eps, fail_share)
        old = phi(v, a, t, T)
        cands = [v + w, v - w]
        vals = [phi(u, a, t, T) for u in cands]
        v = cands[int(np.argmin(vals))]
        assert min(vals) <= old - m_k / 2 + 1e-12, (min(vals), old, m_k)
        cost += 3 * np.sqrt(m_k)
        steps += 1
        assert steps < 10 ** 6
    return v, M, mass_below(v, a, t), cost, steps


for eps in (1e-4, 1e-5, 1e-6):
    D = 9 * np.sqrt(eps)
    for m in (2000, 20000):
        for kind in ("flat", "levels"):
            a = np.ones(m) if kind == "flat" else np.exp(-rng.uniform(0, 8, m))
            a /= np.linalg.norm(a)
            for T in (1.0, 0.75):
                t = T - D
                # start: most coordinates above T, an adversarial band just above t, some below
                r = np.where(rng.random(m) < 0.02, rng.uniform(0, t, m),
                             np.where(rng.random(m) < 0.05, t + D * rng.random(m),
                                      T + rng.exponential(0.3, m)))
                v = r * a * rng.choice([-1.0, 1.0], m)
                v2, M, final, cost, steps = run_stage(v, a, t, T, eps)
                ok = final <= M ** 1.5 + 1e-15 and cost <= 6 * M ** 0.25 + 1e-12
                print(f"eps={eps:.0e} m={m:6d} {kind:6s} T={T:4.2f} M={M:.4f} "
                      f"M^1.5={M**1.5:.5f} final={final:.5f} steps={steps:3d} "
                      f"cost={cost:.3f} bound={6*M**0.25:.3f} ok={ok}")
                assert ok


# --- 3. harder start: the mass below T sits in a thin band just above t, only a little
# more than M^{3/2} is below t, and the oracle spends its whole budget on pushes.
print("harder start (thin band just above t, all budget on pushes)")
for eps in (1e-4, 1e-6):
    D = 9 * np.sqrt(eps)
    for m in (20000, 200000):
        for kind in ("flat", "levels"):
            for band in (1e-3, 1e-1, 1.0):
                a = np.ones(m) if kind == "flat" else np.exp(-rng.uniform(0, 8, m))
                a /= np.linalg.norm(a)
                T, t = 1.0, 1.0 - D
                p_band = 0.02
                p_bad = 2.0 * (p_band ** 1.5)
                u = rng.random(m)
                r = np.where(u < p_bad, rng.uniform(0, t, m),
                             np.where(u < p_bad + p_band, t + band * D * rng.random(m),
                                      T + rng.exponential(0.3, m)))
                v = r * a * rng.choice([-1.0, 1.0], m)
                v2, M, final, cost, steps = run_stage(v, a, t, T, eps, fail_share=0.0)
                ok = final <= M ** 1.5 + 1e-15 and cost <= 6 * M ** 0.25 + 1e-12
                print(f"eps={eps:.0e} m={m:6d} {kind:6s} band={band:5.3f} M={M:.4f} "
                      f"M^1.5={M**1.5:.5f} final={final:.5f} steps={steps:3d} "
                      f"cost={cost:.3f} bound={6*M**0.25:.3f} ok={ok}")
                assert ok
