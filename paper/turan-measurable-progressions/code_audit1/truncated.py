# Curated by Paata Ivanisvili
# Paper audit 1. Question (TA): let x_1..x_N in [0,1), F(t) = prod_k min(1, |t-x_k|/(1-x_k)) on [0,1]. Is |{F <= s}| <= 2/(1+T_N^{-1}(1/s))?
# If yes, the bound of Remez T_N(2r-1) holds for all sums of Theorem 1.1 with |I| <= 2 pi/h and all products of Theorem 1.2(b).
import numpy as np
rng = np.random.default_rng(2)
G = 200001
t = (np.arange(G) + 0.5) / G
S = np.exp(-np.linspace(0.01, 9, 120))


def Tinv(N, y):
    return np.cosh(np.arccosh(y) / N)


def q(x, N, tt=t, ss=S, mincells=300):
    F = np.ones_like(tt)
    for a in x:
        F *= np.minimum(1, np.abs(tt - a) / (1 - a))
    F = np.sort(F); m = np.searchsorted(F, ss, side='right') / len(tt)
    k = m > mincells / len(tt)
    if not k.any():
        return 0.0, 0.0, 0.0
    v = m[k] * (1 + Tinv(N, 1 / ss[k])) / 2
    i = int(np.argmax(v)); return v[i], ss[k][i], m[k][i]


t2 = t[::20]
for N in (1, 2, 3, 4, 5):
    best = (0,)
    for run in range(40):
        x = np.sort(rng.random(N)) * rng.choice([0.2, 0.6, 0.999]); c = q(x, N, t2, S, 60)[0]; sc = 0.2
        for _ in range(400):
            y = np.clip(x + sc * rng.normal(size=N) * (rng.random(N) < 0.7), 0, 0.9995); v = q(y, N, t2, S, 60)[0]
            if v > c:
                c, x = v, y
            else:
                sc = max(sc * 0.98, 1e-3)
        v = q(x, N)
        if v[0] > best[0]:
            best = v + (np.round(np.sort(x), 4),)
    # the Chebyshev configuration for comparison
    print('N=%d: largest quotient %.5f at s=%.3f, measure %.3f, zeros %s' % (N, *best), flush=True)
