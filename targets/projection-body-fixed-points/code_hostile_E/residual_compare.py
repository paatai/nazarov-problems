"""Hostile auditor E: compare the auditor's residuals (hv_cert.residuals) with constructor E's (verify_cert.py --dump,
run from a copy in /tmp) and with constructor D's builder (code_D/pn_system.py, copied to /tmp), residual by residual,
up to the global sign convention of each residual.  Cases: N = 3 with theta == 1 and with a random integer theta;
N = 4 with Theta(u = 1) and with a random integer theta.
"""
import json
import os
import random
import shutil
import subprocess
import sys

from hv_cert import RingSP, residuals, all_names

TMP = '/tmp/hostileE_compare'
os.makedirs(TMP, exist_ok=True)
shutil.copy('../code_E/verify_cert.py', TMP)
shutil.copy('../code_D/pn_system.py', TMP)
sys.path.insert(0, TMP)
import sympy as sp  # noqa: E402
import pn_system  # noqa: E402  (constructor D's builder, from the /tmp copy)


def mine(N, theta):
    names = all_names(N)
    R = RingSP(names)
    P = residuals(R, N, theta)
    return names, {r: p.d for r, p in P.items()}


def e_dump(N, theta):
    out = subprocess.run([sys.executable, os.path.join(TMP, 'verify_cert.py'), '--dump', str(N), json.dumps(theta)],
                         capture_output=True, text=True, check=True).stdout
    d = json.loads(out)
    return d['variables'], {r: {tuple(m): c for m, c in terms} for r, terms in d['residuals'].items()}


def d_build(N, theta):
    th = [[sp.Integer(theta[l][m]) if l != m else sp.Integer(0) for m in range(N)] for l in range(N)]
    Rd, VARS, info = pn_system.build(N, th)
    names = [str(v).replace('dl', 'e') for v in VARS]
    res = {}
    for r, expr in Rd.items():
        poly = sp.Poly(expr, *VARS)
        res[r] = {tuple(int(t) for t in mon): int(cf) for mon, cf in poly.terms()}
    return names, res


def reorder(names_from, names_to, d):
    perm = [names_to.index(n) for n in names_from]
    out = {}
    for m, c in d.items():
        e = [0] * len(names_to)
        for j, k in enumerate(m):
            e[perm[j]] += k
        out[tuple(e)] = c
    return out


def compare(label, N, theta):
    names, A = mine(N, theta)
    nE, E = e_dump(N, theta)
    nD, D = d_build(N, theta)
    okE, okD, signsE, signsD = True, True, {}, {}
    for r in A:
        e = reorder(nE, names, E[r])
        d = reorder(nD, names, D[r])
        neg = {m: -c for m, c in A[r].items()}
        sE = '+' if e == A[r] else ('-' if e == neg else 'DIFF')
        sD = '+' if d == A[r] else ('-' if d == neg else 'DIFF')
        signsE[r], signsD[r] = sE, sD
        okE &= sE != 'DIFF'
        okD &= sD != 'DIFF'
    print(f'{label}: identical to E up to sign: {okE}; identical to D up to sign: {okD}')
    print('   signs vs E:', ''.join(signsE[r][0] for r in sorted(A)), ' signs vs D:', ''.join(signsD[r][0] for r in sorted(A)),
          ' (order:', ' '.join(sorted(A)) + ')')
    print('   number of terms per residual (mine):', {r: len(A[r]) for r in sorted(A)})
    return okE and okD


rng = random.Random(11)
ok = True
ok &= compare('N=3, theta == 1', 3, [[1] * 3 for _ in range(3)])
t = [[0] * 3 for _ in range(3)]
for l in range(3):
    for m in range(l + 1, 3):
        t[l][m] = t[m][l] = rng.randint(2, 40)
ok &= compare(f'N=3, random theta {t}', 3, t)
ok &= compare('N=4, Theta(u=1) = (3,5,4)', 4, [[0, 3, 5, 4], [3, 0, 4, 5], [5, 4, 0, 3], [4, 5, 3, 0]])
t = [[0] * 4 for _ in range(4)]
for l in range(4):
    for m in range(l + 1, 4):
        t[l][m] = t[m][l] = rng.randint(2, 40)
ok &= compare(f'N=4, random theta {t}', 4, t)
print('ALL IDENTICAL UP TO SIGN' if ok else 'DIFFERENCES FOUND')
