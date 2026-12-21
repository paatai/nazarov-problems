"""Sanity checks of the samplers and counters in nodal_tools.py (evidence only)."""
import json
import numpy as np
from nodal_tools import KostlanS2, BFTorus, count_components_sphere_latlong, count_inner_domains_box

rng = np.random.default_rng(20261221)
out = {}

# Kostlan on S^2: pointwise variance 1, covariance (u.v)^n along a meridian.
n = 30
ks = KostlanS2(n, 120, 240)
f, fn, fs = ks.sample(rng, 400)
out['kostlan_var_mean_abs_dev'] = float(np.abs(f.var(axis=0) - 1).mean())
d = 3  # rows apart along a meridian
ang = d * np.pi / 120
emp = float((f[:, 50, 7] * f[:, 50 + d, 7]).mean())
out['kostlan_cov_check'] = {'empirical': emp, 'exact': float(np.cos(ang) ** n)}

# Small degrees: n=1 gives one great circle; n odd gives N odd (N_self = 1 and N = 2N_RP - 1).
res = {}
for n in (1, 2, 3, 4, 5):
    ks = KostlanS2(n, 200, 400)
    f, fn, fs = ks.sample(rng, 200)
    counts = [count_components_sphere_latlong(f[b], fn[b], fs[b]) for b in range(f.shape[0])]
    res[n] = {'values': sorted(set(counts)), 'mean': float(np.mean(counts))}
out['small_degree_counts'] = res

# BF torus: lattice covariance.
bf = BFTorus(20.0, 0.1)
out['bf_min_eigenvalue'] = float(bf.min_lam)
acc0 = acc1 = 0.0
for _ in range(50):
    g = bf.sample(rng)
    acc0 += (g * g).mean()
    acc1 += (g * np.roll(g, -10, axis=1)).mean()
out['bf_cov_check'] = {'var': acc0 / 50, 'cov_at_1': acc1 / 50, 'exact_cov_at_1': float(np.exp(-0.5))}

# Box counter on a deterministic example: cos x cos y on [0.3, 4pi-0.3]^2 has
# closed nodal curves? No: its zero set is a grid of lines, all touching the boundary -> 0.
# Sum of two radial bumps: exp(-|x-a|^2) + exp(-|x-b|^2) - 0.5 with a,b far apart: 2 ovals.
x = np.linspace(-6, 6, 241)
X, Y = np.meshgrid(x, x)
g = np.exp(-((X - 2) ** 2 + Y ** 2)) + np.exp(-((X + 2) ** 2 + Y ** 2)) - 0.5
out['box_two_ovals'] = int(count_inner_domains_box(g))
g = np.exp(-(X ** 2 + Y ** 2) / 4) - 0.5 - 0.6 * np.exp(-(X ** 2 + Y ** 2) * 2)
out['box_annulus_two_curves'] = int(count_inner_domains_box(g))

print(json.dumps(out, indent=1))
with open('sanity_tests.json', 'w') as fh:
    json.dump(out, fh, indent=1)
