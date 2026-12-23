# Curated by Paata Ivanisvili
"""Addition to hostile audit A: the pair (theta, rho) and five further pairs of Pisot numbers (1/a, 1/b), slab method (interval_rect.cpp, exact integers).
The two roots are enclosed by bisection in rational arithmetic; the slab method is run for the rectangle [A,A+1]x[B,B+1]/10^12 that contains (a,b).
Pisot property: every listed polynomial is monic with integer coefficients and non-zero constant term, has exactly one root of modulus > 1, and the others have
modulus < 1 (moduli printed, floating point).  Such a polynomial is irreducible.  Irrationality of log b/log a: powers of a Pisot number have the same degree
as the number, so pairs of different degrees are independent; for the only pair of equal degrees (3,3) the discriminants -4*179 and -4*59 show that the fields differ.
usage: python3 further_pairs.py"""
import os, subprocess, tempfile
from fractions import Fraction as F
import numpy as np
here = os.path.dirname(os.path.abspath(__file__)); exe = tempfile.mkdtemp() + '/interval_rect'
subprocess.check_call(['g++', '-O2', '-o', exe, here + '/interval_rect.cpp']); N = 10 ** 12
f = lambda c, x: sum(k * x ** (len(c) - 1 - i) for i, k in enumerate(c))
def root(c, lo, hi):
    lo, hi = F(lo), F(hi); assert f(c, lo) < 0 < f(c, hi)
    for _ in range(120):
        m = (lo + hi) / 2
        if f(c, m) < 0: lo = m
        else: hi = m
    return lo, hi
def disc3(c): _, b, c1, d = c; return b * b * c1 * c1 - 4 * c1 ** 3 - 4 * b ** 3 * d - 27 * d * d + 18 * b * c1 * d
rho, th = (1, -2, -1, -2), (1, -3, -2)
assert disc3(rho) == -4 * 59 and disc3((1, -3, -1, -3)) == -4 * 179
for p, q in ((th, rho), ((1, -3, -1, -3), rho), ((1, -4, 1, 3, -2), rho), ((1, -3, -2, 0, 2), rho), (th, (1, -2, -2, 0, 2)), ((1, -5, 6, -3), (1, -2, -2, 0, 2))):
    (x1, x2), (y1, y2) = root(p, '3.4', '3.6'), root(q, '2.6', '2.7'); A, B = int(N / x2), int(N / y2); assert F(A, N) < 1 / x2 < 1 / x1 < F(A + 1, N) and F(B, N) < 1 / y2 < 1 / y1 < F(B + 1, N)
    o = subprocess.run([exe, str(A), str(A + 1), str(B), str(B + 1), str(N), '4000', '0.30119421', '3.33'], capture_output=True, text=True).stdout.strip()
    ok = o.endswith(' VERIFIED') and 'NOT' not in o
    print('1/a: %-20s = %.8f (other roots <= %.4f)   1/b: %-18s = %.8f (other roots <= %.4f)   (1/a-2)(1/b-2) = %.5f   %s, C_a+C_b contains [1-h,1+h], h = %s'
          % (p, float(x1), sorted(abs(np.roots(p)))[-2], q, float(y1), sorted(abs(np.roots(q)))[-2], float((x1 - 2) * (y1 - 2)), 'VERIFIED' if ok else 'NOT VERIFIED', o.split('h=')[-1].split(':')[0]))
