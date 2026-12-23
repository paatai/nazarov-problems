# Curated by Paata Ivanisvili
# Theorems A, B, C of constructor_A2.md: worst v for given u and given sparse family, compared with the claimed bound.
# Prints sup of int(sum u_Q 1_Q)^p v / (X u(R)), X = 1+I (A), C_alpha (B), D_psi (C); must stay bounded in the depth.
import sys, math, numpy as np
from trees import *
def lux(st, vol, Phi):
    """Luxemburg functional of a step function for a nondecreasing left-continuous Phi (vectorized), by bisection in log"""
    s = np.array([a for a, _ in st]); h = np.array([b for _, b in st])
    lo, hi = -60.0, 60.0; base = (s * h).sum() / vol
    f = lambda t: (s * Phi(h / (base * 2.0 ** t))).sum() / vol
    for _ in range(60):
        mid = (lo + hi) / 2
        if f(mid) <= 1: hi = mid
        else: lo = mid
    return base * 2.0 ** hi
def growth(kind):
    L = lambda t: np.log2(np.maximum(t, 1.0))
    if kind == "loglog": f = lambda t: t * (1 + L(t)) * (1 + np.log1p(L(t))) ** 1.3
    if kind == "power": f = lambda t: np.where(t > 1, t ** 1.2, t)
    if kind == "stairs": f = lambda t: np.where(t > 1, 2.0 ** (4 * np.ceil(L(t) / 4 - 1e-12)) * (1 + 4 * np.ceil(L(t) / 4 - 1e-12)) ** 1.5, 0.0)
    if kind == "bigsteps":                        # Phi constant on long intervals, t/Phi far from monotone
        ed = np.cumsum([0] + [2.0 ** j for j in range(14)])
        def f(t):
            x = L(t); k = np.clip(np.searchsorted(ed, x - 1e-12), 0, len(ed) - 1)
            return np.where(t > 1, 2.0 ** ed[k] * (1 + k) ** 2.0, 0.0)
    return f
def integral(Phi, p, x1):
    """int_1^T (t/Phi)^(p-1) dt/t, T = 2^x1. For t <= T only: Phi may be replaced by infinity on (T,infty) if u/lambda_Q <= T,
    without changing any norm. (For p = 1.4 the full integral is infinite for 'loglog' and 'stairs'.)"""
    if x1 <= 0: return 0.0
    m = max(2000, int(200 * x1)); x = (np.arange(m) + 0.5) * x1 / m
    return float(np.mean(np.exp((p - 1) * math.log(2) * (x - np.log2(Phi(2.0 ** x))))) * x1 * math.log(2))
def run(p, seed, trials, depth):
    rng = np.random.default_rng(seed); res = {}
    for kind in ("loglog", "power", "stairs", "bigsteps"):
        Phi = growth(kind); best = (0, 0)
        for _ in range(trials):
            par = dict(kmax=2, thin=rng.random(), keep=[rng.uniform(0.5, 1), 1.0], spread=rng.choice([0.0, 1.0, 5.0]))
            R = build(rng, 1.0, 1.0, depth, par); N = nodes(R)
            c = {}; x1 = 0.0
            for q in N:
                lam = lux(steps(q), q.vol, Phi); assert q.uQ <= 2 * lam * (1 + 1e-9)
                c[q] = lam ** (-(p - 1))            # K_1 = 1
                x1 = max(x1, math.log2(max(h for _, h in steps(q)) / lam))
            val, _ = best_v(R, c, p); val /= R.mass; best = (max(best[0], val), max(best[1], val / (1 + integral(Phi, p, x1))))
        res[kind] = best
    for a in (0.2, 1.0):                           # Theorem B, alpha(t) = (1+log t)^(1+a)
        al = lambda t: (1 + math.log(t)) ** (1 + a); Ca = 1 + 1 / a; best = 0
        for _ in range(trials):
            par = dict(kmax=2, thin=rng.random(), keep=[rng.uniform(0.5, 1), 1.0], spread=rng.choice([0.0, 1.0, 5.0]))
            R = build(rng, 1.0, 1.0, depth, par); c = {}
            for q in nodes(R):
                st = steps(q); r = 1 + sum(s * h * math.log(h / q.uQ) for s, h in st if h > q.uQ) / q.mass
                c[q] = 1 / (q.uQ ** (p - 1) * r * al(r))
            val, _ = best_v(R, c, p); best = max(best, val / R.mass)
        res["entropy a=%.1f" % a] = (best, best / Ca)
    for a in (0.2, 1.0):                           # Theorem C, psi(t) = (1+|log t|)^(1+a)
        ps = lambda t: (1 + abs(math.log(t))) ** (1 + a); D = 1 + 2 / a; best = 0
        for _ in range(trials):
            par = dict(kmax=2, thin=rng.random(), keep=[rng.uniform(0.5, 1), 1.0], spread=0.0)
            R = build(rng, 1.0, 2.0 ** rng.uniform(-2 * depth, 4), depth, par)
            c = {q: 1 / (q.uQ ** (p - 1) * ps(q.uQ)) for q in nodes(R)}
            val, _ = best_v(R, c, p); best = max(best, val / R.mass)
        res["averages a=%.1f" % a] = (best, best / D)
    return res
if __name__ == "__main__":
    for p in (2.0, 1.4, 3.0):
        for depth in (4, 7, 10):
            r = run(p, 5, 60 if depth < 10 else 15, depth)
            print("p=%.1f depth %2d: " % (p, depth) + "; ".join("%s %.2f (%.3f)" % (k, a, b) for k, (a, b) in r.items()), flush=True)
