# Curated by Paata Ivanisvili
"""Second part of the attempts to refute (3): large imaginary parts, growth in N on long intervals, adversarial search for small N (floating point)."""
import numpy as np
from scipy.optimize import minimize
from basis import Space, panels
from test_refute import run
rng = np.random.default_rng(5); import warnings; warnings.filterwarnings('error')
for a in (10., 100., 1000.): run("random, |Re|<100, |Im|<%g, T=1" % a, list(rng.uniform(-100, 100, 40) + 1j * rng.uniform(-a, a, 40)), 1.0, int(80 + a / 5), 1e-6, sort=True)
for a in (300., 1000., 3000.): run("random, |Re|<%g, |Im|<%g, T=1" % (a, a), list(rng.uniform(-a, a, 60) + 1j * rng.uniform(-a, a, 60)), 1.0, int(80 + a / 3), 1e-7, sort=True)
run("lacunary i*2^j, j=0..19, T=1", [1j * 2.0 ** j for j in range(20)], 1.0, 60, 1e-8); run("lacunary +-i*2^j, j=0..15, T=1", [s * 1j * 2.0 ** j for j in range(16) for s in (1, -1)], 1.0, 60, 1e-7)
run("20 frequencies +-1000i, multiplicity 10 each", [1000j] * 10 + [-1000j] * 10, 1.0, 100, 1e-6); run("one of each: 0 (x20), 300i (x10), -300i (x10)", [0j] * 20 + [300j] * 10 + [-300j] * 10, 1.0, 100, 1e-6)
print("growth in N, zeta = i/2 with multiplicity N, T=6N:")
for N in (40, 80, 160): run("   ", [.5j] * N, 6.0 * N, 2 * N + 20, .01)
print("adversarial search: maximum over Z of the mean of S over eta, T=1")
def val(v):
    n = len(v) // 2; Z = [complex(np.clip(v[2 * i], -80, 80), np.clip(v[2 * i + 1], -300, 300)) for i in range(n)]
    try: m, ok = run("", Z, 1.0, 40, 1e-4, False)
    except Exception: return 0.0
    return -m if ok else 0.0
for n, tries in ((1, 12), (2, 40), (3, 40), (4, 40), (6, 30)):
    best = (0, None)
    for _ in range(tries):
        v = np.empty(2 * n); v[0::2] = rng.normal(size=n) * rng.choice([1, 5, 20]); v[1::2] = rng.choice([-1, 1], n) * np.exp(rng.uniform(0, 5.5, n)) * rng.choice([0, 1], n, p=[.2, .8]); f = val(v)
        if f < best[0]: best = (f, v)
    r = minimize(val, best[1], method='Nelder-Mead', options=dict(maxfev=220 if n < 6 else 150, xatol=1e-2, fatol=1e-4)); b = min(best[0], r.fun)
    print("   N=%d: largest value found %.3f at Z = %s" % (n, -b, [complex(round(r.x[2 * i], 2), round(r.x[2 * i + 1], 2)) for i in range(n)]), flush=True)
