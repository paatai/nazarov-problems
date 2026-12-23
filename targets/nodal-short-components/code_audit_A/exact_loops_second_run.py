# Hostile audit A, second run of test 2 at eta = 1 and 1.5 with another seed and 400000 samples (made after the verdict was saved).
# Usage: python3 -u exact_loops_second_run.py 5 1000
import numpy as np, sys
from exact_loops import run
rng = np.random.default_rng(int(sys.argv[1]))
for eta in (1., 1.5): run(eta, 1.25, 12, int(sys.argv[2]), rng)
