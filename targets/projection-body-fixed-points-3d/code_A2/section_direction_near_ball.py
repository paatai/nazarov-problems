# Curated by Paata Ivanisvili
import numpy as np, sys
from section_direction import maxR
from mean_width_ratio import poly, zvol, sphere, minwidth
r = np.random.default_rng(int(sys.argv[1]))
S = sphere(160); S = S[S[:, 2] > 0]
for t in range(int(sys.argv[2])):
    eps = [0.0, 0.05, 0.1, 0.2, 0.35][t % 5]
    C = r.normal(size=(3, 3)); C /= np.linalg.norm(C, axis=1, keepdims=True)
    rad = 1+eps*((S@C.T)**4*r.normal(size=3)).sum(1)
    V = S*rad[:, None]
    P, vol, N = poly(V)
    hK = lambda u: (u@P.T).max(1); hM = lambda u: np.abs(u@N.T).sum(1)
    w = minwidth(hK); S4 = minwidth(hM); rhs = S4**3/(w**3*vol); mr, mn = maxR(V)
    print("eps=%.2f max4R=%.4f RHS=%.4f P=%.4f min4R=%.4f %s" % (eps, mr, rhs, zvol(N)/vol**2, mn, '' if mr >= rhs-1e-3 else '<<<'), flush=True)
