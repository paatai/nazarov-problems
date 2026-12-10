"""Find (LP, floating point) and then verify EXACTLY a symmetric certificate in the c-free basis
   {Dst_i, L_ij, K_i, C_ij}  (see lp_basis.py), multipliers of degree <= 2.
Writes cert_red_sym.txt with the multipliers (one representative per S_3-orbit and the full list) and Q.
"""
import sys
from fractions import Fraction
import numpy as np
import sympy as sp
from system import *
from lp_basis import main as lpmain, basis_eqs

deg = int(sys.argv[1]) if len(sys.argv) > 1 else 2
use = sys.argv[2] if len(sys.argv) > 2 else 'Dst,L,K,C'
names, gens, orbits, x = lpmain(deg, use)
B = basis_eqs()
for (i, j) in PAIRS:
    if i > j and f'C{j}{i}' in B:
        B[f'C{i}{j}'] = -B[f'C{j}{i}']
big = np.abs(x).max()
nzo = [o for o in range(len(x)) if abs(x[o]) > 1e-9 * big]
small = min(abs(x[o]) for o in nzo)
mult = {n: sp.Integer(0) for n in names}
reps = []
for o in nzo:
    q = Fraction(x[o] / small).limit_denominator(16)
    qq = sp.Rational(q.numerator, q.denominator)
    reps.append((orbits[o][0], qq))
    for (n, m) in orbits[o]:
        mon = sp.Integer(1)
        for g, e in zip(gens, m):
            mon *= g**e
        mult[n] += qq * mon
Q = sp.expand(sum(mult[n] * B[n] for n in names))
P = sp.Poly(Q, *gens)
cf = P.coeffs()
neg = [c_ for c_ in cf if c_ < 0]
print('Q terms:', len(cf), ' negative coefficients:', len(neg), ' min coeff:', min(cf), ' Q==0:', Q == 0)
ok = (not neg) and Q != 0
with open('cert_red_sym.txt' if ok else 'FAILED_cert_red_sym.txt', 'w') as f:
    if ok:
        f.write('# EXACTLY VERIFIED certificate (c-free basis, S_3-symmetric): sum_r lambda_r * P_r = Q, all coefficients of Q >= 0\n')
    else:
        f.write('# NOT A CERTIFICATE (exact verification FAILED: %d negative coefficients in Q)\n' % len(neg))
    f.write('# Basis P_r: Dst_i (=D*_i), L_ij, K_i (=A_i - E_i), C_ij (=A_i sigma_i - A_j sigma_j, C_ji=-C_ij); see lp_basis.py\n')
    f.write('# orbit representatives (equation, monomial, coefficient):\n')
    for (n, m), qq in reps:
        mon = '*'.join(f'{g}^{e}' if e > 1 else f'{g}' for g, e in zip(gens, m) if e) or '1'
        f.write(f'#   {n}: {qq} * {mon}\n')
    for n in names:
        f.write(f'lambda[{n}] = {sp.expand(mult[n])}\n')
    f.write(f'# Q ({len(cf)} terms) =\n{Q}\n')
print('EXACTLY VERIFIED' if ok else 'NOT VERIFIED')
