"""E5: how large does Psi(t) = sup_{i<=j}[sum_{k=i}^j u_k(u_k-1) - u_{j+1}/2] get along solutions?
Exhaustive binary data of length L (then zeros), f = 1 and f = 0, horizon T; also the record data of killer.md.
Reports max_t Psi, max_t S (pure excess, base 1) and max u.  Closure u_N := u_{N-1}; N chosen so that
nothing reaches the end (speed <= 3)."""
import numpy as np
from numba import njit, prange
from coreB import rk4_step, kadane
from e2_psi_check import psi_max


@njit(cache=True)
def run_max(u0, s, dt, ns, nmax, every):
    N = u0.shape[0]
    u = u0.copy()
    k1 = np.empty(N); k2 = np.empty(N); k3 = np.empty(N); k4 = np.empty(N); tmp = np.empty(N)
    mP = -1e300; mS = -1e300; mu = 0.0; tP = 0.0
    for n in range(ns + 1):
        if n % every == 0:
            P, i, j = psi_max(u, s, nmax)
            S, a, b = kadane(u, nmax, 1.0)
            if P > mP:
                mP = P; tP = n * dt
            if S > mS:
                mS = S
            m = u[:nmax].max()
            if m > mu:
                mu = m
        if n < ns:
            rk4_step(u, s, dt, k1, k2, k3, k4, tmp)
    return mP, mS, mu, tP


@njit(parallel=True, cache=True)
def sweep(L, s, dt, ns, N, every):
    M = 1 << L
    res = np.zeros((M, 4))
    for c in prange(M):
        u0 = np.zeros(N)
        for b in range(L):
            if (c >> b) & 1:
                u0[b] = 1.0
        a, b2, d, e = run_max(u0, s, dt, ns, N - 20, every)
        res[c, 0] = a; res[c, 1] = b2; res[c, 2] = d; res[c, 3] = e
    return res


if __name__ == "__main__":
    L, T, dt, N = 14, 30.0, 0.005, 140
    ns = int(T / dt)
    for f in [1.0, 0.0]:
        res = sweep(L, np.sqrt(f), dt, ns, N, 4)
        o = np.argsort(-res[:, 0])
        print("f=%.0f, all 2^%d binary data, T=%.0f:  max Psi = %.5f   max S = %.5f   max u = %.5f" %
              (f, L, T, res[:, 0].max(), res[:, 1].max(), res[:, 2].max()))
        for c in o[:3]:
            pat = "".join("1" if (c >> b) & 1 else "0" for b in range(L))
            print("   top Psi pattern %s : Psi %.5f (t=%.2f)  S %.5f  max u %.5f" % (pat, res[c, 0], res[c, 3], res[c, 1], res[c, 2]))
    rec = np.concatenate([[1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0.4119, 0.0001, 0.9784, 0, 0.9999, 0.0659, 0.9965,
                           0.0785, 0.9607, 0.189], np.zeros(180)])
    a, b, d, e = run_max(rec, 1.0, 0.002, int(40 / 0.002), len(rec) - 20, 2)
    print("record data (killer.md), f=1, T=40: max Psi %.5f (t=%.2f)  max S %.5f  max u %.5f" % (a, e, b, d))
    rng = np.random.default_rng(1)
    worst = -1
    for r in range(200):
        u0 = np.concatenate([rng.random(40) ** rng.choice([0.3, 1.0, 3.0]), np.zeros(160)])
        a, b, d, e = run_max(u0, 1.0, 0.005, int(40 / 0.005), len(u0) - 20, 4)
        worst = max(worst, a)
    print("200 random [0,1] data (len 40), f=1, T=40: max Psi %.5f" % worst)
