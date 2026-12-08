"""Closest approaches of the rotation orbit {j*alpha} to low-depth heavy points.

Heavy point (constructor_B.md, Prop. 3.2): omega_{u,v} = (1/l_b) log( ((1-a)+a u) / ((1-b)-b v) ) mod 1,
u = (1-a) sum_{i<n} e_i a^i, v = (1-b) sum_{i<m} e'_i b^i, digits in {-1,0,1}.
Orbit: j*alpha mod 1, alpha = log a / log b, 0 <= j < N.
Reports, for N = 2^k, the weighted sum S(N) = sum_w 2^{-#nonzero} log^+((kappa0/N)/delta_N(omega))
and the worst single term. Usage: python3 heavy_approach.py [b] [alpha] [depth] [log2Nmax]
"""
import sys
import itertools
import numpy as np

b = float(sys.argv[1]) if len(sys.argv) > 1 else 0.05
alpha = float(sys.argv[2]) if len(sys.argv) > 2 else (5 ** 0.5 - 1) / 2
depth = int(sys.argv[3]) if len(sys.argv) > 3 else 2
K = int(sys.argv[4]) if len(sys.argv) > 4 else 20

lb = -np.log(b)
a = np.exp(-alpha * lb)
s = np.log(2) / (alpha * lb) + np.log(2) / lb
kappa0 = 1.0 / ((1 - 2 * a) * (1 - b))
print(f"a={a:.6f} b={b} alpha={alpha:.9f} s={s:.4f} kappa0={kappa0:.3f}")

# j*alpha mod 1 in double-double: alpha = hi + lo with hi having 26 bits, so j*hi is exact for j < 2^26
hi = np.floor(alpha * 2 ** 26) / 2 ** 26
lo = alpha - hi
N = 2 ** K
j = np.arange(N, dtype=np.float64)
orbit = np.mod(np.mod(j * hi, 1.0) + j * lo, 1.0)


def strings(d, c):
    out = {}
    for n in range(d + 1):
        for e in itertools.product((-1, 0, 1), repeat=n):
            val = (1 - c) * sum(ei * c ** i for i, ei in enumerate(e))
            nz = sum(1 for ei in e if ei)
            key = round(val, 15)
            if key not in out or out[key][1] > nz:
                out[key] = (val, nz)
    return list(out.values())


U = strings(depth, a)
V = strings(depth, b)
Ns = [2 ** k for k in range(4, K + 1)]
S = np.zeros(len(Ns))
worst = np.zeros(len(Ns))
for (u, nu), (v, nv) in itertools.product(U, V):
    w = 2.0 ** (-(nu + nv))
    om = np.mod(np.log(((1 - a) + a * u) / ((1 - b) - b * v)) / lb, 1.0)
    d = np.abs(orbit - om)
    d = np.minimum(d, 1 - d)
    run = np.minimum.accumulate(d)
    for i, n in enumerate(Ns):
        dn = run[n - 1]
        t = max(0.0, np.log((kappa0 / n) / max(dn, 1e-300)))
        S[i] += w * t
        worst[i] = max(worst[i], t)
print(f"{len(U)*len(V)} heavy points (depth <= {depth} on each side)")
print("     N        S(N)     S(N)/N   max single log^+")
for n, x, y in zip(Ns, S, worst):
    print(f"{n:8d} {x:10.3f} {x/n:10.2e} {y:10.3f}")
