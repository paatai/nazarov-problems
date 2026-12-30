# Curated by Paata Ivanisvili
# Test 2: adversarial maximisation of R = sup_c m(c)/(L c^{1/N}) (must be <= 4) by a simple evolution strategy.
# (a) Theorem P, h=1, |I|=L, unknowns: zeros r_k e^{i phi_k};  (b) Theorem P', |I|=1, unknowns: h_k in (0,hmax], zeros.
import numpy as np
rng = np.random.default_rng(7)
def R_val(phi, r, h, L, N, n=6000, k0=40):
    t = (np.arange(n) + 0.5) * (L / n)
    s = np.sin((h[None, :] * t[:, None] - phi[None, :]) / 2.0)
    v = 0.5 * np.log((1 - r) ** 2 + 4 * r * s * s + 1e-300).sum(axis=1)
    v = np.sort(v - v.max()); j = np.arange(1, n + 1)
    return np.exp(np.max(np.log((j[k0:] - .5) / n) - v[k0:] / N))
def es(f, x0, sig, it=400):
    x, fx = x0, f(x0)
    for i in range(it):
        y = x + sig * rng.standard_normal(x.size) * (rng.random(x.size) < .7); fy = f(y)
        if fy > fx: x, fx, sig = y, fy, sig * 1.3
        else: sig = max(sig * .93, 1e-5)
    return x, fx
print("(a) Theorem P: best R found (bound 4)")
Ls = [0.05, 1, 2, 2.0944, 3, 4.5, 6.2832, 6.35, 6.8, 9, 12.7, 19]
print("L       " + " ".join(f"N={N:<5d}" for N in (1, 2, 3, 4, 6)))
for L in Ls:
    row = []
    for N in (1, 2, 3, 4, 6):
        best = 0
        for st in range(10):
            c, w = L * rng.random(), L * 10 ** rng.uniform(-1.5, 0)
            x0 = np.concatenate([c + w * (rng.random(N) - .5), np.zeros(N)])
            f = lambda x: R_val(x[:N], np.exp(x[N:]) if st % 3 == 0 else np.ones(N), np.ones(N), L, N)
            best = max(best, es(f, x0, .1 * w)[1])
        row.append(best)
    print(f"{L:7.4f} " + " ".join(f"{x:7.4f}" for x in row), flush=True)
print("(b) Theorem P', |I| = 1: best R found (bound 4)")
for hmax in (2.0, 2 * np.pi / 3, 4.0, 2 * np.pi):
    row = []
    for N in (1, 2, 3, 4, 6):
        best = 0
        for st in range(10):
            h0 = hmax * rng.random(N); c, w = rng.random(), 10 ** rng.uniform(-1.5, 0)
            x0 = np.concatenate([c + w * (rng.random(N) - .5), rng.normal(0, 1, N)])
            def f(x):
                h = hmax / (1 + np.exp(-x[N:])); return R_val(h * x[:N], np.ones(N), h, 1.0, N)
            best = max(best, es(f, x0, .1 * w)[1])
        row.append(best)
    print(f"hmax={hmax:6.4f} " + " ".join(f"{x:7.4f}" for x in row), flush=True)
print("reference 4*2^(-1/N):", [round(4 * 2 ** (-1 / N), 4) for N in (1, 2, 3, 4, 6)])
