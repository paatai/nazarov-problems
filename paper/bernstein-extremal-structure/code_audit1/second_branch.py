# Curated by Paata Ivanisvili
# Second branch of  L sin v sinh u = x^p : prescribed L > L_0, v -> 0 (Theorem 1.4(iii)); evidence only.
# Continuation in L with the solver of solve_eq.py.  Also a scan of L down to L_0.
import sys
import numpy as np
from solve_eq import Solver, alternation

h = float(sys.argv[1]) if len(sys.argv) > 1 else 0.08
for p, Ls in ((1.0, [6, 3, 1.5, 1.0, 0.8, 0.7, 0.6, 0.55, 0.52, 0.5]),):
    s = abs(np.sin(np.pi * p / 2))
    q = p / 2 if p < 2 else p - 1
    S = Solver(p, h, 10 ** (-7.0 / q), 19.0)
    x = S.x
    L = Ls[0]
    a = np.sqrt(2 / (L * s)) * np.sin(np.pi * p / 4)
    v0 = lambda t: 1 / (1 / (a * t ** q) + L * np.sinh(t) / t ** p)
    g = (v0(np.exp(S.s + 1e-4)) - v0(np.exp(S.s - 1e-4))) / 2e-4
    for L in Ls:
        g1, l, nr = S.solve(g, np.log(L), +1, verbose="-v" in sys.argv)
        if not (np.isfinite(nr) and nr < 1e-4):
            print("L=%.4f: no convergence, res=%.1e" % (L, nr))
            break
        g = g1
        u, V, T = S.fields(g)
        pts = alternation(S, g, 4)
        print("p=%.1f L=%.4f res=%.1e max v/pi=%.5f at x=%.3f, min(u-x)=%.2e, y_j/pi = %s"
              % (p, L, nr, V.max() / np.pi, x[V.argmax()], (u - x).min(), " ".join("%.6f" % t for t in pts / np.pi)))
