"""Excess-energy functional  S(t) = sup_{i<=j} sum_{k=i}^j (u_k(t)^2 - beta^2)  (max subarray sum),
evaluated along trajectories; greedy adversarial search maximizing max_t S(t) (and reporting max u).
usage: python3 excess.py seed T L K beta
"""
import numpy as np, sys
from numba import njit
from chain import rhs


@njit(cache=True)
def kadane(u, beta2, nmax):
    cur = 0.0; m = 0.0
    for k in range(nmax):
        cur = cur + u[k] * u[k] - beta2
        if cur < 0: cur = 0.0
        if cur > m: m = cur
    return m


@njit(cache=True)
def run_S(u0, fvals, dt, beta2, nmax, every):
    N = u0.shape[0]
    u = u0.copy()
    k1 = np.empty(N); k2 = np.empty(N); k3 = np.empty(N); k4 = np.empty(N); tmp = np.empty(N)
    Smax = kadane(u, beta2, nmax); umax = u[:nmax].max()
    for n in range(fvals.shape[0]):
        s = np.sqrt(fvals[n])
        rhs(u, s, k1)
        for i in range(N): tmp[i] = u[i] + 0.5 * dt * k1[i]
        rhs(tmp, s, k2)
        for i in range(N): tmp[i] = u[i] + 0.5 * dt * k2[i]
        rhs(tmp, s, k3)
        for i in range(N): tmp[i] = u[i] + dt * k3[i]
        rhs(tmp, s, k4)
        for i in range(N): u[i] += dt / 6.0 * (k1[i] + 2 * k2[i] + 2 * k3[i] + k4[i])
        if n % every == 0:
            S = kadane(u, beta2, nmax)
            if S > Smax: Smax = S
            m = u[:nmax].max()
            if m > umax: umax = m
    return Smax, umax


if __name__ == "__main__":
    seed, T, L, K, beta = int(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), float(sys.argv[5])
    dt = 0.02; ns = int(T / dt); N = int(3.2 * T) + L + 60; nmax = N - 50
    blk = ns // K
    rng = np.random.default_rng(seed)

    def obj(x, fb):
        u0 = np.zeros(N); u0[:L] = x
        f = np.repeat(fb, blk); f = np.concatenate([f, np.full(ns - f.size, fb[-1])])
        return run_S(u0, f, dt, beta * beta, nmax, 5)

    best = -1
    for rep in range(30):
        x = rng.integers(0, 2, L).astype(float); fb = rng.integers(0, 2, K).astype(float)
        val, um = obj(x, fb)
        improved = True
        while improved:
            improved = False
            for i in rng.permutation(L + K):
                if i < L: x[i] = 1 - x[i]
                else: fb[i - L] = 1 - fb[i - L]
                v, umm = obj(x, fb)
                if v > val + 1e-9:
                    val, um = v, umm; improved = True
                else:
                    if i < L: x[i] = 1 - x[i]
                    else: fb[i - L] = 1 - fb[i - L]
        if val > best:
            best = val
            print(rep, "maxS=%.4f (max u=%.4f)" % (val, um), "x=", "".join(str(int(a)) for a in x),
                  "f=", "".join(str(int(a)) for a in fb), flush=True)
    print("best max S:", best)
