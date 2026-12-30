# Curated by Paata Ivanisvili
# Numerical control of note_descent.md: the constant c_*, and the bound for E_1 for n = 1 (from n+1 = 2), m = 2, with a regularized kernel; not part of the proof.
import numpy as np
from math import gamma,pi
# (i) c_* : integral over a in R^m of (X^2+|a|^2)^(-(mn+m+1)/2) = c_* X^(-(mn+1))
from scipy.integrate import quad
for n,m in ((1,2),(2,2),(1,3),(2,3)):
    s=(m*n+m+1)/2; cs=pi**(m/2)*gamma(s-m/2)/gamma(s); om=2*pi**(m/2)/gamma(m/2)
    for X in (.3,1.7): v=om*quad(lambda r:r**(m-1)*(X*X+r*r)**(-s),0,np.inf)[0]; assert abs(v/(cs*X**(-(m*n+1)))-1)<1e-7
print('constant c_* : ok')
# (ii) T'(F) = c_* T(f) - E and the bound for E, n = 1 from n+1 = 2, m = 2: f = sum of bumps on (-1,1), J^* = (-1,1), direct quadrature
rng=np.random.default_rng(1); M=64; y=(np.arange(M)+.5)/M*2-1; h=2/M
f=np.exp(-((y-.2)/.25)**2)+.6*np.exp(-((y+.5)/.1)**2)
V=140; v=(np.arange(V)+.5)/V*2-1; k=2/V; worst=0; dif=0
eps=.12
for x in (-.7,.05,.9):
    Y1,Y2=np.meshgrid(y,y,indexing='ij'); X2=(x-Y1)**2+(x-Y2)**2+eps**2; w=np.outer(f,f)*h*h
    full=(w*(x-Y1)*X2**(-1.5)).sum()*pi**1*gamma(1.5)/gamma(2.5)
    for u in (-.95,0.,.8):
        a=(u-v)**2; A=np.add.outer(a,a).ravel(); tr=0; t2=0; E=0
        for i in range(0,M,8):
            Z=X2[i:i+8].ravel()[:,None]+A[None,:]; I=(Z**(-2.5)).sum(1)*k*k; tr+=(w[i:i+8].ravel()*(x-Y1[i:i+8]).ravel()*I).sum()
        s=1-abs(u); bd=(f*h/(np.abs(x-y)+s)).sum()**2; worst=max(worst,abs(full-tr)/bd)
print('largest |E_1|/(int f(y)(|x-y|+s)^(-1)dy)^2 = %.3f (bound with the explicit constant: %.3f)'%(worst,4*pi/2))
