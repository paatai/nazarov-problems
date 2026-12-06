"""Print the structure of an optimizer output: per-level jumps, products, and which J attain the sups."""
import sys
import numpy as np
from dyadic import evaluate

theta = np.load(sys.argv[1])
n = theta.size // 2
N = n.bit_length() - 1
v = np.exp(theta[:n]); w = np.exp(theta[n:])
c = 1.0 / np.sqrt(v.mean() * w.mean())
v *= c / v.mean() * np.sqrt(v.mean() * w.mean()) if False else 1.0 / v.mean()
w *= 1.0 / w.mean()
print("normalized so <v>=<w>=1 on [0,1); sups:", evaluate(v, w))
A = [None] * (N + 1); B = [None] * (N + 1)
A[N], B[N] = v, w
for k in range(N - 1, -1, -1):
    A[k] = 0.5 * (A[k + 1][0::2] + A[k + 1][1::2]); B[k] = 0.5 * (B[k + 1][0::2] + B[k + 1][1::2])
np.set_printoptions(precision=3, linewidth=200, suppress=False)
for k in range(min(N, 5)):
    a, b = A[k], B[k]
    p = (A[k + 1][0::2] - A[k + 1][1::2]) / a
    q = (B[k + 1][0::2] - B[k + 1][1::2]) / b
    print(f"level {k}: log10 a=", np.log10(a), "\n          log10 b=", np.log10(b), "\n          s=", a * b,
          "\n          p=", p, "\n          q=", q)
print("log10 v cells:", np.log10(v))
print("log10 w cells:", np.log10(w))
