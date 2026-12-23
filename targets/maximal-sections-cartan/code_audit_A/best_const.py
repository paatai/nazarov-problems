# Curated by Paata Ivanisvili
# Best constants of Lemma 6 (numerical): largest eigenvalue of -l_m(g_j g_k), j,k <= J odd.  m = 1: matrix elements int_0^1 P_j P_k s^{-2} ds by Gauss quadrature (exact for polynomials).
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.special import eval_gegenbauer, eval_legendre
from lemma6_f import lamf
def lams(m,K):
    d=3*m+2; P=[1.0,0.0]; Q=[0.0,1.0]
    for q in range(1,K): P.append(-q*P[q-1]/(q+d-2)); Q.append(((2*q+d-2)*P[q]-q*Q[q-1])/(q+d-2))
    return Q
for J in (41,101,201,401,801):
    js=np.arange(1,J+1,2); Q=lams(1,3*J+3); lam=np.array([Q[3*j] for j in js]); c=9*js*(js+1)/4-lam**2; x,w=leggauss(J+5); x=(1+x)/2; w=w/2
    G=np.array([lam[i]/np.sqrt(c[i])*np.sqrt(2*j+1)*eval_legendre(j,x)/x*np.sqrt(w) for i,j in enumerate(js)]); print('m=1, J=%d: %.6f'%(J,np.linalg.eigvalsh(G@G.T)[-1]))
