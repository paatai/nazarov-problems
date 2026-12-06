"""Truncation check for data supported everywhere: same random data prefix, N in {3000, 3600}, bc in {0, 1};
sup over j < 2700 and over time windows."""
import numpy as np
from exp11_random import run_windows
rng = np.random.default_rng(5)
base = (rng.random(3600) < 0.5).astype(float)
tw = np.array([0.0, 10.0, 100.0, 200.0, 300.0])
for N in [3000, 3600]:
    for bc in [0, 1]:
        w = run_windows(base[:N].copy(), np.ones(1), 1.0, 400.0, 0.02, bc, 2700, tw)
        print(f"N={N} bc={bc}: window sups (j<2700) " + " ".join(f"{x:.8f}" for x in w))
