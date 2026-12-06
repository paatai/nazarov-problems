"""Exp 08: fix a prefix of 0/1 data and enumerate the next L bits (zero beyond), constant forcing f.
Usage: python3 exp08_prefix.py PREFIX L f T"""
import sys, time
import numpy as np
import numba as nb
from core import rk4_run

prefix = sys.argv[1]; L = int(sys.argv[2]); fval = float(sys.argv[3]); T = float(sys.argv[4])
dt = 0.02
P = len(prefix)
pre = np.array([float(c) for c in prefix])
N = int(P + L + 3.2 * T + 60)


@nb.njit(cache=True, parallel=True)
def scan(pre, L, N, fval, T, dt, start, count):
    out = np.zeros(count)
    fv = np.array([fval])
    P = pre.shape[0]
    for i in nb.prange(count):
        m = start + i
        u0 = np.zeros(N)
        u0[:P] = pre
        for j in range(L):
            if (m >> j) & 1:
                u0[P + j] = 1.0
        u, s, js, ts, mw = rk4_run(u0, fv, 1.0, T, dt, 1, -1, -1)
        out[i] = s
    return out


t0 = time.time()
total = 1 << L
allres = np.zeros(total)
chunk = 1 << 14
for st in range(0, total, chunk):
    c = min(chunk, total - st)
    allres[st:st + c] = scan(pre, L, N, fval, T, dt, st, c)
order = np.argsort(-allres)
print(f"prefix={prefix} L={L} f={fval} T={T}: {total} in {time.time()-t0:.0f}s")
for m in order[:10]:
    bits = prefix + ''.join('1' if (m >> j) & 1 else '0' for j in range(L))
    u0 = np.zeros(N); u0[:len(bits)] = [float(c) for c in bits]
    u, s, js, ts, mw = rk4_run(u0, np.array([fval]), 1.0, T, 0.005, 1, -1, -1)
    print(f"  {bits}  sup={allres[m]:.6f} (dt=.005: {s:.6f}) at j={js} t={ts:.3f}")
