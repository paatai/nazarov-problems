"""c01: sanity check (level-1 front) and special case: non-decreasing data.
Question: if u_j(0) is non-decreasing in j and sqrt(f) <= u_0(0) (f const), is sup u <= sup u(0)?
"""
import numpy as np, sys
from coreC import run_sup

dt = 0.005
rng = np.random.default_rng(1)


def sup_run(u0, s, T, jmax=None):
    ns = int(round(T / dt))
    sv = np.full(ns, s)
    jm = len(u0) - 60 if jmax is None else jmax
    b, bj, bn, _ = run_sup(u0.copy(), sv, dt, jm)
    return b, bj, bn * dt

# sanity: front
N = 400
u0 = np.zeros(N)
print("front f=1 zero data:", sup_run(u0, 1.0, 60.0))

# non-decreasing data, f = 0 and f = u0(0)^2
T = 80.0
N = 600
worst = []
for trial in range(300):
    kind = trial % 4
    if kind == 0:   # random non-decreasing in [0,1]
        L = rng.integers(5, 80)
        inc = rng.random(L) ** 3
        prof = np.cumsum(inc); prof = prof / prof[-1] * rng.uniform(0.3, 1.0)
        u0 = np.full(N, prof[-1]); u0[:L] = prof
    elif kind == 1:  # step a -> b
        a, b = sorted(rng.random(2))
        L = rng.integers(1, 60)
        u0 = np.full(N, b); u0[:L] = a
    elif kind == 2:  # multi-step staircase
        k = rng.integers(2, 6)
        lv = np.sort(rng.random(k))
        u0 = np.full(N, lv[-1])
        pos = 0
        for m in range(k):
            w = rng.integers(1, 15)
            u0[pos:pos + w] = lv[m]; pos += w
    else:  # zeros then ramp
        L = rng.integers(0, 30); R = rng.integers(1, 30)
        u0 = np.full(N, 1.0); u0[:L] = 0.0
        u0[L:L + R] = np.linspace(0, 1, R + 2)[1:-1]
    for s in (0.0, None):
        ss = u0[0] if s is None else s
        b, bj, bt = sup_run(u0, ss, T)
        worst.append((b - max(u0.max(), ss), kind, ss, bj, bt))
worst.sort(reverse=True)
print("max excess of sup over max(data, sqrt f) [non-decreasing data]:")
for w in worst[:8]:
    print("  %.3e kind=%d s=%.3f j=%d t=%.2f" % w)
