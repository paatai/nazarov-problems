# Curated by Paata Ivanisvili
# Light piece at 0 in the middle of a gap 2h (h = 1) between two long intervals of length b: exact factor X_S(0) against the factors of T5 and T9.
import math
from martin import Martin
print('Curated by Paata Ivanisvili')
for b in (10., 100., 1000., 10000.):
    x = float(Martin([(-1-b, -1.), (1., 1+b)]).X([0.])[0]); print(f'b = {b:g}, h = 1, h_L = 2: X_S(0) = {x:.4g}, X_S(0)/(b/log b) = {x/(b/math.log(b)):.3f}; factor of T5 = {1+b:g}; factor of T9 = {(1+b/2)*math.sqrt(1+b):.4g}')
