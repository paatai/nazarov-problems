"""Refinement check for full_1d_test: worst margin per kappa class, at two grid sizes (margin should scale like 1/N in
equality cases and stay positive otherwise)."""
import numpy as np
import full_1d_test as F

for N in [20000, 160000]:
    rng = np.random.default_rng(7)
    res = {}
    for k_class in ["k<1", "k=1"]:
        res[k_class] = np.inf
    # re-run the same random stream; record per-class minima
    worst_all, _ = None, None
    rng = np.random.default_rng(7)
    orig_choice = rng.choice
    mins = {"k<1": np.inf, "k=1": np.inf}
    for tr in range(400):
        w, case = F.run(rng, trials=1, N=N)
        if case is None:
            continue
        cls = "k=1" if case[0] == 1.0 else "k<1"
        mins[cls] = min(mins[cls], w)
    print(f"N={N}: min margin kappa<1: {mins['k<1']:.3e};  kappa=1: {mins['k=1']:.3e};  cell mass ~ {1/N:.1e}")
