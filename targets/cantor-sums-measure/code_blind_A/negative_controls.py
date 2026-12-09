#!/usr/bin/env python3
"""Negative controls for blind_check.py: modified copies of the stored family that the checker must
(or may) reject, plus a unit test of the covering sweep. Modified JSON copies go to /tmp only."""
import json
import os
import subprocess
import sys
from fractions import Fraction as Fr

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from blind_check import cover_gap  # noqa: E402

# ---- unit test of the covering sweep ----------------------------------------------------------
F = Fr
assert cover_gap(F(0), F(1), [(F(0), F(1))]) is None
assert cover_gap(F(0), F(1), [(F(0), F(1, 2)), (F(1, 2), F(1))]) is None          # touching closed intervals
assert cover_gap(F(0), F(1), [(F(0), F(1, 2)), (F(2, 3), F(1))])[0] == 'gap_right_of'
assert cover_gap(F(0), F(1), [(F(1, 10), F(1))])[0] == 'point_uncovered'
assert cover_gap(F(0), F(1), [(F(-1), F(1, 3)), (F(1, 4), F(1, 2)), (F(1, 3), F(9, 10))])[0] == 'gap_right_of'
assert cover_gap(F(0), F(1), [(F(-1), F(1, 3)), (F(1, 4), F(1, 2)), (F(1, 3), F(2))]) is None
assert cover_gap(F(1, 2), F(1, 2), [(F(1, 2), F(1, 2))]) is None
print('unit tests of cover_gap: ok')

src = os.path.join(HERE, '..', 'code_A', 'cert_02826_03755.json')
d0 = json.load(open(src))


def run(name, d, extra=()):
    path = f'/tmp/blindA_{name}.json'
    json.dump(d, open(path, 'w'))
    out = subprocess.run([sys.executable, os.path.join(HERE, 'blind_check.py'), path, '--mode', 'dec', *extra],
                         capture_output=True, text=True).stdout
    lines = [l for l in out.splitlines() if l.startswith(('failures', 'RESULT', '  FAIL'))]
    print(f'--- {name}:')
    for l in lines[:6]:
        print('   ', l)


# N1: drop the move (4,5)
d = json.loads(json.dumps(d0)); d['moves'] = [mv for mv in d['moves'] if mv != [4, 5]]
run('N1_drop_move_45', d)

# N2: replace every F_i by its convex hull (fill the gaps of the multi-interval cells)
d = json.loads(json.dumps(d0))
d['cells'] = [[[c[0][0], c[-1][1]]] for c in d['cells']]
run('N2_fill_gaps', d)

# N3 (soundness): raise the top of every F_i to 1+e_{i+1}; then (e_i, 1+e_{i+1}) is in Omega but
# 1+e_{i+1} > 1+e_i = max S(e_i), so any sound checker must reject this family.
d = json.loads(json.dumps(d0))
for i, c in enumerate(d['cells']):
    c[-1][1] = 1 + d['edges'][i + 1]
run('N3_top_to_1_plus_e_next', d)

# N4: raise the top of every F_i by 1e-4 (informative)
d = json.loads(json.dumps(d0))
for i, c in enumerate(d['cells']):
    c[-1][1] = c[-1][1] + 1e-4
run('N4_top_plus_1e-4', d)

# N5: lower the bottom of every F_i from 0.01 to 0.005 (informative)
d = json.loads(json.dumps(d0))
for c in d['cells']:
    c[0][0] = 0.005
run('N5_bottom_0.005', d)

# N6: perturbed parameter a -> 0.2827 (informative)
d = json.loads(json.dumps(d0)); d['a'] = '2827/10000'
run('N6_a_0.2827', d, extra=('--target', '0.01,1.98997'))
