"""Structure of Q for cert_P4.json: degree profile, lowest-degree part, S_3 invariance, bihomogeneity, vanishing on
the prism family, and the variables needed for Q > 0."""
import json
import itertools
import subprocess
import sys
import sympy as sp
from bideg import BIDEG

cert = json.load(open(sys.argv[1] if len(sys.argv) > 1 else 'cert_P4.json'))
VN = cert['variables']
out = subprocess.run([sys.executable, 'verify_cert.py', '--dump'], capture_output=True, text=True, check=True).stdout
res = json.loads(out)
assert res['variables'] == VN
gens = sp.symbols(' '.join(VN))
G = dict(zip(VN, gens))


def tosym(terms):
    e = 0
    for m, c in terms:
        t = sp.Integer(c)
        for g, ex in zip(gens, m):
            if ex:
                t *= g ** ex
        e += t
    return e


Q = sp.expand(sum(tosym(cert['multipliers'][n]) * tosym(res['residuals'][n]) for n in cert['equations']))
PQ = sp.Poly(Q, *gens)
terms = PQ.terms()
print('Q terms', len(terms), 'min coeff', min(c for _, c in terms), 'max', max(c for _, c in terms))
bd = {(sum(e * BIDEG[v][0] for e, v in zip(m, VN)), sum(e * BIDEG[v][1] for e, v in zip(m, VN))) for m, _ in terms}
print('bidegrees of Q terms:', bd)
low = min(sum(m) for m, _ in terms)
Q3 = sum(c * sp.prod([g ** e for g, e in zip(gens, m)]) for m, c in terms if sum(m) == low)
print(f'lowest degree {low}:', sp.factor(Q3))
# S_3 invariance
ok = True
for pi in itertools.permutations(range(3)):
    sub = {}
    for b in 'kxyawves':
        for l in range(3):
            sub[G[f'{b}{l+1}']] = G[f'{b}{pi[l]+1}']
    ok &= sp.expand(Q.subs(sub, simultaneous=True) - Q) == 0
print('Q is S_3-invariant:', ok)
# prism family: z = d = y = a_l = w = v = e = 0, kappa_0 = 0, kappa_l arbitrary
zero = {G[n]: 0 for n in ['d0', 'z3', 'k0'] + [f'{b}{l}' for b in 'yawve' for l in (1, 2, 3)]}
print('Q vanishes on {d0=z3=k0=y=a_l=w=v=e=0}:', sp.expand(Q.subs(zero)) == 0)
# variables occurring in every monomial / minimal supports
supports = [frozenset(VN[i] for i, e in enumerate(m) if e) for m, _ in terms]
minimal = [s for s in set(supports) if not any(t < s for t in supports)]
print('number of minimal monomial supports:', len(minimal))
print('some minimal supports:', sorted([sorted(s) for s in minimal], key=len)[:12])
