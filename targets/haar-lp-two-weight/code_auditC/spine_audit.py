"""Threshold family of constructor C (Remark 3) and the spine scaling, with the generic evaluator ev.py
(leaf arrays, no spine-specific formulas).  Spine: J_k = [0, 2^-k), <v>_{J_k} = eta*alpha^k, <w>_{J_k} = theta^k,
alpha = 2(1-delta), theta = 2^{-1/(p-1)}, depth N.
Usage: python3 spine_audit.py p delta Nmax [free]
  default: N = ceil(eta^{-1/(p-1)}) (threshold family); 'free': eta fixed = 2^-4, N varies.
"""
import sys
import numpy as np
from ev import evaluate


def spine(p, eta, N, delta):
    alpha = 2 * (1 - delta)
    theta = 2 ** (-1 / (p - 1))
    j = np.arange(2 ** N)
    m = np.empty(2 ** N, dtype=int)
    m[0] = N
    m[1:] = N - 1 - np.floor(np.log2(j[1:])).astype(int)
    X = eta * alpha ** m.astype(float)
    Y = theta ** m.astype(float)
    v = np.where(m < N, X * (2 - alpha), X)
    w = np.where(m < N, Y * (2 - theta), Y)
    return v, w


p = float(sys.argv[1])
delta = float(sys.argv[2])
Nmax = int(sys.argv[3])
free = len(sys.argv) > 4
pp = p / (p - 1)
avals = (0.25 / (p - 1) * 2, 1 / (p - 1), 1.5 / (p - 1)) if p > 2 else (0.5 / (p - 1), 1 / (p - 1), 1.5 / (p - 1))
rows = []
if free:
    cases = [(2.0 ** -4, N) for N in range(2, Nmax + 1, 2)]
else:
    cases = []
    for e in range(2, 60):
        eta = 2.0 ** (-e)
        N = int(np.ceil(eta ** (-1 / (p - 1))))
        if N > Nmax:
            break
        cases.append((eta, N))
for eta, N in cases:
    v, w = spine(p, eta, N, delta)
    r = evaluate(v, w, p, avals=avals)
    C = r["B1"]
    K = max(C, r["B2"], r["B3"] ** (p - 1), r["B4"], r["B5"] ** (p - 1))
    s = f"eta=2^{np.log2(eta):.0f} N={N:3d} C={C:.3g} B2={r['B2']:.3g} B3={r['B3']:.3g} B4/eta={r['B4']/eta:.3g} B5={r['B5']:.3g} K={K:.3g} "
    s += " ".join(f"K_{a:.3g}/K^a={r[f'K_{a:.6g}']/K**a:.3g}" for a in avals)
    kap = r["MS"] / C ** (1 / (p - 1))
    s += f" kappa={kap:.3g} kappa3={r['B3']/C**(1/(p-1)):.3g}"
    if p > 2:
        s += f" LT/C^(2/(p-2))={r['LT']/C**(2/(p-2)):.3g} MT/C^(2/(p-2))={r['MT']/C**(2/(p-2)):.3g} MTS/MT={r['MTS']/r['MT']:.3g}"
    print(s, flush=True)
