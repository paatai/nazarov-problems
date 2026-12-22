# Curated by Paata Ivanisvili
# Hostile audit A3 of N187, remark R3: clusters P_{n-1} and e^{iDx} P_{n-1}, D = K n, in L2(3I).  P_j = normalised Legendre polynomials on 3I.
# proj_j = orthogonal projection of P_j onto the second cluster.  Printed: max_j sup_I |proj_j| sqrt(D), mean_j sup_I |proj_j|^2 D, mean_j |proj_j|^2 K.
import numpy as np
def leg(n, x):
    P = np.zeros((n, len(x))); P[0] = 1
    if n > 1: P[1] = x
    for k in range(1, n-1): P[k+1] = ((2*k+1)*x*P[k]-k*P[k-1])/(k+1)
    return P*np.sqrt((2*np.arange(n)+1)/3)[:, None]
for K in (4, 8, 16):
    for n in (8, 32, 128):
        D = K*n; q, w = np.polynomial.legendre.leggauss(3*n+int(1.5*D)+200); x = 0.5+1.5*q; w = 1.5*w; P = leg(n, q)
        g = np.linspace(0, 1, 801); Pg = leg(n, (g-0.5)/1.5); C = (P*w)@(np.exp(-1j*D*x)*P).T; s = abs(C@(np.exp(1j*D*g)*Pg)).max(1)
        print('K=%2d n=%3d: max_j sup_I |proj_j| D^(1/2) = %.2f, mean_j sup_I |proj_j|^2 D = %.2f, mean_j ||proj_j||^2 K = %.2f' % (K, n, s.max()*D**.5, (s**2).mean()*D, (abs(C)**2).sum(1).mean()*K))
