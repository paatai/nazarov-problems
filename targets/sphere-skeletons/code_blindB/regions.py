"""Which tiles of the 12-triangle tiling (mirror circles of h0) contain the critical points, c in the chamber."""
import numpy as np
from core import crit_w

def tile(w):
    j = int(np.floor((np.angle(w) % (2 * np.pi)) / (np.pi / 3)))
    return ('I' if abs(w) < 1 else 'O') + str(j)

rng = np.random.default_rng(7)
stats = {}
for trial in range(40000):
    # random point of the chamber 0<arg zc<pi/3, |c|<1 (uniform in (rho,theta,t) box, rejection)
    th = rng.uniform(0, np.pi / 3); rho = rng.uniform(0, 1); t = rng.uniform(0, 1)
    if rho * rho + t * t >= 1:
        continue
    zc = rho * np.exp(1j * th)
    cw = crit_w(zc, t)
    key = tuple(sorted((('max' if m < 1 else 'sad'), tile(w)) for (w, m) in cw))
    stats[key] = stats.get(key, 0) + 1
for k, v in sorted(stats.items(), key=lambda kv: -kv[1]):
    print(v, k)
