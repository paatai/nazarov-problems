# Curated by Paata Ivanisvili
# Runs of local_search.py: soundness controls (shapes that do tile an equilateral triangle must stay alive) and the other shapes of the report.
import sys, random
import numpy as np
from local_search import Search


def run(name, ang, budget, maxnodes=6000, show=False):
    S = Search(ang, budget, maxnodes)
    dead = S.run()
    print('%-34s budget %2d: %s (nodes %d)' % (name + ' ' + str(tuple(round(x, 2) for x in ang)), budget,
          'ALL BRANCHES DIE' if dead else S.alive[0][0], S.nodes), flush=True)
    if show and not dead:
        for e in S.alive[0][1]:
            print('        equation: ' + ' + '.join('%g*s%d' % (c, i + 1) for i, c in enumerate(e) if abs(c) > 1e-9) + ' = 0')
    return dead


part = sys.argv[1]
if part == 'control':
    print('controls: these shapes tile an equilateral triangle, so they must stay alive')
    bad = 0
    for name, ang in (('kite, n=3', (60, 90, 120, 90)), ('trapezoid, n=3', (60, 60, 120, 120)), ('triangle', (60, 60, 60)),
                      ('triangle', (30, 60, 90)), ('triangle', (30, 30, 120)), ('n=3 family', (60, 70, 120, 110)), ('n=3 family', (60, 47, 120, 133))):
        for b in (4, 8, 12):
            bad += run(name, ang, b)
    print('controls killed:', bad)
if part == 'pent':
    print('pentagons (120,60,60,y,300-y)')
    for y in (121, 127.3, 135, 141.7, 150, 158, 165, 172.9, 179):
        run('P1', (120, 60, 60, y, 300 - y), 7)
    print('pentagons 60, 120, x, y, z: cases (C1), (C2), (C3), (C4)')
    for ang in ((60, 120, 90, 150, 120), (60, 90, 120, 150, 120), (60, 90, 150, 120, 120), (60, 120, 100, 140, 120), (60, 120, 120, 120, 120),
                (60, 120, 100, 170, 90), (60, 120, 135, 135, 90)):
        run('', ang, 8)
if part == 'quad':
    print('quadrilaterals of 3.3')
    for ang in ((60, 40, 160, 100), (60, 40, 100, 160), (60, 100, 40, 160), (60, 60, 150, 90), (60, 90, 60, 150),
                (30, 45, 165, 120), (30, 45, 120, 165), (30, 120, 45, 165), (45, 60, 105, 150), (60, 75, 90, 135), (60, 72, 96, 132)):
        run('', ang, 9, show=True)
