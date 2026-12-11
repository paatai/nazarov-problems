"""Random configurations with at least one heavy particle: where is the minimal gap ratio?"""
import numpy as np
from r3check import solve
rng = np.random.default_rng(7)
for beta in [0.2, 0.5, 0.8]:
    cnt = 0; cnt_med = 0; maxmed = 0.0; minall = 9
    for trial in range(150):
        n = int(rng.integers(3, 16))
        k = np.ones(n, int)
        for _ in range(int(rng.integers(1, 4))):
            k[rng.integers(n)] = rng.integers(2, 9)
        if k.max() == 1: continue
        c = k / k.sum()
        q, gam, muh, res = solve(c, beta)
        if res > 1e-9 or np.any(gam <= 0):
            print("nonconverged", beta, k.tolist(), res); continue
        ratio = gam / muh; cnt += 1
        s = int(np.argmin(ratio)); minall = min(minall, ratio.min())
        med = np.array([(k[i] == 1 and k[(i+1) % n] == 1) for i in range(n)])
        if med[s]:
            cnt_med += 1; print("MIN AT MEDIUM GAP", beta, k.tolist(), ratio.round(5).tolist())
        if med.any(): maxmed = max(maxmed, 0)  # placeholder
        if med.any() and ratio[med].min() < 1 - 1e-9:
            print("medium gap ratio < 1:", beta, k.tolist(), ratio[med].min())
    print(f"beta={beta}: {cnt} configs with a heavy particle; min ratio at medium gap in {cnt_med}; overall min ratio {minall:.4f}")
