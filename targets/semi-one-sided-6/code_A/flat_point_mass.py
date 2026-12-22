# Curated by Paata Ivanisvili
# Remark 3.5 of constructor_A.md: for the point mass M at 1, y = floor(M/4), the best beta^2 in (3.1) for this y is
# lambda_min(G([y,y+w])) / Gamma(y)^2, Gamma(y)^2 = ||C_y||^2. Prints it for M = 20,40,80,160 and the slope in log M.
import numpy as np
from math import log

def delta_coeffs(M, n):
    a = np.zeros(n + 1); a[1:] = -2 * M
    d = np.zeros(n + 1); d[0] = 1
    for k in range(1, n + 1):
        d[k] = sum(j * a[j] * d[k - j] for j in range(1, k + 1)) / k
    return d

def G(d, S):
    n = len(d)
    V = np.array([np.concatenate([d[k::-1], np.zeros(n - k - 1)]) for k in S])
    return V @ V.T

print("Curated by Paata Ivanisvili")
for w in (1, 2):
    out = []
    for M in (20, 40, 80, 160):
        y = M // 4; d = delta_coeffs(float(M), y + w + 1); g = G(d, range(y, y + w + 1))
        out.append(np.linalg.eigvalsh(g)[0] / g[0, 0])
    print("w =", w, "beta^2:", " ".join("%.2e" % x for x in out),
          " slopes in log M:", " ".join("%.2f" % (log(out[i + 1] / out[i]) / log(2)) for i in range(3)))
