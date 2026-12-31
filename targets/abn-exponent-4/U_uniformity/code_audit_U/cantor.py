# Curated by Paata Ivanisvili
# U12(b): Cantor type sets in both variables, finest pieces of length l with l*l = T_0, ratio m, n levels: T = T_0 4^n, E = log 1/delta (own exact program); for comparison an interval pair with the same T has E about pi T.
import math
from combs import E
def cantor(l, m, n):
    X = [0.]
    for k in range(n): X = X+[x+l*m**k*(m-1) for x in X]
    return sorted((x, x+l) for x in X)
for m, T0 in ((3, 4.), (4, 2.)):
    out = []
    for n in range(3): l = math.sqrt(T0); out.append((T0*4**n, round(E(cantor(l, m, n), cantor(l, m, n)), 3)))
    print(f'ratio {m}: (T, E) =', out, flush=True)
