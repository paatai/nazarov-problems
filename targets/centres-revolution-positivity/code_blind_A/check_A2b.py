# Curated by Paata Ivanisvili
# Convergence of the LP value for contacts (0,pi) under refinement; and the minimizer's contact set (evidence only).
import numpy as np, re
src = open('check_A2.py').read().split("print('LP, contacts")[0].replace("for _ in range(200):", "for _ in range(1):")
exec(src)
for N in (720, 1440, 2880, 5760):
    v, h, th = lp([0, np.pi], N)
    c = th[(h > 1 - 1e-9)]
    up = c[(c > .05) & (c < np.pi - .05)]
    print(N, 'min J', v, ' N*min J', N * v, ' contact arc starts at', up.min() if len(up) else None)
for psi in (.02, .05, .1):
    print('psi', psi, 'min J', lp([psi, psi + np.pi], 2880)[0])
