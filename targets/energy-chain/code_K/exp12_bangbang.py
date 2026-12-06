"""Exp 12: periodic bang-bang forcing f(t) = 1 on [k tau, k tau + d tau), 0 otherwise; zero data or all-ones data.
Resonance test: sup over [0,T] and over late window [T/2, T]."""
import numpy as np, time
import numba as nb
from exp11_random import run_windows


@nb.njit(cache=True, parallel=True)
def batch(U0, FV, FDT, T, dt, bc, jmeas, tw):
    B = U0.shape[0]
    out = np.zeros((B, tw.shape[0]))
    for b in nb.prange(B):
        out[b] = run_windows(U0[b], FV[b], FDT[b], T, dt, bc, jmeas, tw)
    return out


T, dt = 200.0, 0.01
N = int(3.2 * T + 100)
tw = np.array([0.0, T / 2])
taus = [0.05, 0.1, 0.2, 0.3, 0.5, 0.7, 1.0, 1.5, 2.0, 3.0, 4.0, 6.0, 8.0, 12.0, 20.0, 40.0]
ds = [0.1, 0.25, 0.5, 0.75, 0.9]
for data in ["zero", "ones"]:
    U0 = []; FV = []; FDT = []; meta = []
    for tau in taus:
        for d in ds:
            sub = 20  # resolution of the forcing within a period
            fdt = tau / sub
            K = int(T / fdt) + 2
            ph = (np.arange(K) % sub) < round(d * sub)
            FV.append(ph.astype(float)); FDT.append(fdt); meta.append((tau, d))
            U0.append(np.zeros(N) if data == "zero" else np.ones(N))
    Kmax = max(len(f) for f in FV)
    FVa = np.zeros((len(FV), Kmax))
    for i, f in enumerate(FV):
        FVa[i, :len(f)] = f
        FVa[i, len(f):] = f[-1]
    t0 = time.time()
    # dt must divide the forcing pieces: use dt = fdt / m
    out = np.zeros((len(FV), 2))
    for i in range(len(FV)):
        m = max(1, int(np.ceil(FDT[i] / dt)))
        out[i] = batch(np.array([U0[i]]), np.array([FVa[i]]), np.array([FDT[i]]), T, FDT[i] / m, 1,
                       N - 100 if data == "ones" else N, tw)[0]
    k = np.argsort(-out.max(axis=1))
    print(f"data={data}: ({time.time()-t0:.0f}s) top 8 (tau, duty): sup[0,T/2], sup[T/2,T]")
    for i in k[:8]:
        print(f"   tau={meta[i][0]:6.2f} d={meta[i][1]:.2f}: {out[i,0]:.5f} {out[i,1]:.5f}")
