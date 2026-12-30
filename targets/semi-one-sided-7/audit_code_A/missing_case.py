# Curated by Paata Ivanisvili
# The case of extremal.py that the time limit had cut off.
from extremal import *
ctx.prec = 1000
K = [2**i for i in range(10)]; ar = cantor_arcs(6, (4, [0, 2])); tot = sum(b - a for a, b in ar)
report("Cantor set (base 4, digits 0,2, depth 6), K=2^i", coeffs_from_arcs([(a, b, 20 / tot) for a, b in ar], K[-1]), K)
