"""Hostile audit F: facts about the (P_5) masses-variable certificate cert_P5_free_homog.json (constructor_F.md 2.2), with my
verifier: multidegree of Q for the Z^(2+N) grading, homogeneity of every lambda_r P_r, per-equation term counts, and that
cert_P5_free.json is the same identity with the masses set to 1.
"""
import json
import hf_poly as hp
import hf_system as hs
import hf_verify as hv

N = 4


def weight(key):
    z = [0] * N
    if key in (('sq',), ('k', 0), ('z', 3)):
        return (0, 1, tuple(z))
    if key in (('a', 0), ('d', 0)):
        return (2, 0, tuple(z))
    if key[0] == 't':
        z[key[1] - 1] -= 1
        z[key[2] - 1] -= 1
        return (0, 0, tuple(z))
    tab = {'v': (0, 1, 0), 's': (1, 0, 1), 'w': (1, 0, 1), 'k': (1, 0, -1), 'x': (1, 0, -1), 'y': (1, 0, -1),
           'a': (1, 1, 1), 'e': (1, 1, -1)}
    a1, a2, sg = tab[key[0]]
    z[key[1] - 1] += sg
    return (a1, a2, tuple(z))


def mweight(exps):
    t = [0, 0, [0] * N]
    for k, e in exps:
        w1, w2, wz = weight(k)
        t[0] += e * w1
        t[1] += e * w2
        for i in range(N):
            t[2][i] += e * wz[i]
    return (t[0], t[1], tuple(t[2]))


cert, keys, masses = hv.load_cert('../code_F/cert_P5_free_homog.json')
res = hv.verify(cert, keys, masses, N, flint_check=False, npts=0, quiet=True)
ring, Q, P, mult = res['ring'], res['Q'], res['P'], res['mult']
wQ = {mweight(ring.exps(m)) for m in Q}
print(f'homog certificate: Q has {len(Q)} monomials, coefficients {min(Q.values())}..{max(Q.values())}; '
      f'multidegrees of Q: {sorted(wQ)}')
hom = True
for rk, lam in mult.items():
    if not lam:
        continue
    prod = hp.mul2({ring.mono_from_exps(m): c for m, c in lam.items()}, P[rk])
    if {mweight(ring.exps(m)) for m in prod} != wQ:
        hom = False
        print('   not homogeneous of the multidegree of Q:', rk)
print('every nonzero lambda_r P_r is homogeneous of the multidegree of Q:', hom)
cnt = {}
for rk, lam in mult.items():
    cnt.setdefault(rk[0], set()).add(len(lam))
print('terms per equation:', {k: sorted(v) for k, v in cnt.items()}, '| D0 used:', bool(mult.get(('D0',))),
      '| total', sum(len(l) for l in mult.values()), '| max |c|', max(abs(c) for l in mult.values() for c in l.values()))
cert1, keys1, masses1 = hv.load_cert('../code_F/cert_P5_free.json')
mult1 = hv.multipliers(cert1, keys1, N)
deh = {}
for rk, lam in mult.items():
    d = {}
    for m, c in lam.items():
        m1 = frozenset((k, e) for k, e in m if k[0] not in ('sq', 's'))
        d[m1] = d.get(m1, 0) + c
    deh[rk] = {m: c for m, c in d.items() if c}
print('cert_P5_free.json = cert_P5_free_homog.json with masses 1 (multiplier by multiplier):', deh == mult1,
      '| masses-1 variables:', len(keys1))
print(json.dumps({'multidegree': [list(w[:2]) + list(w[2]) for w in sorted(wQ)]}))
