# Curated by Paata Ivanisvili
# Two-valued weights (mu = l chi_E dm, E = union of arcs, mass M = l|E|) and far blocks K = {A+1,...,A+s}: log cost against log D(M,s).
# Ball arithmetic (python-flint), precision chosen from l.
import sys, math
from flint import ctx
from model import log_coeffs, delta_from_log, gram, cost_of, logP
sys.path.insert(0, '.')
from random_test import logD
cases = [([(0.0, 0.1)], 20.0), ([(0.0, 0.1)], 40.0), ([(0.0, 0.05), (0.37, 0.42)], 30.0), ([(0.0, 0.02), (0.3, 0.32), (0.61, 0.63), (0.8, 0.84)], 40.0)]
for arcs, l in cases:
    beta = sum(b - a for a, b in arcs); M = l * beta
    for s in (2, 5, 10, 20, 40):
        for A in (0, s, 4 * s, 16 * s):
            Q = A + s; ctx.prec = int(200 + 4 * l / math.log(2))
            d = delta_from_log(log_coeffs(Q, arcs=arcs, depth=l), Q); G = gram(d, Q)
            lc = cost_of(d, G, list(range(A + 1, A + s + 1)))
            print("arcs %s l = %g (M = %.2f) block of %2d at A = %4d: log cost %8.3f, log D(M,s) %8.3f, n+M %6.2f" % (arcs, l, M, s, A, lc, logD(M, s), s + M), flush=True)
