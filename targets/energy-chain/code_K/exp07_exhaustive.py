"""Exp 07: exhaustive search over 0/1 initial data on [0,L) (zero beyond) with constant forcing f.
Usage: python3 exp07_exhaustive.py L f T [dt]"""
import sys, time
import numpy as np
import numba as nb
from core import rk4_run

L = int(sys.argv[1]); fval = float(sys.argv[2]); T = float(sys.argv[3])
dt = float(sys.argv[4]) if len(sys.argv) > 4 else 0.02
N = int(L + 3.2 * T + 60)


@nb.njit(cache=True, parallel=True)
def scan(L, N, fval, T, dt, start, count):
    out = np.zeros(count)
    fv = np.array([fval])
    for i in nb.prange(count):
        m = start + i
        u0 = np.zeros(N)
        for j in range(L):
            if (m >> j) & 1:
                u0[j] = 1.0
        u, s, js, ts, mw = rk4_run(u0, fv, 1.0, T, dt, 1, -1, -1)
        out[i] = s
    return out


t0 = time.time()
total = 1 << L
chunk = 1 << 14
allres = np.zeros(total)
for st in range(0, total, chunk):
    c = min(chunk, total - st)
    allres[st:st + c] = scan(L, N, fval, T, dt, st, c)
order = np.argsort(-allres)
print(f"L={L} f={fval} T={T}: {total} patterns in {time.time()-t0:.0f}s")
for m in order[:12]:
    bits = ''.join('1' if (m >> j) & 1 else '0' for j in range(L))
    u0 = np.array([float(c) for c in bits] + [0.0] * (N - L))
    u, s, js, ts, mw = rk4_run(u0, np.array([fval]), 1.0, T, 0.005, 1, -1, -1)
    print(f"  {bits}  sup(dt={dt})={allres[m]:.6f}  sup(dt=0.005)={s:.6f} at j={js} t={ts:.3f}")
np.save(f"res07_L{L}_f{fval}.npy", allres.astype(np.float32))
