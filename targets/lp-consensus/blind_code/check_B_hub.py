"""Diagnostic for the p = 3 hub lemma in part (B): on runs whose first hub
update happens within the first 0.1 N steps (continuous time s_1 <= 0.1),
record the minimum hub value set by hub updates up to step S N, S = L^2/40,
and the value of the far end p_L at step S N."""
import math
import numpy as np
from numba import njit
from sim import lp_center


@njit(cache=True)
def hub_traj(n, m, L, p, seed, tsteps):
    np.random.seed(seed)
    N = n + 1 + L
    cap = 200000
    ev = np.zeros(cap)
    cnt = np.zeros(cap, np.int64)
    lab = np.zeros(n, np.int64)
    ev[0] = 0.0
    ev[1] = 1.0
    for i in range(n):
        lab[i] = 1 if i < m else 0
    cnt[1] = m
    cnt[0] = n - m
    hub = 0
    cur = 1
    lo = 0
    pv = np.zeros(L)
    vals = np.empty(cap)
    cn = np.empty(cap)
    first = -1
    ymin = 2.0
    for t in range(1, tsteps + 1):
        v = np.random.randint(N)
        if v == 0:
            k = 0
            for e in range(lo, cur + 1):
                if cnt[e] > 0:
                    vals[k] = ev[e]
                    cn[k] = cnt[e]
                    k += 1
            y = lp_center(vals, cn, k, pv[0], 1.0, p)
            cur += 1
            ev[cur] = y
            hub = cur
            if first < 0:
                first = t
            if y < ymin:
                ymin = y
        elif v <= n:
            i = v - 1
            cnt[lab[i]] -= 1
            lab[i] = hub
            cnt[hub] += 1
        else:
            j = v - n - 1
            left = pv[j - 1] if j >= 1 else ev[hub]
            if j == L - 1:
                pv[j] = left
            else:
                pv[j] = 0.5 * (left + pv[j + 1])
        while lo < cur and cnt[lo] == 0:
            lo += 1
    return first, ymin, pv[L - 1]


for n, L in [(8000, 16), (32000, 16), (32000, 24)]:
    m = math.ceil(n / 5)
    N = n + 1 + L
    S = L * L / 40.0
    tsteps = int(S * N)
    good = 0
    ymins = []
    ends = []
    runs = 300
    for r in range(runs):
        first, ymin, end = hub_traj(n, m, L, 3.0, 7000 + r, tsteps)
        ends.append(end)
        if 0 < first <= 0.1 * N:
            good += 1
            ymins.append(ymin)
    ymins = np.array(ymins)
    ends = np.array(ends)
    print(f"n={n} L={L} S={S:.1f}: P(s1<=0.1)~{good/runs:.3f} (theory 0.095); "
          f"min hub value on those runs: min={ymins.min():.4f} median={np.median(ymins):.4f}; "
          f"far end at S: max={ends.max():.2e}, frac>0.01={np.mean(ends>0.01):.3f}", flush=True)
