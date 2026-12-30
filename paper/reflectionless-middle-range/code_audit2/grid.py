# Curated by Paata Ivanisvili
# Dense grid: smallest normalized eigenvalue and its largest relative change between neighbours (no narrow negative region between the points).
import numpy as np
from mat import matrix, normal
def ev(mode, A, O, s):
    a, o = A.ravel(), O.ravel(); return np.concatenate([normal(matrix(np.full(len(a[i:i+20000]), s), mode, a[i:i+20000], o[i:i+20000])[0]) for i in range(0, len(a), 20000)]).reshape(A.shape)
om = np.linspace(0, np.pi, 315); tot = 0
for mode, lo, hi, name in (('x', -7, -.6, 'about x, log rho in [-7,-0.6]'), ('o', -7, -.5, 'about 0, log|p| in [-7,-0.5]'), ('o', -.5, 7, 'about 0, log|p| in [-0.5,7], without rho < 0.3')):
    la = np.arange(lo, hi+.005, .01); A, O = np.meshgrid(np.exp(la), om, indexing='ij'); P = []
    for s in (1.333, 1.345, 1.3565, 1.3665, 1.378, 1.39, 1.4):
        if hi == 7: r = np.sqrt(1-2*A*np.cos(O)+A*A); B = np.where(r < .3, 3., A); e = ev(mode, B, O, s); e[r < .3] = np.nan
        else: e = ev(mode, A, O, s)
        P.append(e); tot += e.size
    P = np.array(P); q = lambda x, y: np.nanmax(np.abs(x-y)/np.minimum(x, y))
    print('%-48s min %.3e; largest relative change between neighbours: radial %.3f, angle %.3f, s %.3f' % (name, np.nanmin(P), q(P[:, 1:], P[:, :-1]), q(P[:, :, 1:], P[:, :, :-1]), q(P[1:], P[:-1])), flush=True)
print('points', tot)
