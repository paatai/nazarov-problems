"""Consistency check of Lemma 5.2 (constructor_F.md 5.2): instantiate cert_uniform.json for N = 7, 8, 9 lines, verify each with
verify_F.py, and compare Q^(9) with the affine prediction 2 Q^(8) - Q^(7) on every monomial supported on {1,...,7}
(missing coefficients count as 0).  Prints AFFINE PREDICTION CONFIRMED."""
import os
import sys
import json
import subprocess
HERE = os.path.dirname(os.path.abspath(__file__))
CERT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, 'cert_uniform.json')


def indices_of(m):
    s = set()
    for nm, _ in m:
        if nm[0] == 't' and len(nm) == 3:
            s.update((int(nm[1]), int(nm[2])))
        elif nm not in ('k0', 'a0', 'd0', 'z3', 'sq'):
            s.add(int(nm[-1]))
    return s


Q = {}
ok = True
for N in (7, 8, 9):
    inst = f'/tmp/_uinst_aff_{N}.json'
    subprocess.run([sys.executable, os.path.join(HERE, 'uniform_instance.py'), CERT, str(N), inst], check=True,
                   capture_output=True)
    env = dict(os.environ, DUMPQ=f'/tmp/_Q_aff_{N}.json')
    out = subprocess.run([sys.executable, os.path.join(HERE, 'verify_F.py'), inst], capture_output=True, text=True,
                         env=env).stdout.strip().splitlines()
    print(f'N = {N}: {next(s for s in out if s.startswith("Q:")).split(";")[0]} | {out[-1]}', flush=True)
    ok &= out[-1] == 'VERIFIED'
    Q[N] = {tuple(tuple(x) for x in m): c for m, c in json.load(open(f'/tmp/_Q_aff_{N}.json'))}
keys = set()
for N in (7, 8, 9):
    keys |= {m for m in Q[N] if max(indices_of(m) or {0}) <= 7}
bad = [m for m in keys if Q[9].get(m, 0) != 2 * Q[8].get(m, 0) - Q[7].get(m, 0)]
print(f'monomials supported on 1..7: {len(keys)}; Q^(9) = 2 Q^(8) - Q^(7) on all of them: {not bad}')
ok &= not bad
print('AFFINE PREDICTION CONFIRMED' if ok else 'AFFINE PREDICTION FAILED')
