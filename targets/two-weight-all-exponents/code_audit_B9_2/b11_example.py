# Curated by Paata Ivanisvili
# The pair of Proposition B11 of constructor_B4.md, n = 2, N = 3: sigma = sum_{j=1}^K K^-1 4^{3j} delta_{2^j e_2}, w = sum_{k=1}^K 4^k delta_{2^-k e_1}.  R_1 has the norm ~ K^{1/2}.
# Local tests over all squares R that contain sigma- and w-points (then R contains 2^j e_2, j <= j2, and 2^-k e_1, k >= k1): with indicators only, and with span{1,x_1}.
import numpy as np
from local_tests import top
for K in (4, 8, 16, 32, 64):
    j = np.arange(1, K+1); k = np.arange(1, K+1); y = 2.**j; x = 2.**-k; s = 4.**(3*j)/K; w = 4.**k; Ker = x[:, None]/(x[:, None]**2+y[None]**2)**1.5
    A = np.sqrt(w)[:, None]*Ker*np.sqrt(s); N2 = np.linalg.norm(A, 2)**2; ind = both = 0
    for j2 in range(1, K+1):
        for k1 in range(1, K+1):
            a, b = slice(0, j2), slice(k1-1, K); T1 = Ker[b, a] @ s[a]; S1 = w[b] @ Ker[b, a]; S2 = (w[b]*x[b]) @ Ker[b, a]
            t = (w[b]*T1**2).sum()/s[a].sum(); d1 = (s[a]*S1**2).sum()/w[b].sum(); d2 = top(*[np.array([v]) for v in ((s[a]*S1*S1).sum(), (s[a]*S1*S2).sum(), (s[a]*S2*S2).sum(), w[b].sum(), (w[b]*x[b]).sum(), (w[b]*x[b]**2).sum())])[0]
            ind = max(ind, t, d1); both = max(both, t, d2)
    print('K = %2d: ||T||^2 = %7.3f;  tests on indicators: %.3f, quotient %.2f;  tests on 1_R and x_1 1_R: %7.3f, quotient %.4f' % (K, N2, ind, N2/ind, both, N2/both))
