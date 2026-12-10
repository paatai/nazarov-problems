"""Hostile audit C: coarse-grid continuation of hc_return_large_a.py to a = 64..128 (gamma = 100), with a grid-halving check at a = 64.
Usage: OMP_NUM_THREADS=1 nice -n 10 python3 hc_return_larger_a.py > hc_return_larger_a_out.txt
"""
import numpy as np
from hc_return_part import run

if __name__ == "__main__":
    g = 100.0
    print(f"gamma = {g:g}")
    print("      a     h     Delta_a  delta_a     S(a)       u*/a^2   -logS/Delta  -logS/delta   a^2 S(a)")
    for a, h in [(48.0, 0.16), (64.0, 0.16), (64.0, 0.32), (96.0, 0.24), (128.0, 0.32)]:
        us = a * a * np.logspace(-2.2, np.log10(0.15), 40)
        Dtr, Dret, Delta, delta, N, nmax = run(g, a, h, us)
        nr = 1 + us ** -0.5
        k = int(np.argmax(Dret / nr))
        S = Dret[k] / nr[k]
        edge = " (sup at end of u-grid)" if k in (0, len(us) - 1) else ""
        print(f"  {a:6.1f}  {h:5.3f}   {Delta:7.3f}  {delta:7.3f}  {S:10.4e}  {us[k] / a / a:7.4f}    {-np.log(S) / Delta:8.4f}"
              f"     {-np.log(S) / delta:8.4f}    {a * a * S:9.3e}{edge}", flush=True)
