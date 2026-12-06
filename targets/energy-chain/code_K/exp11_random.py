"""Exp 11: random initial data (Bernoulli(p) 0/1, uniform, block-random) on N sites, long times, various forcings.
Records sup over time windows (to detect growth with t) and over the whole run.  sup measured on j < N-300."""
import numpy as np, time, sys
import numba as nb
from core import rhs, forcing_at


@nb.njit(cache=True)
def run_windows(u0, fv, fdt, T, dt, bc, jmeas, tw):
    u = u0.copy(); N = u.shape[0]
    k1 = np.empty(N); k2 = np.empty(N); k3 = np.empty(N); k4 = np.empty(N); tmp = np.empty(N)
    nsteps = int(np.ceil(T / dt)); t = 0.0
    W = tw.shape[0]
    wmax = np.zeros(W)
    for s in range(nsteps):
        fa = forcing_at(t + 1e-12, fv, fdt)
        rhs(u, fa, k1, bc)
        for j in range(N): tmp[j] = u[j] + 0.5 * dt * k1[j]
        rhs(tmp, fa, k2, bc)
        for j in range(N): tmp[j] = u[j] + 0.5 * dt * k2[j]
        rhs(tmp, fa, k3, bc)
        for j in range(N): tmp[j] = u[j] + dt * k3[j]
        rhs(tmp, fa, k4, bc)
        for j in range(N):
            u[j] += dt / 6.0 * (k1[j] + 2.0 * k2[j] + 2.0 * k3[j] + k4[j])
        t += dt
        m = 0.0
        for j in range(jmeas):
            if u[j] > m: m = u[j]
        w = 0
        while w < W - 1 and t > tw[w + 1]:
            w += 1
        if m > wmax[w]: wmax[w] = m
    return wmax


@nb.njit(cache=True, parallel=True)
def batch(U0, FV, fdt, T, dt, bc, jmeas, tw):
    B = U0.shape[0]
    out = np.zeros((B, tw.shape[0]))
    for b in nb.prange(B):
        out[b] = run_windows(U0[b], FV[b], fdt, T, dt, bc, jmeas, tw)
    return out


if __name__ == "__main__":
    rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 0)
    N, T, dt = 3000, 400.0, 0.02
    tw = np.array([0.0, 10.0, 50.0, 100.0, 200.0, 300.0])
    jmeas = N - 300
    fdt = 0.5
    K = int(T / fdt) + 1
    U0 = []; FV = []; names = []
    for p in [0.1, 0.3, 0.5, 0.7, 0.9]:
        for fk in ["one", "zero", "tele"]:
            U0.append((rng.random(N) < p).astype(float)); names.append(f"bern p={p} f={fk}")
            FV.append(np.ones(K) if fk == "one" else (np.zeros(K) if fk == "zero" else (rng.random(K) < 0.5).astype(float)))
    for fk in ["one", "tele"]:
        U0.append(rng.random(N)); names.append(f"unif f={fk}")
        FV.append(np.ones(K) if fk == "one" else (rng.random(K) < 0.5).astype(float))
        # random blocks of ones/zeros with geometric lengths
        u = np.zeros(N); j = 0; v = 1.0
        while j < N:
            l = rng.geometric(0.1); u[j:j + l] = v; v = 1.0 - v; j += l
        U0.append(u); names.append(f"blocks(mean10) f={fk}")
        FV.append(np.ones(K) if fk == "one" else (rng.random(K) < 0.5).astype(float))
        u = np.zeros(N); j = 0; v = 1.0
        while j < N:
            l = rng.geometric(0.4); u[j:j + l] = v; v = 1.0 - v; j += l
        U0.append(u); names.append(f"blocks(mean2.5) f={fk}")
        FV.append(np.ones(K) if fk == "one" else (rng.random(K) < 0.5).astype(float))
    U0 = np.array(U0); FV = np.array(FV)
    t0 = time.time()
    out = batch(U0, FV, fdt, T, dt, 1, jmeas, tw)
    print(f"done in {time.time()-t0:.0f}s; windows {tw.tolist()}")
    for nm, row in zip(names, out):
        print(f"  {nm:>26}: " + " ".join(f"{x:.4f}" for x in row) + f"   overall {row.max():.4f}")
