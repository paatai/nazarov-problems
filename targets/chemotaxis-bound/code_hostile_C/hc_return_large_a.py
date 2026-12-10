"""Hostile audit C: large-a behaviour of the return part (gamma = 100), using the flag chain of hc_return_part.py.

Exact scaling of the region r >= 1 gives a^2 S(a) >= c_gamma > 0 for a >= 4; here we check that a^2 S(a) levels off,
i.e. S(a) ~ a^{-2}, whereas conj:L(ii) as stated would need S(a) <= C exp(-c Delta_a) ~ a^{-c gamma/4}.
Usage: OMP_NUM_THREADS=1 nice -n 10 python3 hc_return_large_a.py > hc_return_large_a_out.txt
"""
import numpy as np
from hc_return_part import run

if __name__ == "__main__":
    g = 100.0
    print(f"gamma = {g:g}")
    print("     a     h     Delta_a  delta_a     S(a)        u*      u*/a^2   -logS/Delta  -logS/delta   a^2 S(a)")
    for a, h in [(8.0, 0.02), (12.0, 0.02), (16.0, 0.02), (16.0, 0.04), (24.0, 0.04), (32.0, 0.04), (48.0, 0.08)]:
        us = a * a * np.logspace(-3.0, np.log10(0.3), 44)
        Dtr, Dret, Delta, delta, N, nmax = run(g, a, h, us)
        nr = 1 + us ** -0.5
        k = int(np.argmax(Dret / nr))
        S = Dret[k] / nr[k]
        edge = " (sup at end of u-grid)" if k in (0, len(us) - 1) else ""
        print(f"  {a:5.1f}  {h:5.3f}   {Delta:7.3f}  {delta:7.3f}  {S:10.4e}  {us[k]:8.2e}  {us[k] / a / a:7.4f}    {-np.log(S) / Delta:8.4f}"
              f"     {-np.log(S) / delta:8.4f}    {a * a * S:9.3e}{edge}", flush=True)
