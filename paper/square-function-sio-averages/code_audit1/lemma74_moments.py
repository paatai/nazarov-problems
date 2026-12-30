# Curated by Paata Ivanisvili
# Lemma 7.4 (1): the function k is smooth up to -1, 1, and int k_1 d sigma_s = (1/4) int M log(1-gamma^2) d sigma_s (Gauss-Jacobi quadrature).
import numpy as np
from scipy.special import roots_jacobi
for sv in (1.2,1.7,2.5,4.0):
    e=(sv-3)/2
    x,wt=roots_jacobi(80,e,e)                      # weight (1-x)^e(1+x)^e on [-1,1]
    f0=lambda g: np.sin(3*g)+g**2+np.exp(g)
    c0=(f0(x)*wt).sum()/wt.sum(); M=lambda g:f0(g)-c0
    y,wy=roots_jacobi(80,0,e); xi=(1+y)/2; wx=wy/2**(e+1)   # weight xi^e on [0,1]
    def k(g):
        if g<0:
            t=-1+(1+g)*xi; return (1-g)**(-(sv-1)/2)*(wx*M(t)*(1-t)**e).sum()
        t=1-(1-g)*xi; return -(1+g)**(-(sv-1)/2)*(wx*M(t)*(1+t)**e).sum()
    lhs=0.5*(np.array([g*k(g) for g in x])*wt).sum()
    # (1/4) int M log(1-g^2) w : derivative of int M (1-g^2)^e' in e'
    de=1e-4
    I=lambda ee: (lambda q:(M(q[0])*q[1]).sum())(roots_jacobi(80,ee,ee))
    rhs=0.25*(I(e+de)-I(e-de))/(2*de)
    print('s',sv,'int k_1',lhs,'(1/4) int M log',rhs,'k(-1),k(1)',k(-1+1e-9),k(1-1e-9),'jump at 0',k(-1e-9)-k(1e-9))
