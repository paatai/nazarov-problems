"""Golden rotation (Prop 7.4 / §6.3 of constructor_A): independent composition DP over Sudler products,
values at q-1 = F_k - 1, and min_l P_l.  Evidence only (floating point).  Single-threaded."""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
import sys
import numpy as np

N = int(sys.argv[1]) if len(sys.argv) > 1 else 17710
a = (np.sqrt(5) - 1) / 2
d = np.arange(1, N + 1)
# reduce d*a mod 1 in extended precision to limit rounding
frac = np.mod(d.astype(np.longdouble) * ((np.sqrt(np.longdouble(5)) - 1) / 2), 1)
logs = np.log(np.abs(2 * np.sin(np.pi * frac.astype(np.float64))))
logP = np.concatenate([[0.0], np.cumsum(logs)])
print("min_{1<=l<=%d} P_l = %.4f at l=%d" % (N, np.exp(logP[1:].min()), 1 + int(np.argmin(logP[1:]))))
F = np.zeros(N + 1)
for M in range(1, N + 1):
    F[M] = np.min(logP[1:M + 1] + F[M - 1::-1][:M])
fib = [1, 2]
while fib[-1] <= N + 1:
    fib.append(fib[-1] + fib[-2])
vals = [(f - 1, F[f - 1]) for f in fib if 2 <= f - 1 <= N]
for (m, v) in vals:
    print("q-1=%6d  log I_1=%.3f" % (m, v))
print("max_{q-1<=N} log I_1 = %.3f at q-1=%d" % (F.max(), int(np.argmax(F))))
