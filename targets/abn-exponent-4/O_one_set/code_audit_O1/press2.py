# Curated by Paata Ivanisvili
# Refinement near the sharp case: combs with n teeth, s2 = .005, g = .05; |U|/(R|S|) for finer grids and other period ratios.
import sys, time
from limitproblem import report, solve
from rfun import Rfun
s2, g = .005, .05; R = Rfun(1-2*s2, s2, g); t0 = time.time()
for n, cells in ((14, 8), (14, 16), (14, 32), (28, 8), (28, 16)):
    row = []
    for fr in (.97, 1.0, 1.03, 1.06, 1.1):
        rho = fr*R; S = [(i*rho/n, i*rho/n+1/n) for i in range(n)]; u, b2, b1 = report(S, 1-s2, s2, g, h=1/(n*cells), W=.35); row.append(round(float(u/R), 4))
    print(f'n={n}, {cells} cells per tooth: |U|/(R|S|) for rho/R = .97, 1, 1.03, 1.06, 1.1: {row}   ({time.time()-t0:.0f} s, residual {solve.res:.0e})', flush=True)
