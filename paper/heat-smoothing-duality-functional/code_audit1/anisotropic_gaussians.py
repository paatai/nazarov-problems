# Curated by Paata Ivanisvili
# n=2, R = product of centred real Gaussians with variances v1, v2: Theorem 1.1 is strict if v1 != v2
from math import log
for v1, v2, s in ((1, 1, 1), (1, 4, 1), (.1, 10, 1)):
    left = log(1+s/v1)+log(1+s/v2); K = 1/(4*v1)+1/(4*v2); print(v1, v2, "mean S - S_0 = %.4f, n log(1+4 s K/n) = %.4f" % (left, 2*log(1+4*s*K/2)))
