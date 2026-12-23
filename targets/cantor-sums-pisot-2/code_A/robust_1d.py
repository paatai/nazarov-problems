# Curated by Paata Ivanisvili
# Exploration only (floating point, no proof). Pair a = sqrt2-1 and b' = a^(42/23) ~ 0.2 (log 5/log(1+sqrt2) = 1.826049, 42/23 = 1.826087).
# With gamma = (1/a)^(1/23) the scales s_i = s0*gamma^i are permuted by the moves: a-move i -> i+23, b-move i -> i-42.
# For fixed s0 and margin eps we iterate J_i <- union over the 4 single moves M of M^{-1}( J_{i'} shrunk by eps ), starting with J_i = [0,1].
# The limit is the largest family of closed sets in which every point has a move landing at distance >= eps inside the family.
# If it is non-empty for eps larger than (row width + column width) of an aligned grid, the grid recurrence with single moves can work.
#   python3 robust_1d.py R i_low eps1,eps2,... s0idx/of
import sys, math
import numpy as np
import os
# default: a = sqrt2-1 = g^-23, b = g^-42; other pairs a = g^-SA, b = g^-SB through environment variables GAMMA, SA, SB (validation)
SA = int(os.environ.get("SA", 23)); SB = int(os.environ.get("SB", 42))
g = float(os.environ["GAMMA"]) if "GAMMA" in os.environ else (1 + math.sqrt(2))**(1/23)
A = g**-SA
B = g**-SB

def clean(iv):
    if len(iv) == 0: return np.zeros((0, 2))
    iv = iv[iv[:, 1] > iv[:, 0]]
    if len(iv) == 0: return np.zeros((0, 2))
    iv = iv[np.argsort(iv[:, 0])]
    e = np.maximum.accumulate(iv[:, 1])
    cut = np.nonzero(iv[1:, 0] > e[:-1])[0]
    s = np.concatenate([[0], cut + 1]); f = np.concatenate([cut, [len(iv) - 1]])
    return np.stack([iv[s, 0], e[f]], 1)

def run(R, ilow, eps, frac, itmax=4000):
    s = g**(ilow + frac + np.arange(R))
    J = [np.array([[0.0, 1.0]]) for _ in range(R)]
    last = None
    for it in range(itmax):
        E = [np.stack([j[:, 0] + eps, j[:, 1] - eps], 1) if len(j) else j for j in J]
        E = [e[e[:, 1] > e[:, 0]] if len(e) else e for e in E]
        N = []; ch = 0.0
        for i in range(R):
            parts = []
            if i + SA < R:
                e = E[i + SA]
                for u in (0.0, 1 - A):
                    parts.append((e * (A + s[i]) + u) / (1 + s[i]))
            if i - SB >= 0:
                e = E[i - SB]
                for w in (0.0, 1.0):
                    parts.append((e * (1 + B * s[i]) + (1 - B) * s[i] * w) / (1 + s[i]))
            U = clean(np.concatenate(parts)) if parts else np.zeros((0, 2))
            U[:, 0] = np.maximum(U[:, 0], 0); U[:, 1] = np.minimum(U[:, 1], 1)
            m0 = (J[i][:, 1] - J[i][:, 0]).sum(); m1 = (U[:, 1] - U[:, 0]).sum()
            ch = max(ch, abs(m0 - m1)); N.append(U)
        prev = J; J = N
        tot = sum((j[:, 1] - j[:, 0]).sum() for j in J)
        if tot == 0:
            i = max(range(R), key=lambda i: (prev[i][:, 1] - prev[i][:, 0]).max() if len(prev[i]) else 0)
            j = prev[i][np.argmax(prev[i][:, 1] - prev[i][:, 0])] if len(prev[i]) else (0, 0)
            print(f"   last survivor: s = {s[i]:.4f}, x in [{j[0]:.5f},{j[1]:.5f}]")
            return J, s, it + 1, tot
        if ch < 1e-13: return J, s, it + 1, tot
    return J, s, itmax, tot

if __name__ == "__main__":
    R = int(sys.argv[1]); ilow = int(sys.argv[2]); epss = [float(x) for x in sys.argv[3].split(",")]
    k, of = map(int, sys.argv[4].split("/"))
    for eps in epss:
        J, s, it, tot = run(R, ilow, eps, k / of)
        meas = [(j[:, 1] - j[:, 0]).sum() for j in J]
        comps = [len(j) for j in J]; longest = [(j[:, 1] - j[:, 0]).max() if len(j) else 0 for j in J]
        print(f"R {R} s in [{s[0]:.3f},{s[-1]:.3f}] s0idx {k}/{of} eps {eps:.1e}: iterations {it}, total measure {tot:.4f}, min row measure {min(meas):.4f}, "
              f"components per row {min(comps)}..{max(comps)}, longest min/max {min(longest):.4f}/{max(longest):.4f}", flush=True)
