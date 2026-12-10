"""Hostile audit F: compare my residuals (hf_system.py, transcribed from constructor_E.md 1.2 / Paper 94 prop:Pnsystem) with
  (A) the hostile-E auditor's independent derivation (code_hostile_E/hv_cert.py: shadows minus known parts, planar area rule),
      with the masses and the theta_lm as symbols, N = 2..NA;
  (B) the residuals printed by the constructor's verify_F.py --dump N (run as a separate process from /tmp; comparison only,
      nothing of it is used by my verifier), N = 2..NB.
Usage: python3 hf_crosscheck.py [NA] [NB]      (defaults 7, 9)
"""
import os
import sys
import json
import subprocess
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'code_hostile_E'))
import hv_cert as hve  # noqa: E402
import hf_system as hs  # noqa: E402

NA = int(sys.argv[1]) if len(sys.argv) > 1 else 7
NB = int(sys.argv[2]) if len(sys.argv) > 2 else 9
VERIFY_F = os.path.join(HERE, '..', 'code_F', 'verify_F.py')


def hvname(key):
    if key == ('sq',):
        return 'sq'
    if key[0] == 't':
        return f't_{key[1]}_{key[2]}'
    if key == ('z', 3):
        return 'z3'
    return f'{key[0]}{key[1]}'


def mine(N):
    ring, P = hs.poly_system(N, 'var')
    return {rk: {tuple(sorted(ring.exps(m))): c for m, c in p.items()} for rk, p in P.items()}


ok_all = True
for N in range(2, NA + 1):
    t0 = time.time()
    keys = hs.all_keys(N, 'var')
    names = [hvname(k) for k in keys]
    R = hve.RingSP(names)
    th = [[(R.var(f't_{min(l, m) + 1}_{max(l, m) + 1}') if l != m else None) for m in range(N)] for l in range(N)]
    Phv = hve.residuals(R, N, th)
    A = {hs.from_F_res(r): {tuple(sorted((keys[i], e) for i, e in enumerate(ex) if e)): c for ex, c in p.d.items()}
         for r, p in Phv.items()}
    B = mine(N)
    same = (A == B)
    ok_all &= same
    print(f'(A) N = {N}: {len(B)} residuals, {sum(len(p) for p in B.values())} terms; hostile-E derivation == mine: {same} '
          f'({time.time() - t0:.1f} s)', flush=True)
    if not same:
        for rk in B:
            if A.get(rk) != B[rk]:
                print('    differs:', rk)
for N in range(2, NB + 1):
    t0 = time.time()
    out = subprocess.run([sys.executable, VERIFY_F, '--dump', str(N)], cwd='/tmp', capture_output=True, text=True, check=True)
    D = json.loads(out.stdout)
    F = {hs.from_F_res(r): {tuple(sorted((hs.from_F_var(v), e) for v, e in m)): c for m, c in terms} for r, terms in D.items()}
    B = mine(N)
    same = (F == B)
    ok_all &= same
    print(f'(B) N = {N}: verify_F.py --dump == mine: {same} ({time.time() - t0:.1f} s)', flush=True)
print('CROSS-CHECKS PASS' if ok_all else 'CROSS-CHECK FAILED')
