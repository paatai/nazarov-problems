"""The residuals typed into verify_cert.py coincide (up to sign) with constructor D's code_D/pn_system.py at
theta == 1 with symbolic masses, and with sysn.py.  (D's system was checked by the hostile audit CD against an exact
discrete model for n = 4 with general masses.)"""
import os
import sys
import json
import subprocess
import sympy as sp

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, '..', 'code_D'))
import sysn  # noqa: E402
import pn_system  # noqa: E402
from polyE import from_sympy  # noqa: E402

dump = json.loads(subprocess.run([sys.executable, os.path.join(HERE, 'verify_cert.py'), '--dump'],
                                 capture_output=True, text=True, check=True).stdout)
VN = dump['variables']
ver = {n: {tuple(m): c for m, c in t} for n, t in dump['residuals'].items()}
th = sysn.theta_ones(3)
Rd, VARS_D, Id = pn_system.build(3, th)
gens_d = {'k0': Id['k0'], 'a0': Id['a0'], 'd0': Id['d0'], 'z3': Id['z3'], 'sq': Id['sq']}
for l in range(3):
    for nm, key in (('k', 'k'), ('x', 'x'), ('y', 'y'), ('a', 'a'), ('w', 'w'), ('v', 'v'), ('e', 'dl'), ('s', 's')):
        gens_d[f'{nm}{l+1}'] = Id[key][l]
Rs, Is = sysn.build(3, th)
Vs = Is['V']
gens_s = {str(g): g for g in sysn.body_vars(Vs) + [Vs['sq'], *Vs['s']]}
ok = True
for n in ver:
    pd = from_sympy(Rd[n], [gens_d[v] for v in VN])
    ps = from_sympy(Rs[n], [gens_s[v] for v in VN])
    same_d = ver[n] == pd or ver[n] == {m: -c for m, c in pd.items()}
    same_s = ver[n] == ps
    ok &= same_d and same_s
    print(f'{n:6s} verifier == +-pn_system(D): {same_d}   verifier == sysn: {same_s}   ({len(ver[n])} terms)')
print('ALL IDENTICAL' if ok else 'MISMATCH')
