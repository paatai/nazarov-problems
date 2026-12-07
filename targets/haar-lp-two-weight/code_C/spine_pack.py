"""Exact spine evaluator for the packing constant K_a and for C_MS (evidence for Remark 3 of constructor_C.md).

Spine: J_k = [0,2^-k), rings R_k = J_k \\ J_{k+1} (k < N), bottom J_N.  <v>_{J_k} = V_k, <w>_{J_k} = W_k with
V_{k+1} = 2 V_k s_k, W_{k+1} = 2 W_k t_k; v, w constant on each ring and on J_N.
Saturated spine C10: s_k = alpha/2, t_k = theta/2, theta = alpha^{-1/(p-1)}, V_0 = eta, W_0 = 1.
Candidates for Q*(J_m): the chain intervals J_k (k > m) and the rings R_k (k >= m); proper subintervals of a ring
or of J_N have the same Lambda as their parent, so they are never stopping intervals.
Constants B1..B5, LT: from code_audit/spine_opt.spine_consts (exact, sup over all J).
"""
import sys
import numpy as np

sys.path.insert(0, "/workspace/targets/haar-lp-two-weight/code_audit")
from spine_opt import spine_consts  # noqa: E402


def in_Qstar(mprev, lam):
    return np.ceil(np.log2(mprev)) < np.log2(lam)


def spine_pack(s, t, p, avals, V0=1.0, W0=1.0):
    N = len(s)
    pp = p / (p - 1)
    V = np.empty(N + 1); W = np.empty(N + 1)
    V[0], W[0] = V0, W0
    for k in range(N):
        V[k + 1] = 2 * V[k] * s[k]
        W[k + 1] = 2 * W[k] * t[k]
    vr = 2 * V[:N] - V[1:]
    wr = 2 * W[:N] - W[1:]
    LJ = V * W
    LR = vr * wr
    eJ = V * W ** (p - 1)
    eR = vr * wr ** (p - 1)
    vJ = V * 2.0 ** -np.arange(N + 1)
    vR = vr * 2.0 ** -(np.arange(N) + 1)
    Kbest = {a: 0.0 for a in avals}
    MSbest = 0.0
    for m in range(N):
        tot = {a: 0.0 for a in avals}
        run = LJ[m]
        for k in range(m, N):
            # ring R_k: parent J_k, ancestors J_m..J_k
            mk = max(run, LJ[k]) if k > m else LJ[m]
            if LR[k] > 0 and in_Qstar(mk, LR[k]):
                for a in avals:
                    tot[a] += eR[k] ** a * vR[k]
            # chain interval J_{k+1}: ancestors J_m..J_k
            run = max(run, LJ[k])
            if in_Qstar(run, LJ[k + 1]):
                for a in avals:
                    tot[a] += eJ[k + 1] ** a * vJ[k + 1]
        for a in avals:
            Kbest[a] = max(Kbest[a], tot[a] / vJ[m])
        # C_MS at J_m: rings k >= m and bottom
        Mx = np.maximum.accumulate(V[m:N + 1])  # max_{m<=j<=k} V_j for k = m..N
        ring_M = np.maximum(Mx[:N - m], vr[m:])
        integral = np.sum(ring_M ** pp * wr[m:] * 2.0 ** -(np.arange(m, N) + 1)) + Mx[-1] ** pp * W[N] * 2.0 ** -N
        MSbest = max(MSbest, integral / vJ[m])
    return Kbest, MSbest


if __name__ == "__main__":
    np.seterr(all="ignore")
    for p in (3.0, 4.0):
        a_lo, a_crit = 0.5 / (p - 1), 1 / (p - 1)
        avals = (a_lo, a_crit, 0.5 * (a_crit + 2 / (p - 2)))
        print(f"p={p}: saturated spine alpha=2(1-1e-9), eta -> 0, N = ceil(eta^(-1/(p-1)));  a in {[round(a, 4) for a in avals]}")
        alpha = 2 * (1 - 1e-9)
        theta = alpha ** (-1 / (p - 1))
        for eta in (2.0 ** -2, 2.0 ** -4, 2.0 ** -6, 2.0 ** -8, 2.0 ** -10, 2.0 ** -12):
            N = int(np.ceil(eta ** (-1 / (p - 1))))
            s = np.full(N, alpha / 2); t = np.full(N, theta / 2)
            c = spine_consts(s, t, p, V0=eta, W0=1.0)
            Kb, MS = spine_pack(s, t, p, avals, V0=eta, W0=1.0)
            Kn = max(c["B1"], c["B2"], c["B3"] ** (p - 1), c["B4"], c["B5"] ** (p - 1))
            print(f"  eta=2^{int(np.log2(eta)):4d} N={N:5d} B1={c['B1']:.3g} B2={c['B2']:.3g} B3={c['B3']:.3g} "
                  f"B4={c['B4']:.3g} B5={c['B5']:.3g} LT={c['LT']:.3g} C_MS={MS:.3g} K={Kn:.3g} | "
                  + " ".join(f"K_a/K^a[a={a:.3f}]={Kb[a] / Kn ** a:.3g}" for a in avals), flush=True)
