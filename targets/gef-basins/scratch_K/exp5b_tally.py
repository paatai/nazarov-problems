"""exp5 again, without requiring the outer ray points to be maxima.

A loop saddle only needs the dip's upper separatrix to end at 0 (the lower one is its mirror image).
Tally the fate of that separatrix for every design on the exp5 grid with the given xm.
Usage: python3 exp5b_tally.py XM
"""
import sys
from collections import Counter
import numpy as np
from exp5_threefold import test

xm = float(sys.argv[1])
tally = Counter()
kinds = Counter()
for xs in np.arange(xm + 0.05, 1.3, 0.05):
    for x2 in np.arange(xs + 0.05, 1.8, 0.05):
        r = test(xm, xs, x2)
        if r is None:
            tally['not a dip'] += 1
            continue
        st = r['st']
        tally[st] += 1
        kinds[(r['km'], r['km2'])] += 1
        if st != 'far':
            end = r['path'][-1]
            print(f"xm={xm} xs={xs:.2f} x2={x2:.2f} status={st} end={end:.4f} m:{r['km']} m2:{r['km2']}", flush=True)
print('xm', xm, 'fates', dict(tally), 'ray-point kinds', dict(kinds), flush=True)
