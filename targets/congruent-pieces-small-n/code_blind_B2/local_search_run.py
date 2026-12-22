# Curated by Paata Ivanisvili
# Runs of local_search.py: soundness controls (shapes that do tile an equilateral triangle must stay alive) and the other shapes of the report.
# "alive" only means that the constraints known to the program do not suffice (see the comments printed with the results).
import sys
from local_search import Search


def run(ang, budget, note='', maxnodes=6000):
    S = Search(ang, budget, maxnodes)
    dead = S.run()
    print('%-26s budget %2d: %s (nodes %d) %s' % (str(tuple(round(x, 2) for x in ang)), budget,
          'ALL BRANCHES DIE' if dead else S.alive[0][0], S.nodes, note), flush=True)
    return dead


if __name__ == '__main__':
    part = sys.argv[1]                      # control, pent, quad, quad165
    if part == 'control':
        print('controls: these shapes tile an equilateral triangle, so they must stay alive')
        killed = 0
        for ang in ((60, 90, 120, 90), (60, 60, 120, 120), (60, 70, 120, 110), (60, 47, 120, 133)):
            for b in (4, 8, 12):
                killed += run(ang, b)
        for ang in ((60, 60, 60), (30, 60, 90)):
            killed += run(ang, 4)
        print('controls killed:', killed)
    if part == 'pent':
        print('pentagons (120,60,60,y,300-y)')
        for y in (121, 127.3, 135, 141.7, 150, 158, 165, 172.9, 179):
            run((120, 60, 60, y, 300 - y), 7)
        print('pentagons 60, 120, x, y, z: cases (C1)-(C4)')
        chain = 'expected: needs the count on a side of the triangle, or the boundary (local_search_barrier.py)'
        for ang in ((60, 120, 100, 170, 90), (60, 120, 95, 175, 90), (60, 120, 135, 135, 90)):
            run(ang, 8)
        for ang in ((60, 120, 100, 140, 120), (60, 120, 120, 120, 120), (60, 120, 90, 150, 120), (60, 90, 120, 150, 120), (60, 90, 150, 120, 120)):
            run(ang, 8, chain)
    if part == 'quad':
        print('quadrilaterals of 3.3')
        for ang in ((60, 40, 160, 100), (60, 40, 100, 160), (60, 100, 40, 160), (60, 90, 60, 150), (45, 60, 105, 150),
                    (60, 75, 90, 135), (60, 72, 96, 132)):
            run(ang, 9)
        run((60, 60, 150, 90), 9, 'expected: the proof uses three corners at one vertex that come from different rays')
        # (30,45,120,165): local_search_barrier.py Q
    if part == 'quad165':                   # slow (many fillings of the open angles)
        run((30, 45, 165, 120), 9)
