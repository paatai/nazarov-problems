"""Clean, reproducible record values with f == 1 exactly (DOP853, rtol 1e-12, dense-output maximization)."""
import numpy as np
from exp16_profiles import run, site_max

records = {
    "continuous record (f==1)": [1.0, 0.0, 1.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.4119, 0.0001, 0.9784,
                                 0.0, 0.9999, 0.0659, 0.9965, 0.0785, 0.9607, 0.189],
    "binary 10100000000010101010": [float(c) for c in "10100000000010101010"],
    "binary 101000000000 (period 12, 4 periods)": [float(c) for c in "101000000000" * 4],
    "binary 101": [1.0, 0.0, 1.0],
    "zero data (steady front, sup approached as j->inf)": [],
}
for name, data in records.items():
    N = 140 if data else 260
    T = 12.0 if data else 100.0
    sols = run(data, [(1e9, 1.0)], T, N)
    best = (-1,)
    for j in range(0, N - 40):
        m, t_, sol = site_max(sols, j)
        if m > best[0]: best = (m, j, t_)
    print(f"{name}: sup = {best[0]:.10f} at j={best[1]}, t={best[2]:.5f}", flush=True)
