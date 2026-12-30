# Curated by Paata Ivanisvili
"""c(1) < 0.18 (Remark 6.2 of zygmund-union-three-sums): explicit coefficients, midpoint rule with a bound for the error.
For normalized alpha, beta and w = sign Re(alpha conj(beta)) we have ||alpha-w beta||^2 = 2-2I, I = int |Re(alpha conj(beta))| dmu.
h = |Re(alpha conj(beta))| has the Lipschitz constant Lip <= 2 pi D sum|a| sum|b|, D = max|lambda-kappa|, so the error of the rule is <= Lip/(4m)."""
import numpy as np
L1 = np.array([-22, -12, -4, 0, 2, 28]); L2 = L1+1
a = np.array([-35, 60, 141, 440, 884, -30.]); b = np.array([-25, 47, 117, 879, 459, -26.])
d = [int(x-y) for x in L1 for y in L1 if x != y]; assert len(set(d)) == len(d)          # Lambda_1 is a B_2-set
assert not set(L1) & set(L2)
norm = np.sqrt((a**2).sum()*(b**2).sum()); m = 1 << 22; s = 0.
for c in range(0, m, 1 << 18):
    x = (np.arange(c, c+(1 << 18))+.5)/m
    s += np.abs(np.real((a @ np.exp(2j*np.pi*np.outer(L1, x)))*np.conj(b @ np.exp(2j*np.pi*np.outer(L2, x))))).sum()
I = s/m/norm; D = max(abs(int(x-y)) for x in L1 for y in L2); err = 2*np.pi*D*np.abs(a).sum()*np.abs(b).sum()/norm/(4*m)
print("I = %.6f, error at most %.1e, so ||alpha-w beta|| <= %.5f < 0.18" % (I, err, np.sqrt(2-2*(I-err))))
