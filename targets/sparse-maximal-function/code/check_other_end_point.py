# Curated by Paata Ivanisvili
# Illustration, NOT used in the proof.  Section 7, (N1)(e): why the bound (7.2) has a second term with a logarithm.
# Stop Q'' = [0,1]; f = a unit mass very close to the end point e' = 1.  The mean over the true stop contains the mass, the mean over the
# interval between the cell centres does not.  G = 1_[0,1] - (unit mass).  (HG)_y is evaluated near the OTHER end point e = 0, at x = -d.
import numpy as np
for d in (1e-2, 1e-3, 1e-4, 1e-5, 1e-6):
    y = d/20; x = -d; s = 1e-7
    H1 = np.log(np.hypot(x, y)/np.hypot(x-1, y))/np.pi          # (H 1_[0,1])_y
    Hm = (x-(1-s))/((x-1+s)**2+y*y)/np.pi                       # (H of the unit mass)_y
    print('d = %.0e   |(HG)_y| = %.3f   without logarithm: 1   with logarithm: 1+log(1/d) = %.2f' % (d, abs(H1-Hm), 1+np.log(1/d)))
