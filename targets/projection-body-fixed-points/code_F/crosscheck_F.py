"""Cross-checks for verify_F.py.
(1) Residuals typed in verify_F.py (thetas and masses variables) = sysF.build(N, 'vars', 'vars') = constructor E's sysn.py
    (sysF = sysn is check_sysF.py), for N = 3, 4, 5.
(2) Residuals of verify_F.py with thetas specialized to an integer matrix = constructor E's verify_cert.py --dump
    (which E cross-checked against D's pn_system.py and sysn.py), N = 4, a generic integer theta.
(3) Negative controls: the certificate with one coefficient changed by 1, or with one multiplier dropped, is rejected.
(4) The identity of cert_P5_free_homog.json evaluated with E's sympy residuals (sysn.py, geometric theta symbols) at random
    rational points.
"""
import os
import sys
import json
import random
import subprocess
from fractions import Fraction
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'code_E'))
import sysF  # noqa: E402

ok_all = True


def dump_F(N):
    out = subprocess.run([sys.executable, os.path.join(HERE, 'verify_F.py'), '--dump', str(N)], capture_output=True,
                         text=True, check=True).stdout
    return json.loads(out)


for N in (3, 4, 5):
    D = dump_F(N)
    P, ring = sysF.build(N, 'vars', 'vars')
    same = True
    for nm, p in P.items():
        mine = {}
        for m, c in p.items():
            key = tuple(sorted((ring.names[i], ex) for i, ex in enumerate(m) if ex))
            mine[key] = c
        theirs = {tuple(tuple(x) for x in m): c for m, c in D[nm]}
        if mine != theirs:
            same = False
            print('  mismatch', N, nm)
    print(f'(1) N={N}: verify_F residuals = sysF residuals (= sysn): {same}')
    ok_all &= same

# (2) against E's verify_cert.py --dump with an integer theta
N = 4
TH = [[0, 3, 7, 2], [3, 0, 5, 11], [7, 5, 0, 13], [2, 11, 13, 0]]
outE = subprocess.run([sys.executable, os.path.join(HERE, '..', 'code_E', 'verify_cert.py'), '--dump', str(N), json.dumps(TH)],
                      capture_output=True, text=True, check=True).stdout
E = json.loads(outE)
VE = E['variables']
D = dump_F(N)
same = True
for nm in E['residuals']:
    theirs = {}
    for m, c in E['residuals'][nm]:
        key = tuple(sorted((VE[i], ex) for i, ex in enumerate(m) if ex))
        theirs[key] = theirs.get(key, 0) + c
    theirs = {k: v for k, v in theirs.items() if v}
    mine = {}
    for m, c in D[nm]:
        cf = c
        rest = []
        for vname, ex in m:
            if vname[0] == 't' and len(vname) == 3:
                cf *= TH[int(vname[1]) - 1][int(vname[2]) - 1] ** ex
            else:
                rest.append((vname, ex))
        key = tuple(sorted(rest))
        mine[key] = mine.get(key, 0) + cf
    mine = {k: v for k, v in mine.items() if v}
    if mine != theirs:
        same = False
        print('  mismatch with verify_cert.py', nm)
print(f'(2) verify_F residuals with theta = {TH} equal E\'s verify_cert.py residuals: {same}')
ok_all &= same

# (3) negative controls
cert = json.load(open(os.path.join(HERE, 'cert_P5_free.json')))


def run_cert(cobj):
    p = '/tmp/_negctl.json'
    json.dump(cobj, open(p, 'w'))
    out = subprocess.run([sys.executable, os.path.join(HERE, 'verify_F.py'), p], capture_output=True, text=True).stdout
    return 'VERIFIED' in out.splitlines()[-1] and 'NOT' not in out.splitlines()[-1]


rng = random.Random(3)
rejected = True
for trial in range(4):
    c2 = json.loads(json.dumps(cert))
    nm = rng.choice([n for n in c2['multipliers'] if c2['multipliers'][n]])
    i = rng.randrange(len(c2['multipliers'][nm]))
    c2['multipliers'][nm][i][1] += 1
    r = run_cert(c2)
    print(f'(3) coefficient of {nm} term {i} changed by 1: verified = {r}')
    rejected &= not r
for nm in ('L0_1', 'Lp2', 'C3', 'D4'):
    c2 = json.loads(json.dumps(cert))
    c2['multipliers'][nm] = []
    r = run_cert(c2)
    print(f'(3) multiplier of {nm} dropped: verified = {r}')
    rejected &= not r
ok_all &= rejected

# (4) sympy residuals of E's sysn.py at random rational points
import sympy as sp  # noqa: E402
import sysn  # noqa: E402
ch = json.load(open(os.path.join(HERE, 'cert_P5_free_homog.json')))
VARS = ch['variables']
T = [[0] * 4 for _ in range(4)]
for l in range(4):
    for m in range(4):
        if l != m:
            T[l][m] = sp.Symbol(f't{min(l, m)+1}{max(l, m)+1}')
R, I = sysn.build(4, T)
syms = {str(s_): s_ for e_ in R.values() for s_ in e_.free_symbols}
rng = random.Random(5)
ok4 = True
for trial in range(3):
    pt = {nm: Fraction(rng.randint(1, 40), rng.randint(1, 40)) for nm in VARS}
    sub = {syms[nm]: sp.Rational(pt[nm].numerator, pt[nm].denominator) for nm in VARS if nm in syms}
    lhs = Fraction(0)
    for nm, terms in ch['multipliers'].items():
        lam = Fraction(0)
        for vec, cf in terms:
            t_ = Fraction(cf)
            for i, ex in enumerate(vec):
                if ex:
                    t_ *= pt[VARS[i]] ** ex
            lam += t_
        val = sp.Rational(R[nm].subs(sub))
        lhs += lam * Fraction(int(val.p), int(val.q))
    ok4 &= lhs > 0
    print(f'(4) point {trial}: sum lambda_r P_r (sysn residuals) = {float(lhs):.6e} > 0: {lhs > 0}')
ok_all &= ok4
print('ALL CROSS-CHECKS PASS' if ok_all else 'CROSS-CHECK FAILURE')
