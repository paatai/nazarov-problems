"""Evidence for the digit hypothesis (H): P_l(golden) >= rho^{z(l)} (z = number of Zeckendorf digits), which implies
f(N) >= rho^{z(N)} (proof in blind_reconstruction.md). Also checks z(a+b) <= z(a)+z(b) on a range and the Zeckendorf upper
bound f(N) <= prod_i P_{F_{m_i}}.
"""
import sys
import numpy as np
from test_L5 import logP_table, comp_dp

NMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 200000

F = [1, 2]
while F[-1] <= 4 * NMAX:
    F.append(F[-1] + F[-2])


def zeck(n):
    out = []
    for f in reversed(F):
        if f <= n:
            out.append(f)
            n -= f
    return out


z = np.zeros(NMAX + 1, dtype=np.int64)
for n in range(1, NMAX + 1):
    # z(n) = 1 + z(n - largest Fibonacci <= n)
    f = max(x for x in F if x <= n) if n < 64 else None
    if f is None:
        lo, hi = 0, len(F) - 1
        while lo < hi:
            mid = (lo + hi + 1) // 2
            if F[mid] <= n:
                lo = mid
            else:
                hi = mid - 1
        f = F[lo]
    z[n] = 1 + z[n - f]

logP = logP_table(NMAX)
ratio = logP[1:] / z[1:]
k = int(np.argmin(ratio))
print(f"min_(1<=l<={NMAX}) log P_l / z(l) = {ratio[k]:.6f} (rho = {np.exp(ratio[k]):.6f}) at l = {k + 1}, z = {z[k + 1]}")
for zz in range(1, z.max() + 1):
    sel = np.where(z[1:] == zz)[0]
    if len(sel):
        j = sel[np.argmin(logP[1:][sel])]
        print(f"  z={zz:2d}: min P_l = {np.exp(logP[j + 1]):12.4f}  (= {np.exp(logP[j + 1] / zz):.4f}^z)  at l={j + 1}  zeck={zeck(j + 1)}")

# subadditivity check of z on a range
rng = np.random.default_rng(3)
a = rng.integers(1, NMAX // 2, size=200000)
b = rng.integers(1, NMAX // 2, size=200000)
print("z(a+b) <= z(a)+z(b) on 200000 random pairs:", bool(np.all(z[a + b] <= z[a] + z[b])))

NDP = min(NMAX, 60000)
logf, last = comp_dp(logP, NDP)
zub = np.array([sum(logP[f] for f in zeck(n)) for n in range(NDP + 1)])
print("f(N) <= Zeckendorf product for all N<=", NDP, ":", bool(np.all(logf <= zub + 1e-9)),
      "; fraction of N with equality:", float(np.mean(np.abs(logf - zub) < 1e-9)))
print("min over N in [1,NDP] of log f(N) - z(N) log rho_min:", float(np.min(logf[1:] - z[1:NDP + 1] * ratio[k])))
