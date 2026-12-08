import numpy as np
from sh import *

def ejn_even(n, eps=1e-3, eps2=None):
    m = n // 2
    c = coef_sep(n, m, 'c', 1.0)
    # perturbation cos(n phi) Pbar_n^n: sign chosen so that it is positive at the crossings
    gr = Grid(n, nth=64, nph=128)
    th = gr.theta
    # crossing longitudes (2j+1)pi/(2m), value of Pbar_n^n cos(n phi) there
    val = pbar(n, np.cos(np.array([np.pi/2])))[n][0] * np.cos(n * np.pi / (2 * m))
    s = np.sign(val)
    c[n] += eps * s
    # pole: zonal perturbation, positive at both poles?  (P_n(1)>0, P_n(-1)=(-1)^n>0 for even n)
    if eps2 is None:
        eps2 = eps * 2.0 ** (-n) * 1e-3
    c[0] += eps2 * np.sign(pbar(n, np.array([1.0]))[0][0])
    return c

for n in [4, 6, 8, 10, 12, 14, 16]:
    m = n // 2
    c = ejn_even(n)
    grids = [Grid(n, nth=12 * n + 12), Grid(n, nth=20 * n + 20)]
    N, res = ncomp(c, n, grids)
    print(n, 'EJN m(m+1)=', m * (m + 1), 'count N=', N, res)
