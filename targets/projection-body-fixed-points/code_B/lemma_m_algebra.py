"""Symbolic check of the face-normal evaluation identities used for Lemma M (constructor_B.md, Section 9).

[col_n]:  c*H2 = |Pi K | E2|  with  Pi K|E2 = k*J2 D + X*[-e3,e3],  c = 4*a2*k,  a2 = |D| + 4 s1 d3,
          X = |A'| + 4 s1 H2 + sum_m |cos phi_m| |D_m|        (after the bookkeeping of Section 9)
          =>  (k - 4 H2) |D| = -4 d3 (|A'| + sum_m |cos phi_m||D_m|).
[np_n]:   Pi K|E2 = k*J2 D + X3*[-e3,e3] + X1*[-e1,e1],  c = 4*a2*k,
          a2 = |D| + 4 s1 d3 + 4 sq d1 + 4 s1 sq,  X3 = |A| + 4 s1 H2,  X1 = X1p + 4 sq H2
          =>  (k-4H2)(k|D| - 16 s1 sq H2) = -(4k d3|A| + 4k d1 X1p + 4 X1p|A| + 16 s1 H2 X1p + 16 sq H2 |A|).
"""
import json, os
import sympy as sp

k, H, D, d1, d3, s1, sq, A, X1p, Sm = sp.symbols('k H D d1 d3 s1 sq A X1p Sm', positive=True)
out = {}
# [col_n]
a2 = D + 4 * s1 * d3
X = A + 4 * s1 * H + Sm
eq = 4 * a2 * k * H - (k**2 * D + 4 * X * k * d3)          # c*H2 - |Pi K|E2|, must vanish
claim = k * ((k - 4 * H) * D + 4 * d3 * (A + Sm))           # k * [(k-4H)|D| + 4 d3 (|A'|+Sm)]
out['col_n_identity_residual'] = str(sp.simplify(eq + claim))
# [np_n]
a2 = D + 4 * s1 * d3 + 4 * sq * d1 + 4 * s1 * sq
X3 = A + 4 * s1 * H
X1 = X1p + 4 * sq * H
area = k**2 * D + 4 * X3 * k * d3 + 4 * X1 * k * d1 + 4 * X1 * X3
eq = area - 4 * a2 * k * H                                  # |Pi K|E2| - c*H2, must vanish
claim = (k - 4 * H) * (k * D - 16 * s1 * sq * H) + (4 * k * d3 * A + 4 * k * d1 * X1p + 4 * X1p * A
                                                   + 16 * s1 * H * X1p + 16 * sq * H * A)
out['np_n_identity_residual'] = str(sp.expand(eq - claim))
print(out)
json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'lemma_m_algebra.json'), 'w'), indent=1)
