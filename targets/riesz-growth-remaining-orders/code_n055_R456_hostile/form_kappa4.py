# Curated by Paata Ivanisvili
# Input [V], part (a), of R6, Lemma 2.1: for the field |x|^{-4}x, s > 5, every d > s:  2 B(nu) >= eta int int (|x||x'|)^{-2}|x-x'|^{1-s}, eta = 1 - 4/(s-1).
# In multipliers (line Re z = m = (s+3)/2, mu_0 = s-1-m = (s-5)/2):  2 Re[(mu_0 - i xi) G_l(m+i xi)]/(s-1) >= eta G_l((s-1)/2 + i xi)  for all l, xi.
# G_l(z) = Gam((l+z)/2) Gam((l+s-1-z)/2) / [Gam((l+d-z)/2) Gam((l+d+1-s+z)/2)].
import numpy as np
from scipy.special import loggamma
xi = np.concatenate([np.logspace(-4, 1, 400), np.linspace(10, 200, 1500), np.logspace(np.log10(200), 4, 200)])
def lG(l, z, d, s): return loggamma((l+z)/2)+loggamma((l+s-1-z)/2)-loggamma((l+d-z)/2)-loggamma((l+d+1-s+z)/2)
worst = {}
for d in (7, 8, 10, 15, 20, 30, 50, 100, 300):
    w = (9, 0, 0, 0)
    for s in sorted(set([5.05, 5.5, 6, 7, 8, 12, d/2, d-3, d-2, d-1.5])):
        if not 5 < s < d-0.99: continue
        for l in (0, 1, 2, 3, 5, 8, 13, 30, 80):
            m = (s+3)/2; r = 2*(((s-5)/2-1j*xi)*np.exp(lG(l, m+1j*xi, d, s)-lG(l, (s-1)/2+1j*xi, d, s))).real/(s-1); q = r/(1-4/(s-1)); i = q.argmin()
            if q[i] < w[0]: w = (q[i], s, l, xi[i])
    print('d = %3d: min over s, l, xi of (left side)/(eta * energy multiplier) = %.6f at s = %.2f, l = %d, xi = %.3g  (needed >= 1)' % (d, *w))
