# Curated by Paata Ivanisvili
# Section 4 of constructor_A2.md: brute force over intervals for K_1, K_2 and the lower bound of int |Hu|^p v (n = 1).
import numpy as np, math
rng = np.random.default_rng(3)
def fam():
    L = lambda t: np.log2(np.maximum(t, 1.0))
    yield "t", 1.0, lambda t: t
    yield "t(1+log t)^1.5", 1.0, lambda t: t * (1 + L(t)) ** 1.5
    yield "t^1.3", 1.0, lambda t: np.where(t > 1, t ** 1.3, t)
    # theta = 1/2: flat growth t^(1/2) on long intervals, then jumps (Phi(t)/t not monotone, Phi(t) >= t)
    ed = 2.0 ** np.cumsum([0, 2, 4, 8, 16, 32, 64, 128])
    def f(t):
        t = np.asarray(t, float); k = np.clip(np.searchsorted(ed, t, side="left"), 1, len(ed) - 1)
        return np.where(t > 1, ed[k] * np.sqrt(t / ed[k]) * 1.0, np.sqrt(np.maximum(t, 0)))
    yield "steps, theta=1/2", 0.5, f
def inv(Phi, y):                                    # sup{t : Phi(t) <= y}
    lo, hi = 0.0, math.log2(max(y, 1.0)) + 1e-9
    for _ in range(80):
        mid = (lo + hi) / 2
        if Phi(np.array(2.0 ** mid)) <= y * (1 + 1e-12): lo = mid
        else: hi = mid
    return 2.0 ** lo
for name, th, Phi in fam():
    for p in (1.4, 2.0, 3.0):
        q = p / (p - 1)
        for m in (4, 12, 40):
            beta = np.array([(2.0 ** -m * inv(Phi, 2.0 ** (m - k))) ** (p - 1) for k in range(m + 1)])
            assert np.all(np.diff(beta) <= 1e-12 * beta[:-1])
            edges = np.array([0.0] + [2.0 ** -k for k in range(m, -1, -1)]); val = np.array([beta[m]] + [beta[k] for k in range(m - 1, -1, -1)])
            K1 = K2 = 0.0
            for _ in range(6000):
                s = 2.0 ** rng.uniform(-m - 3, 3); a = rng.choice([-1, 1]) * 2.0 ** rng.uniform(-m - 6, 0) if rng.random() < .8 else 0.0
                b = a + s; ov = np.clip(np.minimum(edges[1:], b) - np.maximum(edges[:-1], a), 0, None)
                if ov[0] <= 1e-14 * s: continue
                K1 = max(K1, (2.0 ** m / inv(Phi, s / ov[0])) ** (p - 1) * (ov * val).sum() / s)
                K2 = max(K2, 2.0 ** m * ov[0] / s * math.sqrt((ov * val ** 2).sum() / s) ** (q - 1))   # Phi_2 = t^2
            low = 0.0
            for k in range(m):
                x = np.linspace(2.0 ** (-k - 1), 2.0 ** -k, 4001); x = (x[1:] + x[:-1]) / 2
                H = 2.0 ** m / math.pi * np.abs(np.log(np.abs(x / (x - 2.0 ** -m)))); low += (H ** p).mean() * 2.0 ** (-k - 1) * beta[k]
            tm = inv(Phi, 2.0 ** m); g = np.linspace(0, math.log2(tm), 40001)[1:]; t = 2.0 ** g
            I = ((t / Phi(t)) ** (p - 1)).sum() * (g[1] - g[0]) * math.log(2) if tm > 1 else 0.0
            print("%-18s p=%.1f m=%2d K1 %.2f <= %.2f, K2 %.2f <= 4, int|Hu|^p v / (1+I_m) = %.3f, I_m = %.2f" % (name, p, m, K1, max(4 ** ((p - 1) / th), 2 ** (p - 1)), K2, low / (1 + I), I))
            assert K1 <= max(4 ** ((p - 1) / th), 2 ** (p - 1)) * (1 + 1e-6) and K2 <= 4 * (1 + 1e-6)
