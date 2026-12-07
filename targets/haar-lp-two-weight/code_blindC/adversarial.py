"""Hill-climbing search trying to violate the explicit inequalities (ratios must stay <= 1)."""
import sys
import numpy as np
from constants import all_constants, bounds

seed = int(sys.argv[1]) if len(sys.argv) > 1 else 0
target = sys.argv[2] if len(sys.argv) > 2 else "CLT"
p = float(sys.argv[3]) if len(sys.argv) > 3 else 3.0
N = int(sys.argv[4]) if len(sys.argv) > 4 else 6
rng = np.random.default_rng(seed)


def ratio(x):
    v, w = np.exp(x[: 2 ** N]), np.exp(x[2 ** N:])
    res = all_constants(v, w, p)
    bd = bounds(res)
    return {
        "CLT": res["CLT"] / bd["CLT_bound"],
        "K": res["K"] / bd["K_bound_full"],
        "CM": res["CM"] / bd["CM_bound"],
        # homogeneous comparison (evidence that C_LT is controlled; not a proof ingredient)
        "HOM": res["CLT"] / (res["C1"] ** (2 / (p - 2)) + res["C3"] ** ((p - 1) * 2 / (p - 2))
                             + res["C5"] ** ((p - 1) * 2 / (p - 2))),
    }[target]


best_overall = 0.0
for restart in range(6):
    x = rng.normal(0, 2.0, 2 ** (N + 1))
    f = ratio(x)
    step = 1.0
    for it in range(1500):
        y = x.copy()
        k = rng.integers(1, 6)
        idx = rng.choice(len(x), size=k, replace=False)
        y[idx] += rng.normal(0, step, k)
        if rng.random() < 0.1:  # block move on a dyadic sub-interval
            d = rng.integers(0, N)
            j = rng.integers(0, 2 ** d)
            L = 2 ** (N - d)
            off = rng.integers(0, 2) * 2 ** N
            y[off + j * L: off + (j + 1) * L] += rng.normal(0, step)
        g = ratio(y)
        if g >= f:
            x, f = y, g
        if it % 300 == 299:
            step *= 0.7
    best_overall = max(best_overall, f)
    print(f"restart {restart}: best ratio {target} = {f:.5g}")
print(f"OVERALL best {target} ratio (p={p}, N={N}) = {best_overall:.5g}")
