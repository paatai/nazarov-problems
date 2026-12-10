"""Average the certificate cert_raw.json over S_3 (permutations of the indices 0,1,2) and verify the average exactly.
Equation labels: K_i, L_ij, D_i, C_ij (= A_i sigma_i - A_j sigma_j, ordered pair; C_ji = -C_ij).
Output: cert_F3_sym.json  (multipliers of K_i, L_ij, D_i, and of C_ij for i<j), and a short report.
"""
import itertools
import json
import sympy as sp
from sysd import I3, ORDERED, K_VARS, Cres, Kres, Lres, Dres, kap, a, z, d, W

raw = json.load(open('cert_raw.json'))
loc = {str(v): v for v in K_VARS}
lam = {k: sp.sympify(v, locals=loc) for k, v in raw.items()}


def perm_sub(p):
    """substitution x -> p.x : variable with index i is replaced by the variable with index p[i]."""
    s = {}
    for i in I3:
        s[kap[i]] = kap[p[i]]
        s[a[i]] = a[p[i]]
        s[z[i]] = z[p[i]]
        s[d[i]] = d[p[i]]
    for (i, j) in ORDERED:
        s[W[(i, j)]] = W[(p[i], p[j])]
    return s


# certificate as dict label -> multiplier, with labels ('K',i), ('L',i,j), ('D',i), ('C',i,j)
cert = {}
for i in I3:
    cert[('K', i)] = lam[f'K{i}']
    cert[('D', i)] = lam[f'D{i}']
for (i, j) in ORDERED:
    cert[('L', i, j)] = lam[f'L{i}{j}']
cert[('C', 0, 1)] = lam['C01']
cert[('C', 0, 2)] = lam['C02']

avg = {}
for p in itertools.permutations(I3):
    s = perm_sub(p)
    for lab, mult in cert.items():
        newlab = (lab[0],) + tuple(p[t] for t in lab[1:])
        # the identity sum lam_r(x) P_r(x) = Q(x) becomes, after x -> p.x, sum lam_r(p.x) P_{p r}(x) = Q(p.x)
        val = mult.xreplace(s)
        if newlab[0] == 'C' and newlab[1] > newlab[2]:
            newlab = ('C', newlab[2], newlab[1])
            val = -val
        avg[newlab] = avg.get(newlab, 0) + val / 6
avg = {k: sp.expand(v) for k, v in avg.items()}

P = {}
for i in I3:
    P[('K', i)] = Kres(i)
    P[('D', i)] = Dres(i)
for (i, j) in ORDERED:
    P[('L', i, j)] = Lres(i, j)
for (i, j) in [(0, 1), (0, 2), (1, 2)]:
    P[('C', i, j)] = Cres(i, j)
Q = sp.expand(sum(avg[k] * P[k] for k in avg))
poly = sp.Poly(Q, *K_VARS)
neg = [c for c in poly.coeffs() if c < 0]
print('symmetrized: Q terms', len(poly.coeffs()), 'negative', len(neg), 'deg', poly.total_degree(),
      'Q(1..1)=', Q.subs({v: 1 for v in K_VARS}))
# invariance check of Q
for p in itertools.permutations(I3):
    assert sp.expand(Q.xreplace(perm_sub(p)) - Q) == 0
print('Q is S_3-invariant')
out = {'_'.join(map(str, k)): str(sp.factor_terms(v)) for k, v in sorted(avg.items(), key=lambda t: str(t[0]))}
json.dump(out, open('cert_F3_sym.json', 'w'), indent=1)
for k, v in out.items():
    print(k, ':', v)
