"""Two-term sums h = c1 + c2 e^{i s t} with exact zeros (evidence only): ratio sup_I|h'/h - Q_h'/Q_h| / (13.6 + 3.81 s)."""
import numpy as np


def ratio(c1, c2, s, nt=20001):
    w = -c1 / c2
    base = np.angle(w) / s - 1j * np.log(abs(w)) / s
    kmax = int(s) + 5
    ks = np.arange(-kmax, kmax + 1)
    z = base + 2 * np.pi * ks / s
    near = z[np.abs(z.real - 0.5) <= 1]
    t = np.linspace(0, 1, nt) + 1e-9 * np.pi
    e = np.exp(1j * s * t)
    val = 1j * s * c2 * e / (c1 + c2 * e) - (1 / np.subtract.outer(t, near)).sum(axis=1)
    return np.max(np.abs(val)) / (13.6 + 3.81 * s)


rng = np.random.default_rng(5)
worst = (0, None)
for s in [10, 30, 100, 300, 1000, 2000]:
    best_s = 0
    for L in np.linspace(-40, 40, 81):          # log|c2/c1|
        for ph in (0.0, 1.0, 2.0):
            r = ratio(1.0, np.exp(L + 1j * ph), s)
            best_s = max(best_s, r)
            if r > worst[0]:
                worst = (r, (s, L, ph))
    print(f"sigma={s:5d}: max ratio over log|c2/c1| in [-40,40] = {best_s:.4f}", flush=True)
print("overall worst", worst)
