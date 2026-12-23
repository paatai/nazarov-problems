# Curated by Paata Ivanisvili
"""Exact facts used in the addition (thickness products, dimensions, the family of Pisot numbers)."""
from fractions import Fraction as F
from math import log
def prod(a, b): return a * b / ((1 - 2 * a) * (1 - 2 * b))
for n, (a1, a2, b1, b2) in {'Q1': ('0.2808', '0.2818', '0.3769', '0.3779'), 'Q2': ('0.28077', '0.28079', '0.37608', '0.37610'), 'Q3': ('0.282565', '0.282605', '0.375490', '0.375520')}.items():
    a1, a2, b1, b2 = map(F, (a1, a2, b1, b2)); assert prod(a2, b2) < 1
    print(n, "thickness product from %.6f to %.6f; d_a+d_b >= %.5f; log b/log a from %.6f to %.6f" % (prod(a1, b1), prod(a2, b2), log(2) / log(1 / a1) + log(2) / log(1 / b1), log(b2) / log(a1), log(b1) / log(a2)))
# 1/a = (3+sqrt 17)/2 : 1/a lies in (1/0.28079, 1/0.28077):  g(x)=x^2-3x-2 changes sign there
g = lambda x: x * x - 3 * x - 2; h = lambda x: x ** 3 - 2 * x * x - x - 2
assert g(1 / F('0.28079')) < 0 < g(1 / F('0.28077')); assert h(1 / F('0.37610')) < 0 < h(1 / F('0.37608')); print("both reciprocals of the two Pisot numbers lie in Q2")
# theta_n: x^n g(x)+1 has a sign change in (1/0.28079, (3+sqrt17)/2) for n>=6: at the left end x^n g(x)+1 <= x^6 g(x)+1 < 0
x = 1 / F('0.28079'); assert x ** 6 * g(x) + 1 < 0; print("x^6(x^2-3x-2)+1 at 1/0.28079: %.4f < 0" % float(x ** 6 * g(x) + 1), "; at n=5: %.4f" % float(x ** 5 * g(x) + 1))
p, q = F(10321, 10000) ** -40, F(10321, 10000) ** -31; assert F('0.282565') < p < F('0.282605') and F('0.37549') < q < F('0.37552'); print("Pourbarat's pair (%.7f, %.7f) and (0.2826, 0.3755) lie in Q3" % (p, q))
