# Curated by Paata Ivanisvili
# Lemma 6.1: compare with the true first Dirichlet eigenvalue of a cap (finite differences on the radial operator), Lemma 6.2 on random step functions
from lpcore import *
from scipy.linalg import eigh_tridiagonal
from scipy.optimize import brentq
for n,j in ((5,3.8317059702),(6,brentq(lambda t: math.tan(t)-t,4.4,4.6)),(4,pi)):
    for be in (.2,.4,.8,1.5,2.5):
        m=4000; t=(np.arange(m)+.5)*be/m; hh=be/m; p=n-2; e=np.sin((np.arange(m+1))*hh)**p; wgt=np.sin(t)**p; d=(e[:-1]+e[1:])/hh**2; d[-1]+=e[-1]/hh**2; o=-e[1:-1]/hh**2; s=1/np.sqrt(wgt); ev=eigh_tridiagonal(d*s*s,o*s[:-1]*s[1:],select='i',select_range=(0,0))[0][0]; print('n=%d beta=%.1f eigenvalue %.4f >= bound %.4f'%(n,be,ev,j*j/be**2-(n-1)*(n-2)/6),ev>=j*j/be**2-(n-1)*(n-2)/6-1e-2)
