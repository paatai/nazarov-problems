"""Inspect code_F/cert_uniform.json (DATA only): orbit representatives (equation, monomial, coefficient)."""
import json, os, sys
from collections import Counter
from itertools import permutations
sys.path.insert(0, os.path.dirname(__file__))
from polysys import parse_var, parse_eq

HERE = os.path.dirname(os.path.abspath(__file__))
d = json.load(open(os.path.join(HERE, '..', 'code_F', 'cert_uniform.json')))
print('description:', d['description'])
print('lines:', d['lines'], '| theta:', d['theta'])
print('keys:', list(d.keys()))
vars5 = [parse_var(v) for v in d['variables']]
print('number of variables listed:', len(vars5), '(masses as variables:', any(k[0] in ('s', 'sq') for k in vars5), ')')
reps = d['orbit_multipliers']
print('orbit representatives:', len(reps))


def rep_struct(entry):
    eq, ev, c = entry
    r = parse_eq(eq)
    mono = {}
    for i, x in enumerate(ev):
        assert isinstance(x, int) and x >= 0
        if x:
            mono[vars5[i]] = x
    return r, mono, c


def indices(r, mono):
    I = set(r[1:])
    J = set()
    for k in mono:
        J |= set(k[1:])
    return I, J


def canon(r, mono):
    """canonical form of (r, mono) under relabelling of indices"""
    I, J = indices(r, mono)
    allidx = sorted(I | J)
    best = None
    for perm in permutations(range(1, len(allidx) + 1)):
        mp = dict(zip(allidx, perm))
        rr = (r[0],) + tuple(mp[i] for i in r[1:])
        mm = []
        for k, x in mono.items():
            if k[0] == 't':
                a, b = sorted((mp[k[1]], mp[k[2]]))
                kk = ('t', a, b)
            else:
                kk = (k[0],) + tuple(mp[i] for i in k[1:])
            mm.append((kk, x))
        key = (rr, tuple(sorted(mm)))
        if best is None or key < best:
            best = key
    return best


types = Counter(type(e[2]).__name__ for e in reps)
print('coefficient types:', dict(types))
fam = Counter()
famsign = {}
nidx = Counter()
nidx_mono = Counter()
degs = Counter()
canons = Counter()
maxmono_idx_by_family = {}
for e in reps:
    r, mono, c = rep_struct(e)
    I, J = indices(r, mono)
    fam[r[0]] += 1
    famsign.setdefault(r[0], [0, 0])
    famsign[r[0]][0 if c > 0 else 1] += 1
    nidx[len(I | J)] += 1
    nidx_mono[len(J)] += 1
    maxmono_idx_by_family[r[0]] = max(maxmono_idx_by_family.get(r[0], 0), len(J))
    degs[sum(mono.values())] += 1
    canons[canon(r, mono)] += 1
print('representatives per equation family:', dict(fam))
print('sign counts per family (pos, neg):', famsign)
print('number of distinct indices (equation index + monomial):', dict(sorted(nidx.items())))
print('number of distinct indices in the monomial alone:', dict(sorted(nidx_mono.items())))
print('max indices in multiplier monomial, by family:', maxmono_idx_by_family)
print('total degrees of multiplier monomials:', dict(sorted(degs.items())))
dups = [k for k, v in canons.items() if v > 1]
print('representatives in the same orbit (duplicates):', len(dups))
mx = max(max(abs(e[2]) for e in reps), 0)
print('max |coefficient|:', mx)
print('indices used by representatives:', sorted(set(i for e in reps for i in set().union(*indices(*rep_struct(e)[:2])))))
