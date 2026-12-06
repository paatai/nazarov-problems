"""Phase 2 cross-check (floating point, numerical evidence only): lower bounds for B(x) from the
value-variable lower iteration (vi_levels.py output /tmp/vi_g_<n>.npy) against the rigorous
enclosures [W(x), W(lambda x)] tabulated in constructor_A.md section 5.1.

Lower bound used:  B(x) >= max( max{s_k : G_L(s_k) >= x},  max{s_k Phi(x)/Phi(G_L(s_k)) : G_L(s_k) <= x} ).
"""
import sys
import numpy as np
from explore1 import Phi

n = int(sys.argv[1]) if len(sys.argv) > 1 else 15
g = np.load(f"/tmp/vi_g_{n}.npy")
K = len(g) - 1
s = np.arange(K + 1) / K
fin = np.isfinite(g)

TABLE = [
    (1.00, 0.5000000000, 0.5000001716),
    (1.10, 0.4292885150, 0.4292888665),
    (1.20, 0.3658957029, 0.3658960455),
    (1.30, 0.3095623245, 0.3095626522),
    (1.40, 0.2600733223, 0.2600736306),
    (1.50, 0.2153063105, 0.2153066086),
    (1.60, 0.1766489705, 0.1766492429),
    (1.70, 0.1436703849, 0.1436706307),
    (1.73, 0.1348038873, 0.1348041249),
]

print(f"level n={n}")
print("   x    my_lower        A_lower         A_upper        A_lower-my   my<=A_upper")
worst_gap, all_ok = 0.0, True
for x, lo, hi in TABLE:
    above = fin & (g >= x)
    below = fin & (g <= x)
    lb1 = s[above].max() if above.any() else 0.0
    lb2 = (s[below] * Phi(x) / Phi(g[below])).max() if below.any() else 0.0
    lb = max(lb1, lb2)
    ok = lb <= hi
    all_ok &= ok
    worst_gap = max(worst_gap, lo - lb)
    print(f"{x:5.2f}  {lb:.10f}  {lo:.10f}  {hi:.10f}  {lo - lb: .3e}   {ok}")
print(f"all below A's upper bounds: {all_ok};  max (A_lower - my_lower) = {worst_gap:.3e}")
