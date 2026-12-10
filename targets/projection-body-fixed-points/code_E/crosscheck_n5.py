"""Cross-check: the residuals rebuilt by verify_cert.py for N = 4 lines with an integer matrix Theta coincide with
sysn.build(4, Theta) (sysn itself agrees with D's pn_system for random rational theta, check_sys.py).
Two matrices: the Klein-symmetric Theta(1) = (3,5,4), and a generic one with six distinct entries."""
import json
import subprocess
import sympy as sp
import sysn

ok = True
for TH in ([[0, 3, 5, 4], [3, 0, 4, 5], [5, 4, 0, 3], [4, 5, 3, 0]],
           [[0, 2, 3, 5], [2, 0, 7, 11], [3, 7, 0, 13], [5, 11, 13, 0]]):
    out = subprocess.run(['python3', 'verify_cert.py', '--dump', '4', json.dumps(TH)], capture_output=True, text=True,
                         check=True).stdout
    d = json.loads(out)
    gens = sp.symbols(' '.join(d['variables']))
    R, _ = sysn.build(4, [[sp.Integer(t) for t in row] for row in TH])
    same_all = sorted(d['residuals']) == sorted(R)
    for n, terms in d['residuals'].items():
        p = sum(c * sp.prod([g**e for g, e in zip(gens, m)]) for m, c in terms)
        same_all &= sp.expand(p - R[n]) == 0
    print(f'Theta = {TH}: verifier == sysn for all {len(R)} residuals: {same_all}')
    ok &= same_all
print('ALL IDENTICAL' if ok else 'MISMATCH')
