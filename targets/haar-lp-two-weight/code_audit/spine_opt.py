"""Auditor: optimize spine weights to separate LT (M2), MQ (M1) from the copied list (evidence only).

Spine: J_k=[0,2^-k), rings R_k = J_k \\ J_{k+1} (k<N), bottom J_N.  Averages V_k=<v>_{J_k}, W_k=<w>_{J_k},
V_{k+1} = 2 V_k s_k, W_{k+1} = 2 W_k t_k with s_k, t_k in (0,1); ring values v_k = 2V_k - V_{k+1} > 0.
All constants are computed exactly (sup over J_m and over the constant pieces).
Objective: log of rho = X^{(p-2)/2} / K, X in {LT, MQ}, K = max(B1,B2,B3^{p-1},B4,B5^{p-1}) (or K3 = max(B1,B3^{p-1})).
"""
import numpy as np
from scipy.optimize import minimize


def spine_consts(s, t, p, V0=1.0, W0=1.0):
    N = len(s)
    pp = p / (p - 1)
    rp = p / (p - 2)
    V = np.empty(N + 1); W = np.empty(N + 1)
    V[0], W[0] = V0, W0
    for k in range(N):
        V[k + 1] = 2 * V[k] * s[k]
        W[k + 1] = 2 * W[k] * t[k]
    vr = 2 * V[:N] - V[1:]
    wr = 2 * W[:N] - W[1:]
    dv = V[1:] - vr
    dw = W[1:] - wr
    pq = np.abs(dv * dw) / (V[:N] * W[:N])
    a2, a3, a4, a5 = dw ** 2, dv ** 2, pq * W[:N], pq * V[:N]
    alt = 0.25 * dw ** 2 * V[:N] / W[:N]
    amq = V * W
    # pieces: ring k (k<N): length 2^-(k+1), values vr,wr, deepest chain index k; bottom: length 2^-N, deepest N-1
    ln = np.concatenate([2.0 ** -(np.arange(N) + 1), [2.0 ** -N]])
    pv = np.concatenate([vr, [V[N]]])
    pw = np.concatenate([wr, [W[N]]])
    deep = np.concatenate([np.arange(N), [N - 1]])
    own_mq = np.concatenate([vr * wr, [V[N] * W[N]]])
    # cumulative sums: S[m, piece] = sum_{j=m}^{deep(piece)} a_j
    def csum(a):
        c = np.concatenate([[0.0], np.cumsum(a)])  # c[i] = sum_{j<i} a_j
        M = np.arange(N)[:, None]
        D = deep[None, :]
        S = c[D + 1] - c[M]
        return np.where(D >= M, S, 0.0)
    S2, S3, S4, S5, SLT = csum(a2), csum(a3), csum(a4), csum(a5), csum(alt)
    # running max for MQ: max_{j=m..deep} amq_j, and own piece value
    MQ = np.zeros((N, N + 1))
    for m in range(N):
        run = np.maximum.accumulate(amq[m:N])  # max over j=m..k for k=m..N-1
        for idx in range(N + 1):
            d = deep[idx]
            if d >= m:
                MQ[m, idx] = max(run[d - m], own_mq[idx])
    vJ = V[:N] * 2.0 ** -np.arange(N)
    wJ = W[:N] * 2.0 ** -np.arange(N)
    mask = (deep[None, :] >= np.arange(N)[:, None])
    out = {}
    out["B1"] = max(np.max(V * W ** (p - 1)), np.max(pv * pw ** (p - 1)))
    out["B2"] = np.max((mask * S2 ** (p / 2) * pv * ln).sum(1) / wJ)
    out["B3"] = np.max((mask * S3 ** (pp / 2) * pw * ln).sum(1) / vJ)
    out["B4"] = np.max((mask * S4 ** p * pv * ln).sum(1) / wJ)
    out["B5"] = np.max((mask * S5 ** pp * pw * ln).sum(1) / vJ)
    out["LT"] = np.max((mask * SLT ** rp * pw * ln).sum(1) / vJ)
    mqJ = np.max((mask * MQ ** rp * pw * ln).sum(1) / vJ)
    out["MQ"] = max(mqJ, np.max((pv * pw ** (p - 1)) ** (2 / (p - 2))))
    K = max(out["B1"], out["B2"], out["B3"] ** (p - 1), out["B4"], out["B5"] ** (p - 1))
    K3 = max(out["B1"], out["B3"] ** (p - 1))
    out["rho_LT"] = out["LT"] ** ((p - 2) / 2) / K
    out["rho_MQ"] = out["MQ"] ** ((p - 2) / 2) / K
    out["rho3_LT"] = out["LT"] ** ((p - 2) / 2) / K3
    return out


def sig(x):
    return 1 / (1 + np.exp(-x))


def optimize(N, p, key, restarts=6, seed=0, maxiter=300):
    rng = np.random.default_rng(seed)
    best = (-np.inf, None)
    def f(x):
        s, t = sig(x[:N]), sig(x[N:])
        try:
            r = spine_consts(s, t, p)
            val = np.log(r[key])
        except FloatingPointError:
            return 1e6
        if not np.isfinite(val):
            return 1e6
        return -val
    for _ in range(restarts):
        x0 = rng.normal(0, 1.5, 2 * N)
        res = minimize(f, x0, method="L-BFGS-B", options={"maxiter": maxiter})
        res = minimize(f, res.x, method="Nelder-Mead", options={"maxiter": 4000, "xatol": 1e-6, "fatol": 1e-9})
        if -res.fun > best[0]:
            best = (-res.fun, res.x)
    return np.exp(best[0]), best[1]


if __name__ == "__main__":
    import sys
    np.seterr(all="ignore")
    p = float(sys.argv[1]) if len(sys.argv) > 1 else 3.0
    keys = sys.argv[2].split(",") if len(sys.argv) > 2 else ["rho_LT", "rho_MQ", "rho3_LT"]
    for key in keys:
        for N in (4, 8, 12, 16, 24):
            val, x = optimize(N, p, key)
            r = spine_consts(sig(x[:N]), sig(x[N:]), p)
            print(f"p={p} {key} N={N:3d} max={val:.4g}  B1={r['B1']:.3g} B2={r['B2']:.3g} B3={r['B3']:.3g} "
                  f"B4={r['B4']:.3g} B5={r['B5']:.3g} LT={r['LT']:.3g} MQ={r['MQ']:.3g}", flush=True)
