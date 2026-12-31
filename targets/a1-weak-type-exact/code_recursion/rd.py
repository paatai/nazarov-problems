# Curated by Paata Ivanisvili
"""Reader for the output file of grid_levels.c: nodes z, levels t (p = 1-t/Q), h = g-Q+(a+b)/2 and g = U(.,Q)."""
import numpy as np
def readgrid(fn):
    f = open(fn, 'rb'); n, K = np.fromfile(f, np.int32, 2); Q = np.fromfile(f, float, 1)[0]; z = np.fromfile(f, float, n); tk = np.fromfile(f, float, K+1); h = np.fromfile(f, float, n*n).reshape(n, n)
    return dict(n=n, K=K, Q=Q, z=z, tk=tk, h=h, g=Q-(z[:, None]+z[None, :])/2+h)
