# Curated by Paata Ivanisvili
import numpy as np
from mat import matrix, normal
for s0 in (1.401, 1.4015, 1.4018, 1.402, 1.4022, 1.403):
    R = np.exp(np.linspace(np.log(1.05), np.log(1e4), 3001)); bad = []; hb = []; hmin = (9,)
    for om in np.linspace(0, np.pi, 181):
        M, H = matrix(np.full(len(R), s0), 'o', R, np.full(len(R), om)); e = normal(M); b = e <= 0; bad += [(R[i], om) for i in np.flatnonzero(b)]; hb += [(R[i], om) for i in np.flatnonzero(H <= 0)]; i = np.argmin(H*R**1.54); hmin = min(hmin, (H[i]*R[i]**1.54, R[i], om))
    f = lambda L: '%d points, |p| in [%.3g, %.3g], angle <= %.3g' % (len(L), min(x[0] for x in L), max(x[0] for x in L), max(x[1] for x in L)) if L else 'none'
    print('s=%.4f  M not positive: %s | H <= 0: %s | min of H |p|^m = %.3e at |p| = %.3g, angle %.2g' % (s0, f(bad), f(hb), *hmin))
R = np.array([2.7, 1e2, 1e4, 1e8, 1e12]); 
for s0 in (1.4, 1.401, 1.402, 1.403):
    M, H = matrix(np.full(5, s0), 'o', R, np.zeros(5)); print('s=%.3f axis: H|p|^m' % s0, H*R**1.54, ' normalized', normal(M))
    w = np.stack([R**(1.54/2), R**(1.54/2), R**(3.54/2), R**(3.79/2)], 1); print('      smallest eigenvalue with the scaling of the paper', np.linalg.eigvalsh(M*w[:, :, None]*w[:, None, :])[:, 0])
