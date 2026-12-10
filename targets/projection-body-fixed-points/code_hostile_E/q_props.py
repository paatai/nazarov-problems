"""Hostile auditor E: structural checks of Q = sum lambda_r P_r for cert_P4.json, and negative / mutation controls.

Imports only the auditor's own hv_cert.py.
"""
import sys
import random
from fractions import Fraction
from hv_cert import load, expand_sp, residuals, RingSP, SP, RingVal

path = sys.argv[1] if len(sys.argv) > 1 else '../code_E/cert_P4.json'
cert, N, theta = load(path)
names = cert['variables']
R, P, Q = expand_sp(cert, N, theta)
idx = {n: i for i, n in enumerate(names)}
print('Q monomials:', len(Q.d))

# 1. bigrading from diag(alpha, alpha, t): derived geometrically in the audit (Section 3)
bideg = {}
for l in range(1, N + 1):
    for b in 'sxywk':
        bideg[f'{b}{l}'] = (1, 0)
    bideg[f'v{l}'] = (0, 1)
    bideg[f'a{l}'] = (1, 1)
    bideg[f'e{l}'] = (1, 1)
bideg.update({'sq': (0, 1), 'z3': (0, 1), 'k0': (0, 1), 'a0': (2, 0), 'd0': (2, 0)})


def bd(m):
    return tuple(sum(m[idx[n]] * bideg[n][j] for n in names) for j in (0, 1))


qb = {bd(m) for m in Q.d}
print('bidegrees occurring in Q:', qb)
for r, p in P.items():
    bs = {bd(m) for m in p.d}
    assert len(bs) == 1, (r, bs)
print('every residual is bihomogeneous; bidegrees:', {r: bd(next(iter(p.d))) for r, p in sorted(P.items())})

# 2. S_3 invariance (permute the indices 1..N of all indexed variables)
import itertools
okperm = True
for perm in itertools.permutations(range(1, N + 1)):
    ren = {}
    for n in names:
        if n[-1].isdigit() and n not in ('z3', 'a0', 'd0', 'k0'):
            base, l = n[:-1], int(n[-1])
            ren[n] = f'{base}{perm[l-1]}'
        else:
            ren[n] = n
    pi = [idx[ren[n]] for n in names]
    Qp = {}
    for m, c in Q.d.items():
        e = [0] * len(names)
        for j, kk in enumerate(m):
            e[pi[j]] += kk
        Qp[tuple(e)] = c
    okperm &= (Qp == Q.d)
print('Q invariant under all permutations of the line indices:', okperm)


# 3. lowest-degree part
def mono(**kw):
    e = [0] * len(names)
    for n, kk in kw.items():
        e[idx[n]] = kk
    return tuple(e)


mindeg = min(sum(m) for m in Q.d)
Q3 = {m: c for m, c in Q.d.items() if sum(m) == mindeg}
claimed = {}
for (i, j) in [(1, 2), (1, 3), (2, 3)]:
    claimed[mono(a0=1, **{f'a{i}': 1, f'a{j}': 1})] = 16 * 568
    claimed[mono(d0=1, **{f'a{i}': 1, f'a{j}': 1})] = 16 * 244
for l in (1, 2, 3):
    claimed[mono(a0=1, **{f'a{l}': 1, f'e{l}': 1})] = 16 * 291
print('lowest total degree:', mindeg, '; Q_3 equals the printed formula 16(568 a0 sum a_i a_j + 291 a0 sum a_l e_l + 244 d0 sum a_i a_j):',
      Q3 == claimed)

# 4. pure monomials a_l^2 k_l^2 and a0^2 k0^2
for l in (1, 2, 3):
    print(f'coefficient of a{l}^2 k{l}^2:', Q.d.get(mono(**{f'a{l}': 2, f'k{l}': 2}), 0))
print('coefficient of a0^2 k0^2:', Q.d.get(mono(a0=2, k0=2), 0))
# which variables occur in Q, and monomials free of masses
occ = sorted({names[j] for m in Q.d for j, kk in enumerate(m) if kk})
print('variables occurring in Q:', len(occ), occ == sorted(names))
massidx = [idx[n] for n in ('sq', 's1', 's2', 's3')]
print('monomials of Q containing no mass:', sum(1 for m in Q.d if all(m[j] == 0 for j in massidx)))
# monomials using only variables that are guaranteed positive in the weakest setting a_l k_l > 0
for l in (1, 2, 3):
    only = [m for m in Q.d if all((kk == 0) or names[j] in (f'a{l}', f'k{l}') for j, kk in enumerate(m))]
    print(f'monomials in a{l}, k{l} only:', [(dict((names[j], kk) for j, kk in enumerate(m) if kk), Q.d[m]) for m in only])
only0 = [m for m in Q.d if all((kk == 0) or names[j] in ('a0', 'k0') for j, kk in enumerate(m))]
print('monomials in a0, k0 only:', [(dict((names[j], kk) for j, kk in enumerate(m) if kk), Q.d[m]) for m in only0])

# 5. prism family: Z = D_l = 0 (z3 = y = a_l = w = v = e = d0 = 0), C0 arbitrary, kappa0 = 0, kappa_l from c = 16 s_q A0
rng = random.Random(5)
ok5 = True
zero_vars = {'z3', 'd0', 'k0'} | {f'{b}{l}' for b in 'yawve' for l in (1, 2, 3)}
for _ in range(10):
    pt = {n: Fraction(0) for n in names}
    pt['a0'] = Fraction(rng.randint(1, 50), rng.randint(1, 9))
    for l in (1, 2, 3):
        pt[f'x{l}'] = Fraction(rng.randint(1, 50), rng.randint(1, 9))
        pt[f's{l}'] = Fraction(rng.randint(1, 50), rng.randint(1, 9))
    pt['sq'] = Fraction(rng.randint(1, 50), rng.randint(1, 9))
    A0 = pt['a0'] + 4 * sum(pt[f's{l}'] * pt[f'x{l}'] for l in (1, 2, 3)) + 4 * sum(
        theta[l - 1][m - 1] * pt[f's{l}'] * pt[f's{m}'] for l, m in [(1, 2), (1, 3), (2, 3)])
    c = 16 * pt['sq'] * A0
    for l in (1, 2, 3):
        Al = 4 * pt['sq'] * pt[f's{l}']
        Hl = pt[f'x{l}'] + sum(theta[l - 1][m - 1] * pt[f's{m}'] for m in (1, 2, 3) if m != l)
        pt[f'k{l}'] = c / (4 * Al) - 4 * Hl
    PV = residuals(RingVal(pt), N, theta)
    ok5 &= all(v == 0 for v in PV.values())
    qv = Fraction(0)
    for m, cf in Q.d.items():
        t = Fraction(cf)
        for j, kk in enumerate(m):
            if kk:
                t *= pt[names[j]] ** kk
        qv += t
    ok5 &= (qv == 0)
print('prism family (10 random rational points, kappa_l from c = 16 s_q A0): all residuals 0 and Q = 0:', ok5)
print('every monomial of Q contains a variable that vanishes on prisms:',
      all(any(kk and names[j] in zero_vars for j, kk in enumerate(m)) for m in Q.d))

# 6. negative and mutation controls
def verdict(Qx):
    cs = list(Qx.d.values())
    return bool(cs) and min(cs) >= 0


print('--- controls: (a) and (b) must say False; in (c) True means the certificate is insensitive to that perturbation '
      '(D multipliers have all coefficients <= 0, so D-residuals enter one-sidedly; for At1 the extra terms are absorbed '
      'by positive terms of Q), False that it detects it ---')
# (a) one multiplier coefficient changed by 1, for each equation
fails = []
for r in cert['multipliers']:
    if not cert['multipliers'][r]:
        continue
    c2 = {kk: [list(t) for t in vv] for kk, vv in cert['multipliers'].items()}
    c2[r][0][1] = int(c2[r][0][1]) + 1
    cc = dict(cert, multipliers=c2)
    _, _, Qx = expand_sp(cc, N, theta, P)
    fails.append(verdict(Qx))
print('one coefficient of lambda_r changed by +1 (each of the 20 r): any still verifies?', any(fails))
# (b) one multiplier dropped
fails = []
for r in cert['multipliers']:
    c2 = dict(cert['multipliers'])
    c2[r] = []
    cc = dict(cert, multipliers=c2)
    _, _, Qx = expand_sp(cc, N, theta, P)
    fails.append(verdict(Qx))
print('one multiplier dropped (each of the 20 r): any still verifies?', any(fails))


# (c) mutation of the system: perturb one residual by a small term that a plausible slip would produce
def mutated(rname, delta_fn):
    P2 = dict(P)
    P2[rname] = P[rname] + delta_fn(R)
    _, _, Qx = expand_sp(cert, N, theta, P2)
    return verdict(Qx)


tests = {
    'D0: 16 s_q^2 zeta0 -> 17 s_q^2 zeta0': ('D0', lambda R: R.var('sq') * R.var('sq') * (R.var('a0') + R.var('d0'))),
    'D0: 16 s_q^2 zeta0 -> 15 s_q^2 zeta0': ('D0', lambda R: -1 * R.var('sq') * R.var('sq') * (R.var('a0') + R.var('d0'))),
    'L0_1: drop 4 v1 y1 (factor alpha_1 xi_1)': ('L0_1', lambda R: 4 * R.var('v1') * R.var('y1')),
    'Lp1: h_W(e3) without d0': ('Lp1', lambda R: R.var('d0')),
    'Le1: e1 -> 2 e1': ('Le1', lambda R: -1 * R.var('e1')),
    'At1: 4 A0 A1 -> 3 A0 A1 (only the a0 a1 part)': ('At1', lambda R: R.var('a0') * R.var('a1')),
    'D1: drop theta s_m^2 zeta_m for m = 2 (e2 part)': ('D1', lambda R: -16 * R.var('s2') * R.var('s2') * R.var('e2')),
    'C1: A1 sigma1 -> A1 sigma1 + a1 k1': ('C1', lambda R: -1 * R.var('a1') * R.var('k1')),
}
for name, (rn, fn) in tests.items():
    print(f'mutation {name}: certificate still gives Q >= 0?', mutated(rn, fn))
