# Curated by Paata Ivanisvili
# Test 12: Theorem Q directly, without the measure of the proof: products of N two-term factors on I=[0,1] with very different h_k
# (up to 80).  R = sup_c |{|p|<=c sup|p|}| / c^{1/N} must be <= 4 (all E at once).  Evolution strategy over zeros and h_k.
import numpy as np
rng = np.random.default_rng(77)
n = 5000; t = (np.arange(n)+.5)/n; j = np.arange(1, n+1); k0 = 40
def R_val(h, x):
    v = np.zeros(n)
    for a, b in zip(h, x): v += np.log(np.abs(np.sin(a*(t-b)/2))+1e-300)
    v = np.sort(v-v.max()); return np.exp(np.max(np.log((j[k0:]-.5)/n)-v[k0:]/len(h)))
def es(x0, dec, it=500, sig=.15):
    x, fx = x0, R_val(*dec(x0))
    for i in range(it):
        y = x+sig*rng.standard_normal(x.size)*(rng.random(x.size) < .6); fy = R_val(*dec(y))
        if fy > fx: x, fx, sig = y, fy, sig*1.3
        else: sig = max(sig*.94, 1e-5)
    return fx, dec(x)
rmax = 0
for _ in range(20000):
    N = rng.integers(1, 7); h = 10**rng.uniform(-1.5, 1.9, N); c, w = rng.random(), 10**rng.uniform(-2, 0)
    x = c+w*(rng.random(N)-.5) if rng.random() < .7 else rng.random(N); rmax = max(rmax, R_val(h, x))
print("random products: max R =", rmax)
for lo, hi in ((.05, 80), (2*np.pi, 80), (6, 7), (3, 12)):        # admissible range of the h_k
    for N in (1, 2, 3, 5):
        best = (0, None)
        for st in range(8):
            c, w = rng.choice([0., rng.random(), 1.]), 10**rng.uniform(-1.5, 0)
            dec = lambda y: (lo*(hi/lo)**(1/(1+np.exp(-y[:N]))), y[N:])
            r = es(np.concatenate([rng.normal(0, 2, N), c+w*(rng.random(N)-.5)]), dec); best = max(best, r, key=lambda q: q[0])
        print(f"h_k in [{lo:.2f},{hi:.2f}] N={N}: max R = {best[0]:.4f}  h = {np.round(best[1][0], 2)}", flush=True)
