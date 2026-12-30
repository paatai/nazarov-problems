# Curated by Paata Ivanisvili
# Admissible explicit functions T = min( sqrt(q_m), a w_min, b (w_min + w_2) ) (w_min, w_2: the two smallest coordinates; a minimum of
# concave functions). Best values over (a,b): lower bounds for h_{m,d}, floating point. To test "best m" for d = 9, 11, 12, 13.
import numpy as np
from scipy.stats import qmc
def sample(m, logn, seed):
    u = np.sort(qmc.Sobol(m, seed=seed).random_base2(logn), axis=1); w = np.diff(np.c_[np.zeros(len(u)), u, np.ones(len(u))], axis=1); return np.sort(w, axis=1)
for d, ms in ((9, (3, 4)), (10, (3, 4, 5)), (11, (4, 5)), (12, (4, 5)), (13, (5, 6))):
    row = []
    for m in ms:
        k = d-m; w = sample(m, 17, 5); r = np.sqrt((1-(w**2).sum(1))/2); w1, w2 = w[:, 0], w[:, 0]+w[:, 1]; best = (0, 0, 0)
        def q(a, b): T = np.minimum(r, np.minimum(a*w1, b*w2)); return k/(k+1)*(T**(k+1)).mean()/(T**k).mean()
        A = np.r_[np.geomspace(4, 60, 22), 1e9]; B = np.r_[np.geomspace(1.5, 12, 22), 1e9]
        best = max((q(a, b), a, b) for a in A for b in B)
        for _ in range(3): best = max([best]+[(q(best[1]*x, best[2]*y), best[1]*x, best[2]*y) for x in np.linspace(.93, 1.07, 9) for y in np.linspace(.93, 1.07, 9)])
        row.append('m=%d: %.5f (a=%.3g, b=%.3g)' % (m, *best))
    print('d=%d ' % d, '   '.join(row), flush=True)
