# Curated by Paata Ivanisvili
"""The Gaussian inequality with constant 1 below and above the critical exponent.
1. (evidence) Power iteration for the dual ratio  Q_q(g) = (|m|^q + int|Bg|^q)/int|g|^q  from many starts, not only odd ones.
   In dimension one  sup_g Q_q <= 1  is equivalent to the primal inequality for p = q/(q-1).  Constants have ratio 1, so a
   non-constant critical point with ratio > 1 means failure.  Reported: the largest ratio among non-constant limits, and R_p = Q^{-(p-1)}.
2. (evidence) the critical exponent p_* from the odd critical function (bisection on a fine grid).
The rigorous failure at p = 1.115 is in failure_certificate.py.
"""
import numpy as np

print("Curated by Paata Ivanisvili\nOutput of gauss_threshold.py")
rng = np.random.default_rng(7)
rho = lambda t: np.exp(-t * t / 2) / np.sqrt(2 * np.pi)
R, NN = 9.0, 18001
x = np.linspace(-R, R, NN)
h = x[1] - x[0]
w = rho(x) * h
w[[0, -1]] *= 0.5
w /= w.sum()
r = rho(x)


def cum(f):
    c = np.zeros_like(f)
    c[1:] = np.cumsum((f[1:] + f[:-1]) * h / 2)
    return c


def B(g):
    m = (g * w).sum()
    F = cum((g - m) * r)
    b = np.where(x > 0, F[-1] - F, -F) / r
    b[np.abs(x) > 8] = b[np.argmin(np.abs(np.abs(x) - 8))] * 0
    return m, b


def ratio(g, q):
    m, b = B(g)
    return (abs(m) ** q + (np.abs(b) ** q * w).sum()) / (np.abs(g) ** q * w).sum()


def step(g, q):
    """g -> F_p(phi), phi' = F_q(b), int phi = F_q(m); the ratio does not decrease"""
    m, b = B(g)
    s = max(np.abs(b).max(), abs(m))
    m, b = m / s, b / s
    d = np.sign(b) * np.abs(b) ** (q - 1)
    ph = cum(d)
    ph += np.sign(m) * abs(m) ** (q - 1) - (ph * w).sum()
    ph /= np.abs(ph).max()
    p = q / (q - 1)
    return np.sign(ph) * np.abs(ph) ** (p - 1)


def iterate(g, q, it):
    for _ in range(it):
        g = step(g, q)
    return g


for p in (1.05, 1.10, 1.11, 1.1156, 1.12, 8 / 7, 1.2, 4 / 3):
    q = p / (p - 1)
    best, allv, up = 0, [], 0
    for t in range(24):
        a = rng.standard_normal(4)
        if t == 0:
            g = np.tanh(x)
        elif t < 8:
            g = np.tanh(rng.uniform(.3, 3) * (x - 0.05 * t * a[0])) + 0.02 * t * a[1]
        elif t < 16:
            g = np.tanh(np.polyval(a * [.05, .3, 1, .3], x))
        else:
            g = np.sin(rng.uniform(.5, 3) * x + a[0]) + .3 * a[1]
        prev = ratio(g, q)
        mono = True
        for _ in range(12):
            g = iterate(g, q, 25)
            cur = ratio(g, q)
            mono &= cur >= prev - 1e-9
            prev = cur
        m = (g * w).sum()
        sd = np.sqrt(((g - m) ** 2 * w).sum() / (g ** 2 * w).sum())
        up += not mono
        if sd > 0.05:
            allv.append(prev)
    allv = sorted(set(np.round(allv, 6)), reverse=True)
    print(f"1. p={p:.5f} q={q:.4f}: ratios of the non-constant limits: {[float(v) for v in allv[:4]]}; largest -> R_p = {float(allv[0]) ** (-(p - 1)):.6f}; starts with decreasing ratio: {up}", flush=True)

# 2
def Rodd(p):
    q = p / (p - 1)
    g = iterate(np.tanh(x), q, 300)
    return ratio(g, q) ** (-(p - 1))
lo, hi = 1.11, 1.12
for _ in range(14):
    mid = (lo + hi) / 2
    if Rodd(mid) < 1:
        lo = mid
    else:
        hi = mid
print(f"2. the odd critical function has R_p = 1 at p_* = {lo:.5f}...{hi:.5f};  R_p at 8/7 = {Rodd(8 / 7):.6f}", flush=True)
