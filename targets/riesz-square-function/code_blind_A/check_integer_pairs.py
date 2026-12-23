"""Which INTEGER pairs (n,d), 1<n<d, are good?  Claim (report, section 3.1):
good  <=>  min(n,d-n)<=3, or d<=11, or (min(n,d-n),d) in {(4,12),(5,12),(4,13),(4,14),(4,15)}.
(1) grid test of the claim for d<=40;  (2) exact values used in the proof;
(3) (4,15), l=0:  f'(t)>0 with f = a(11/2)+a(13/2)+a(15/2)/2+a(2)+a(3)/2-a(3/2)-a(5/2), a(u)=arctan(t/u):
    the numerator of f' as a polynomial in X=t^2 has only positive coefficients (exact rational arithmetic).
"""
from fractions import Fraction as Fr
import numpy as np
from check_good_pairs import good, D0, theta, T

extra = {(4, 12), (5, 12), (4, 13), (4, 14), (4, 15)}
bad = []
for d in range(3, 41):
    for n in range(2, d):
        m = min(n, d - n)
        claim = m <= 3 or d <= 11 or (m, d) in extra
        if good(float(n), d, 25)[0] != claim or (D0(n, d) > 0) != claim:
            bad.append((n, d))
print("integer pairs d<=40 where grid test / sign of kappa / claim disagree:", bad)

inv = lambda *us: sum(c / Fr(u) for c, u in us)
h = Fr(1, 2)
print("(5,12): 2/7+2/9+2/11 - 2/3 =", inv((1, Fr(7, 2)), (1, Fr(9, 2)), (1, Fr(11, 2))) - Fr(2, 3))
for d in (12, 13, 14, 15):
    b = Fr(d - 4, 2)
    print(f"(4,{d}): 1/b+1/(b+1)+1/(2(b+2))+1/4-2/3 =", inv((1, b), (1, b + 1), (h, b + 2), (h, 2)) - Fr(2, 3))
print("d=11,s=11/2: 1/4+1/5+5/12-5/6 =", inv((1, 4), (1, 5), (Fr(5, 4), 3)) - Fr(5, 6))
print("kappa(5,13) =", 0.25 + 0.2 + 1/6 - 2/3, " kappa(4,16) =", D0(4, 16), " kappa(6,12) =", D0(6, 12))

terms = [(Fr(1), Fr(11, 2)), (Fr(1), Fr(13, 2)), (h, Fr(15, 2)), (Fr(1), Fr(2)), (h, Fr(3)), (Fr(-1), Fr(3, 2)), (Fr(-1), Fr(5, 2))]
def mul(p, q):
    r = [Fr(0)] * (len(p) + len(q) - 1)
    for i, x in enumerate(p):
        for j, y in enumerate(q): r[i + j] += x * y
    return r
num = [Fr(0)]
for i, (c, u) in enumerate(terms):
    p = [c * u]
    for j, (_, v) in enumerate(terms):
        if j != i: p = mul(p, [v * v, Fr(1)])
    num = [(num[k] if k < len(num) else 0) + (p[k] if k < len(p) else 0) for k in range(max(len(num), len(p)))]
print("(4,15): coefficients of the numerator of f' in powers of t^2:", [str(c) for c in num], " all positive:", all(c > 0 for c in num))

# l>=1 for these pairs: theta <= theta(a0;3,6) resp. theta(a0;4,4)
for l in range(1, 6):
    print(l, "max theta_l over the extra pairs:", max(theta(l, float(n), d).max() for n, d in extra))
s36 = [np.arctan(3 / np.sqrt(x * (x + 6))) for x in (.5, 1.5, 2.5)]
print("l>=2 bound:", sum(s36), "  l=1 bound minus pi/2:", np.arctan(3 / 7 ** .5) + np.arctan(.75), " < pi/2")
# (P4) t -> arctan(t/u)/arctan(t/v) increasing for u>v ; TP2 of Theta (observation only)
g = lambda y: y / ((1 + y * y) * np.arctan(y))
y = np.geomspace(1e-3, 1e4, 20000); print("(P4) g decreasing on the grid:", bool((np.diff(g(y)) < 0).all()))
