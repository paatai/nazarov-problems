# Curated by Paata Ivanisvili
# Properties (A), (B), (C) for the label sets of Theorems A and B, with exact step functions Phi (left-continuous, values 0 and
# infinity allowed, Phi(t) >= t only for t > 1) and random step functions u. Evidence only.
import numpy as np, math
rng = np.random.default_rng(23)
def make_phi():
    """nondecreasing, left-continuous step function: value val[k] on (2^x[k-1], 2^x[k]]; Phi(t) >= t for t > 1"""
    x = [-40.0]
    while x[-1] < 60: x.append(x[-1] + rng.exponential(rng.choice([0.2, 1.0, 6.0])))
    x = np.array(x); low = np.where(x > 0, x, -80.0)
    lv = np.maximum.accumulate(np.maximum(low, np.where(x > 0, x + rng.exponential(rng.choice([0.3, 3.0]), len(x)), rng.uniform(-80, 0, len(x)))))
    zero = rng.random() < 0.5; top = np.inf if rng.random() < 0.3 else None; cut = rng.uniform(1, 50)
    def Phi(t):
        t = np.asarray(t, float); lt = np.log2(np.maximum(t, 1e-300)); k = np.clip(np.searchsorted(x, lt - 1e-13), 0, len(x) - 1)
        v = 2.0 ** lv[k]
        if zero: v = np.where(lt <= 0, 0.0, v)
        if top is not None: v = np.where(lt > cut, np.inf, v)
        return np.where(t == 0, 0.0, v)
    return Phi, x
def lux(s, h, Phi, x):
    """exact: the infimum is attained at a value where some h/lambda is a jump point"""
    cand = np.unique((h[:, None] / 2.0 ** x[None, :]).ravel()); cand = np.append(cand, [h.max()] if h.max() > 0 else [])
    cand = np.sort(cand); lo, hi = 0, len(cand) - 1
    f = lambda l: (s * np.where(h > 0, Phi(h / l), 0)).sum()
    if f(cand[hi] * (1 + 1e-12)) > 1: return None
    while lo < hi:
        m = (lo + hi) // 2
        if f(cand[m] * (1 + 1e-12)) <= 1: hi = m
        else: lo = m + 1
    return cand[lo] * (1 + 1e-12)
worstA = 0; worstB = 0; n = 0
for _ in range(1500):
    Phi, x = make_phi()
    for _ in range(6):
        k = int(rng.integers(1, 9)); s = rng.dirichlet(np.full(k, rng.choice([0.05, 1.0]))); h = 2.0 ** rng.normal(0, rng.choice([1.0, 8.0]), k)
        if rng.random() < .3: h[0] = 0
        u = (s * h).sum()
        if u <= 0: continue
        lam = lux(s, h, Phi, x)
        if lam is None: continue
        n += 1; assert u <= 2 * lam * (1 + 1e-9); kap = max(2 * lam / u, 1.0)
        i = math.floor(math.log2(u)); r = math.floor(math.log2(kap)); bad = 0.0
        for sv, hv in zip(s, h):
            if hv <= 0: continue
            nn = math.floor(math.log2(hv)) - i - r - 1; t = 2.0 ** nn; ph = float(Phi(t)); g = math.inf if ph == 0 else t / ph
            if not (nn >= -r - 5 and g >= 2.0 ** (-r - 7)): bad += sv * hv
        worstA = max(worstA, bad / u); assert bad <= u / 8 * (1 + 1e-9)
        # entropy version
        rho = 1 + sum(sv * hv * math.log(hv / u) for sv, hv in zip(s, h) if hv > u) / u
        badB = sum(sv * hv for sv, hv in zip(s, h) if hv > 0 and not (i - 4 <= math.floor(math.log2(hv)) <= i + 1 + 24 * rho))
        worstB = max(worstB, badB / u); assert badB <= u / 8 * (1 + 1e-9)
print("cases %d; largest u-mass outside W: Theorem A %.4f, Theorem B %.4f (allowed 0.125)" % (n, worstA, worstB))
# (B), (C) for Theorem A: sum_r 2^{-(p-1)r} #N_r <= C_p (1+I)
for p in (1.3, 2.0, 4.0):
    m = 0
    for _ in range(300):
        Phi, x = make_phi(); y = np.linspace(0, 70, 70001)[1:]; t = 2.0 ** y; ph = Phi(t)
        g = np.where(np.isinf(ph), 0, t / np.maximum(ph, 1e-300)); I = (np.minimum(g, 1) ** (p - 1)).sum() * (y[1] - y[0]) * math.log(2)
        S = 0
        gn = {nn: (lambda q: math.inf if q == 0 else 2.0 ** nn / q)(float(Phi(2.0 ** nn))) for nn in range(-400, 60)}
        for r in range(0, 200):
            S += 2.0 ** (-(p - 1) * r) * sum(1 for nn in range(max(-r - 5, -400), 60) if gn[nn] >= 2.0 ** (-r - 7))
        m = max(m, S / (1 + I))
    print("p=%.1f: max of sum_r 2^{-(p-1)r}#N_r/(1+I) = %.1f (bounded by C_p)" % (p, m))
