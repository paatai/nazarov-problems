"""Readable listing of the uniform certificate: one line per orbit entry  residual : c * monomial, grouped by residual type.
Each line stands for the sum over all distinct relabellings of the indices (constructor_F.md section 4).
Usage: python3 print_uniform.py [cert_uniform.json] > cert_uniform_readable.txt"""
import os
import sys
import json
HERE = os.path.dirname(os.path.abspath(__file__))
c = json.load(open(sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, 'cert_uniform.json')))
V = c['variables']
order = ['C', 'At0', 'At', 'L0_', 'Lp', 'Le', 'D0', 'D']


def rtype(r):
    if r in ('At0', 'D0'):
        return r
    return r.rstrip('0123456789')


def mono(vec):
    parts = []
    for i, ex in enumerate(vec):
        if ex:
            parts.append(V[i] if ex == 1 else f'{V[i]}^{ex}')
    return '*'.join(parts) if parts else '1'


print(c['description'])
print('variables (indices 1..5 stand for any distinct indices): ' + ' '.join(V))
print('masses = 1; t_lm = |p_l x p_m| as independent variables; lambda_r = sum over the lines below for residual r and all relabellings')
ents = sorted(c['orbit_multipliers'], key=lambda e: (order.index(rtype(e[0])), e[0], sum(e[1]), e[1]))
cur = None
for r, vec, cf in ents:
    if rtype(r) != cur:
        cur = rtype(r)
        print(f'\n[{cur}]  ({sum(1 for e in ents if rtype(e[0]) == cur)} entries)')
    print(f'  {r:6s} {cf:+6d} * {mono(vec)}')
