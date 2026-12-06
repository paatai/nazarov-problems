"""Part (B): star with n leaves, path of length L hanging from the hub,
m = ceil(n/5) leaves initially at 1, everything else at 0; eps = 1/4.
Compares E tau_2 and E tau_3 (tau resolved to within chk = N//100 steps)."""
import math
import sys
from sim import mean_tau

RUNS = int(sys.argv[1]) if len(sys.argv) > 1 else 100
for n in [2000, 8000]:
    m = math.ceil(n / 5)
    for L in [0, 4, 8, 16, 32]:
        N = n + 1 + L
        chk = max(1, N // 100)
        m2, s2, _ = mean_tau(n, m, L, 2.0, 0.25, RUNS, seed0=1, chk=chk)
        m3, s3, _ = mean_tau(n, m, L, 3.0, 0.25, RUNS, seed0=500001, chk=chk)
        print(f"n={n:5d} L={L:3d}  E tau_2/N={m2/N:7.2f}+-{s2/N:.2f} (ln n={math.log(n):.2f})"
              f"  E tau_3/N={m3/N:8.2f}+-{s3/N:.2f}  E tau_3/(N L^2)={m3/(N*max(L,1)**2):6.3f}"
              f"  ratio={m3/m2:6.2f}", flush=True)
