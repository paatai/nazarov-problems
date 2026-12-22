# Curated by Paata Ivanisvili
# Greedy adversary: for a fixed measure mu (total mass M) add, one after the other, the head position that increases the cost most.
# Question: does log(cost)/(n+M) stay bounded?  Usage: greedy.py case M nmax Q
import sys, math, time
import numpy as np
from flint import ctx
from model import *

case, M, nmax, Q = sys.argv[1], float(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
ctx.prec = 400
rng = np.random.default_rng(int(sys.argv[5]) if len(sys.argv) > 5 else 1)
if case == "one": atoms = [(M, 0.0)]
elif case == "two": atoms = [(M / 2, 0.0), (M / 2, 0.31830988)]
elif case == "geo":                                  # masses 2^-i at geometrically converging points
    J = 6; w = np.array([2.0 ** -i for i in range(J)]); w *= M / w.sum(); atoms = [(float(w[i]), 0.4 ** (i + 1)) for i in range(J)]
elif case == "rand":
    J = int(sys.argv[6]); w = rng.dirichlet(np.ones(J)) * M; atoms = [(float(a), float(x)) for a, x in zip(w, rng.uniform(0, 1, J))]
elif case == "scales":                               # atoms of equal mass at 2^-i, i = 1..J
    J = int(sys.argv[6]); atoms = [(M / J, 2.0 ** -(i + 1)) for i in range(J)]
t0 = time.time()
d = delta_from_log(log_coeffs(Q, atoms=atoms), Q); G = gram(d, Q)
print("case %s, mass M = %g, atoms %d, Q = %d, log ||delta|| up to Q: %.3f (limit M), %.1f s" % (case, M, len(atoms), Q, logP(d), time.time() - t0), flush=True)
H = Head(d, G); rows = []
for n in range(1, nmax + 1):
    best = None
    for k in range(1, Q + 1):
        if k in H.K: continue
        c2 = float(H.gain(k)[0])
        if best is None or c2 > best[0]: best = (c2, k)
    lc = H.add(best[1]); rows.append((n, lc))
    print("n = %2d: added k = %4d, log cost = %8.4f, log cost/(n+M) = %.4f, dense block of n: %.4f" % (n, best[1], lc, lc / (n + M), cost_of(d, G, range(1, n + 1))), flush=True)
print("head (sorted):", sorted(H.K))
