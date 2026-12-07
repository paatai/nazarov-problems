"""Golden rotation y_0=0, y_j=exp(2 pi i (j-1) a): I_1 = min over compositions of q-1 of prod P_l(a),
P_l(a)=prod_{d<=l}|2 sin(pi d a)| (Sudler product).  O(N^2) vectorised DP, single thread."""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np
import sys

N = int(sys.argv[1]) if len(sys.argv) > 1 else 20000
a = (np.sqrt(5) - 1) / 2
d = np.arange(1, N + 1)
logP = np.concatenate([[0.0], np.cumsum(np.log(np.abs(2 * np.sin(np.pi * d * a))))])  # logP[l], l=0..N
print("min_{1<=l<=N} log P_l = %.4f at l=%d ; max = %.3f at l=%d" % (logP[1:].min(), 1 + logP[1:].argmin(), logP[1:].max(), 1 + logP[1:].argmax()))
F = np.zeros(N + 1)  # F[M] = min over compositions of M of sum log P
for M in range(1, N + 1):
    F[M] = np.min(logP[1:M + 1] + F[M - 1::-1][:M])
fib = [1, 2]
while fib[-1] < N:
    fib.append(fib[-1] + fib[-2])
for Q in [10, 100, 1000, 5000, 10000, 20000, 50000]:
    if Q <= N:
        print("max_{q-1<=%6d} log I_1 = %.3f   (at q-1=%d);  log I_1(q-1=%d)=%.3f" % (Q, F[1:Q + 1].max(), 1 + F[1:Q + 1].argmax(), Q, F[Q]))
print("q-1 = F_k - 1 values:", [(f - 1, round(F[f - 1], 3)) for f in fib if 2 <= f - 1 <= N])
