"""Hostile auditor E: per-equation statistics of a certificate file (term counts, max |coefficient|, coefficient signs)."""
import json
import os
import sys

path = sys.argv[1]
c = json.load(open(path))
tot, mx = 0, 0
print(f'{os.path.basename(path)}: {os.path.getsize(path)/1024:.0f} KB')
for r, terms in c['multipliers'].items():
    cf = [t[1] if isinstance(t[1], int) else int(t[1]) for t in terms]
    if not cf:
        print(f'  {r:6s} terms    0  (multiplier zero: equation unused)')
        continue
    pos, neg = sum(1 for x in cf if x > 0), sum(1 for x in cf if x < 0)
    tot += len(cf)
    mx = max(mx, max(abs(x) for x in cf))
    sign = 'all >= 0' if neg == 0 else ('all <= 0' if pos == 0 else 'mixed')
    print(f'  {r:6s} terms {len(cf):4d}  (+{pos}, -{neg})  {sign}')
print(f'  total terms {tot}; max |coefficient| {mx}')
