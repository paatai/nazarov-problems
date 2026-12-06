"""Part (A): star K_{1,n}, f_0 = indicator of one leaf.
(A1) eps = 1/4,           p1 = 2, p2 = 1 + ln n
(A2) eps = 1/(2 sqrt n),  p1 = 2, p2 = 3
Prints E tau / (n+1) and E tau / ((n+1) ln n)."""
import math
from sim import mean_tau

RUNS = 400
print("n  | case | E tau_2/(n+1) | E tau_p2/(n+1) | E tau_p2/((n+1) ln n) | ratio | alpha_p2 vs eps")
for n in [100, 400, 1600, 6400, 25600]:
    for case in ["A1", "A2"]:
        if case == "A1":
            eps, p2 = 0.25, 1.0 + math.log(n)
        else:
            eps, p2 = 1.0 / (2.0 * math.sqrt(n)), 3.0
        alpha = 1.0 / (1.0 + (n - 1) ** (1.0 / (p2 - 1.0)))
        m2, s2, _ = mean_tau(n, 1, 0, 2.0, eps, RUNS, seed0=1)
        mp, sp, _ = mean_tau(n, 1, 0, p2, eps, RUNS, seed0=100001)
        print(f"{n:6d} {case} {m2/(n+1):8.3f}+-{s2/(n+1):.3f} {mp/(n+1):8.3f}+-{sp/(n+1):.3f}"
              f" {mp/((n+1)*math.log(n)):7.3f} {mp/m2:7.2f}  alpha={alpha:.4f} eps={eps:.4f}", flush=True)
