"""Build the S_3-symmetric certificate from its base multipliers (orbit sums) and write cert_F3.json.

Base multipliers (kappa-form variables k_i = kappa_i, a_i, w_ij = w^i_j, z_i, d_i); for a base equation P and base
multiplier m, the certificate contains  sum_{p in S_3} T_p(m) * T_p(P),  where T_p substitutes index i -> p[i] in every
variable, T_p(K_0) = K_{p0}, T_p(D_0) = D_{p0}, T_p(L_01) = L_{p0 p1}, T_p(C_01) = C_{p0 p1}, C_ij = A_i s_i - A_j s_j.
"""
import itertools
import json
import sympy as sp
from sysd import I3, ORDERED, K_VARS, Cres, Kres, Lres, Dres, kap, a, z, d, W

k0, k1, k2 = kap
a0, a1, a2 = a
z0, z1, z2 = z
d0, d1, d2 = d
w01, w02, w10, w12, w20, w21 = [W[p] for p in [(0, 1), (0, 2), (1, 0), (1, 2), (2, 0), (2, 1)]]

BASE = {
    'K0': 2 * a0 * w10 + a1 * k1 / 2 + 2 * a1 * w01 + 2 * a1 * w21 + 2 * a1 * z1 + 4 * a1 + 2 * d0 - 2 * k1 * w12 - 8 * w12,
    'D0': 2 * (a0 + 8 * w01 + 4),
    'L01': 8 * (-a1 * k1 + 4 * d2 - 4 * k1 * w10 - 4 * k1 * w12 - 4 * k1 - 16 * w01 - 16 * w12 - 16 * w20 - 16),
    'C01': 2 * (a1 * k1 + 4 * a1 * w01 + 4 * a1 * w02 + 4 * a1 * w21 + 4 * a1 * z1 + 8 * a1 + 4 * d0 + 4 * k2 * w20
                + 16 * w01 * w12 + 16 * w02),
}


def T(p):
    s = {}
    for i in I3:
        s[kap[i]] = kap[p[i]]
        s[a[i]] = a[p[i]]
        s[z[i]] = z[p[i]]
        s[d[i]] = d[p[i]]
    for (i, j) in ORDERED:
        s[W[(i, j)]] = W[(p[i], p[j])]
    return s


def full_multipliers():
    lam = {}
    for p in itertools.permutations(I3):
        s = T(p)
        for name, m in BASE.items():
            mm = m.xreplace(s)
            if name == 'K0':
                lab = f'K{p[0]}'
            elif name == 'D0':
                lab = f'D{p[0]}'
            elif name == 'L01':
                lab = f'L{p[0]}{p[1]}'
            else:
                i, j = p[0], p[1]
                if i > j:
                    i, j, mm = j, i, -mm
                lab = f'C{i}{j}'
            lam[lab] = sp.expand(lam.get(lab, 0) + mm)
    return lam


if __name__ == '__main__':
    lam = full_multipliers()
    P = {f'K{i}': Kres(i) for i in I3}
    P.update({f'D{i}': Dres(i) for i in I3})
    P.update({f'L{i}{j}': Lres(i, j) for (i, j) in ORDERED})
    P.update({'C01': Cres(0, 1), 'C02': Cres(0, 2), 'C12': Cres(1, 2)})
    Q = sp.expand(sum(lam[n] * P[n] for n in lam))
    poly = sp.Poly(Q, *K_VARS)
    cf = poly.coeffs()
    neg = [c for c in cf if c < 0]
    print('Q: terms', len(cf), 'negative', len(neg), 'total degree', poly.total_degree(), 'Q(1..1) =',
          Q.subs({v: 1 for v in K_VARS}), 'min coeff', min(cf), 'max coeff', max(cf))
    for p in itertools.permutations(I3):
        assert sp.expand(Q.xreplace(T(p)) - Q) == 0
    print('Q is S_3-invariant')
    out = {
        'description': 'Certificate for Lemma F3 (kappa-form, constructor_D.md section 4): sum_r lambda_r P_r = Q.',
        'variables': [str(v) for v in K_VARS],
        'base_multipliers': {k: str(v) for k, v in BASE.items()},
        'multipliers': {k: str(sp.factor_terms(v)) for k, v in sorted(lam.items())},
        'Q_terms': [[list(m), str(c)] for m, c in zip(poly.monoms(), cf)],
    }
    json.dump(out, open('cert_F3.json', 'w'), indent=0)
    for k, v in sorted(lam.items()):
        print(k, ':', sp.factor_terms(v))
