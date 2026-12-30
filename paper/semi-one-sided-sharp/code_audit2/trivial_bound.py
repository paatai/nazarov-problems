# Curated by Paata Ivanisvili
# sigma_K <= (int w)^{1/2} (predict X_0 by 0): the trivial bound is uniform in K and in #K.
# When is the bound of Prop. 5.2 better?  w = e^lam, lam = 2M/l on an arc of measure l, normalised.
import numpy as np
for M in (1.0, 3.0):
    for l in (0.3, 0.1, 0.03, 0.01, 0.003):
        lam_hi = 2*M/l - 2*M; lam_lo = -2*M
        triv = 0.5*np.logaddexp(np.log(l)+lam_hi, np.log(1-l)+lam_lo)
        print('M=%.1f l=%.3f  log of trivial bound (int w)^(1/2) = %8.2f ;  1/2 int lam^+ = %.2f' % (M, l, triv, 0.5*l*lam_hi))
