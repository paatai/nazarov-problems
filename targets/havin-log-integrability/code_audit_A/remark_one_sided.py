# Curated by Paata Ivanisvili
# Illustration for the remark "why two-sided": sizes of l_n(0) for symmetric and one-sided progressions with the same number of nodes; exact
from fractions import Fraction as Fr
from math import log
def mx(F):
    b = 0
    for n in F:
        a = 1; d = 1
        for l in F:
            if l != n: a *= -l; d *= n-l
        b = max(b, abs(Fr(a, d)))
    return b
print("Curated by Paata Ivanisvili")
for M in (7, 14, 28, 56):
    p = 4*M+1
    two = [4*p*k + (k*k) % p + 7 for k in range(-(2*M-1), 2*M, 2)]
    one = [4*p*k + (k*k) % p + 7 for k in range(1, 4*M, 2)]
    a, b = mx(two), mx(one)
    print("M = %3d: max|l_n(0)| two-sided %.3f,  one-sided %.3e  (log / (2M) = %.3f)" % (M, float(a), float(b), log(b)/(2*M)))
