import sys
import numpy as np
from explore1 import Phi
n = int(sys.argv[1]) if len(sys.argv) > 1 else 12
d = np.load("/tmp/lb_%d.npz" % n)
s, g, bj, c = d["s"], d["g"], d["bj"], float(d["c"])
K = 2 ** n
half = K // 2
rho = s[1:half] / Phi(g[1:half])
k_src = np.where(rho >= rho.max() * (1 - 1e-13))[0] + 1
print("c=", c, "max ratio attained at k (s, x):", [(s[k], g[k]) for k in k_src[-5:]])
# print policy summary on the free region
klo = int(0.1 * K)
prev = None
for k in range(klo, half):
    j = bj[k]
    if j > 8:
        print(f"k={k} s={s[k]:.6f} x={g[k]:.6f} ratio={s[k]/Phi(g[k]):.10f} j={j} d={j/K:.5f} children s=({s[k-j]:.5f},{s[k+j]:.5f}) x=({g[k-j]:.5f},{g[k+j]:.5f})")
