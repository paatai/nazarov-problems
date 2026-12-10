"""Checks for the all-n argument of constructor_F.md, section 5 (uniform certificate cert_uniform.json).

(a) Locality of the residuals: for N = 3..9 the residuals of N lines, restricted to the monomials not involving the index N
    (residuals whose own index is not N), coincide with the residuals of N - 1 lines.  (Structural reason: every summand of
    every sum in the formulas carries its summation index; see the text.)
(b) Index bound: every product m * tau (m an orbit-representative multiplier monomial on indices <= 5, tau a monomial of the
    residual for N = 9 lines, so that tau can use 4 fresh indices; no residual monomial has more than 4 indices) involves at
    most 7 distinct indices.  Orbit members have the same count.
(c) With Q^(N) = sum over all orbit images (verify_F.py, expanded exactly): Q^(7), Q^(8) have nonnegative coefficients and,
    for every monomial supported on the indices 1..7, Q^(8)[mm] >= Q^(7)[mm].  Every monomial of Q^(8) involves <= 7 indices.
Prints ALL UNIFORM CHECKS PASS on success.
"""
import os
import sys
import json
import subprocess
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import sysF  # noqa: E402

CERT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, 'cert_uniform.json')
ok = True


def indices_of(names_exps):
    idx = set()
    for nm, ex in names_exps:
        if not ex or nm in ('k0', 'a0', 'd0', 'z3', 'sq', 'At0', 'D0'):
            continue
        if nm[0] == 't' and len(nm) == 3:
            idx.update((int(nm[1]), int(nm[2])))
        else:
            idx.add(int(nm[-1]))
    return idx


# (a)
for N in range(3, 10):
    P1, r1 = sysF.build(N, 'vars', tuple([1] * (N + 1)))
    P0, r0 = sysF.build(N - 1, 'vars', tuple([1] * N))
    same = True
    for nm, p in P0.items():
        q = {}
        for m, c in P1[nm].items():
            items = [(r1.names[i], ex) for i, ex in enumerate(m) if ex]
            if N in indices_of(items):
                continue
            q[tuple(sorted(items))] = c
        p0 = {tuple(sorted((r0.names[i], ex) for i, ex in enumerate(m) if ex)): c for m, c in p.items()}
        if q != p0:
            same = False
            print('  locality failure', N, nm)
    print(f'(a) N={N}: residuals of N lines without index N = residuals of N-1 lines: {same}', flush=True)
    ok &= same

# (b)
cert = json.load(open(CERT))
V5 = cert['variables']
NB = 9          # names use one-digit indices; 9 >= 5 + (max indices in a residual monomial) is checked below
P, ring = sysF.build(NB, 'vars', tuple([1] * (NB + 1)))
maxidx = 0
maxtau = 0
for nm, p in P.items():
    for m in p:
        k = len(indices_of([(ring.names[i], ex) for i, ex in enumerate(m)]))
        maxtau = max(maxtau, k)
for rname, vec, cf in cert['orbit_multipliers']:
    mu = [(V5[i], ex) for i, ex in enumerate(vec) if ex]
    imu = indices_of(mu)
    for m in P[rname]:
        k = len(imu | indices_of([(ring.names[i], ex) for i, ex in enumerate(m)]))
        maxidx = max(maxidx, k)
print(f'(b) max indices in a residual monomial (N = {NB}): {maxtau}; max indices in m * tau over the certificate: {maxidx}')
ok &= maxidx <= 7 and 5 + maxtau <= NB

# (c)
Q = {}
for N in (7, 8):
    inst = f'/tmp/_uinst_{N}.json'
    subprocess.run([sys.executable, os.path.join(HERE, 'uniform_instance.py'), CERT, str(N), inst], check=True,
                   capture_output=True)
    env = dict(os.environ, DUMPQ=f'/tmp/_Q_{N}.json')
    out = subprocess.run([sys.executable, os.path.join(HERE, 'verify_F.py'), inst], capture_output=True, text=True,
                         env=env).stdout
    last = out.strip().splitlines()[-1]
    print(f'(c) verify_F.py on the instance N = {N}: {last}')
    ok &= last == 'VERIFIED'
    Q[N] = {tuple(tuple(x) for x in m): c for m, c in json.load(open(f'/tmp/_Q_{N}.json'))}
nonneg = all(c >= 0 for N in (7, 8) for c in Q[N].values())
max8 = max(len(indices_of(m)) for m in Q[8])
keys = {m for m in Q[7]} | {m for m in Q[8] if max(indices_of(m) or {0}) <= 7}
slope_ok = all(Q[8].get(m, 0) >= Q[7].get(m, 0) for m in keys)
npos7 = sum(1 for c in Q[7].values() if c > 0)
print(f'(c) Q^(7), Q^(8) nonnegative: {nonneg}; max indices in a monomial of Q^(8): {max8}; '
      f'Q^(8) >= Q^(7) on the {len(keys)} monomials supported on 1..7: {slope_ok}; Q^(7) has {npos7} positive coefficients')
ok &= nonneg and max8 <= 7 and slope_ok and npos7 > 0
print('ALL UNIFORM CHECKS PASS' if ok else 'UNIFORM CHECK FAILURE')
