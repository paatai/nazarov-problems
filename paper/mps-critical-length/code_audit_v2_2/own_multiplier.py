# Curated by Paata Ivanisvili
# Own test (evidence only) of the multiplier in the proof of the theorem on residues in an arc:
# V(y) = sum_m w_m/(y+2D+m) * sum_m w_m/(y+5D+m), w_m = 1-|m|/D, D = 2^k.
# Claims: (D/(y+6D))^2 <= V <= (D/(y+D))^2 for y >= 0; |V| <= C (D/(D+|y|))^2 (1+1/dist(y,Z)) for y < 0.
import numpy as np
rng = np.random.default_rng(5)
worst = 0
for k in range(0, 13):
    D = 2**k; m = np.arange(-D+1, D); w = 1-np.abs(m)/D
    def V(y):
        out = np.empty(len(y))
        for s in range(0, len(y), 500):
            z = y[s:s+500, None]; out[s:s+500] = (w/(z+2*D+m)).sum(1)*(w/(z+5*D+m)).sum(1)
        return out
    y = np.concatenate([[0.0], rng.uniform(0, 12*D, 1500), 10**rng.uniform(-3, 3, 500)*D]); v = V(y)
    ok = np.all(v >= (D/(y+6*D))**2*(1-1e-12)) and np.all(v <= (D/(y+D))**2*(1+1e-12))
    n = rng.integers(0, 9*D+2, 2500); t = np.concatenate([rng.uniform(-.5, .5, 1500), 10**rng.uniform(-6, -.4, 1000)*rng.choice([-1, 1], 1000)])
    y = -n+t; y = y[(y < 0)]; d = np.abs(y-np.round(y)); y = y[d > 1e-7]; d = d[d > 1e-7]
    y = np.concatenate([y, -10**rng.uniform(1, 3, 500)*D-0.5]); d = np.abs(y-np.round(y)); y = y[d > 1e-7]; d = d[d > 1e-7]
    c = np.max(np.abs(V(y))*((D+np.abs(y))/D)**2/(1+1/d)); worst = max(worst, c)
    print('k=%2d  bounds for y>=0 hold: %s   constant for y<0: %.2f' % (k, ok, c))
print('largest constant for y<0: %.2f' % worst)
