# Curated by Paata Ivanisvili
# Side statements of the text: test t=3^{-1/2}, (p,q)=(2,3); theta=1+sqrt2, (1,2); excess 0.069; the bound of Section 2.
import numpy as np
from math import log
from own_counts import count, theta_bounds
print('t=3^{-1/2}, (2,3):', [(n, count([-3, 0, 1], 2, 3, n)[0], 31 ** n) for n in range(1, 5)], 'd_a+d_b=', log(2) / log(3) * (1 + 2 / 3), '(31 r)=', 31 / 27)
th = 1 + 2 ** .5
print('theta=1+sqrt2,(1,2): N_n r^n =', [round(count([-1, -2, 1], 1, 2, n)[0] * th ** (-2 * n), 5) for n in range(1, 8)], ' d_a+d_b=', log(2) / log(th) * 1.5)
print('excess on the curve (1,2) from Theorem 1: log8/log7-1 =', log(8) / log(7) - 1)
for m in range(2, 9):
    print(m, 'log(2^m)/log(2^m-1)-1 =', round(log(2 ** m) / log(2 ** m - 1) - 1, 6), '<= ', round(1 / ((2 ** m - 1) * log(2 ** m - 1)), 6))
