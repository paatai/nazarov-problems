"""Addition of the audit (Section 7 of the report): the same iteration with one common number T of stages, for arbitrary a with sum a_j^2 <= 1.
Start weights a_j/4; after T stages the weights are theta a_j, theta = rho^{-T}/4, and the bad set has mass sum a_j^2 <= 16 rho^{2T} 2^{-4(3/2)^T}; ||F|| <= (24/c) rho^T.
Also: Proposition 6 violates the conclusion of Theorem 1 itself (the target lies in the logarithmic class), so (B) is needed there too."""
import numpy as np
for c in (1., .5):
    rho = 2+16/c**2; gam = 2*np.log(rho)/np.log(1.5); print('c=%.1f rho=%.0f gamma/2=%.2f' % (c, rho, gam/2))
    Ts = np.arange(1, 40); ls = -(np.log(16)+2*Ts*np.log(rho)-4*1.5**Ts*np.log(2)); q = [(T, l, np.log(24/c)+T*np.log(rho)-gam/2*np.log(l)) for T, l in zip(Ts, ls) if l > .7]
    print('   first T with mass bound < 1/2: %d; ln(bound of ||F||)-(gamma/2) ln ln(1/s) for T up to 39 lies in [%.1f, %.1f] (bounded, as claimed)' % (q[0][0], min(x[2] for x in q), max(x[2] for x in q)))
g = 14.26; n = np.arange(1, 400.); lr = (n+4)*np.log(2)+2*np.log(n)          # ln r_n
print('Prop. 6: sum (2r_n+1)(n/r_n)^2 (ln(e r_n/n))^gamma for gamma=14.26 converges: partial sums %s' % ['%.6e' % np.sum((3*n[:k]**2*np.exp(-lr[:k]))*(1+lr[:k]-np.log(n[:k]))**g) for k in (50, 100, 200, 399)])
