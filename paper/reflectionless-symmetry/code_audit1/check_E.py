# Curated by Paata Ivanisvili
# Test for Theorem 1.10 of paper/reflectionless-symmetry (paper audit 1).
# E(r) for n = 1, 2, 3 and the same beta: ratio constant, E' > 0, E(0+) < 0; direct quadrature for q
import numpy as np
from scipy.integrate import quad
from scipy.special import gamma
def cprime(n,b): s=n+b; return np.pi**(n/2)/(2*gamma((s+1)/2))
def d2q(r,t,n,b):   # partial_t^2 q
    f=lambda x: (lambda L: L**(-(3-b)/2)*(-2*L+4*L*L*t*t)*np.exp(-L*t*t-r*r/(4*L))*L)(np.exp(x))
    v,_=quad(f,-40,40,limit=800,points=[np.log(r/(2*abs(t)))]); return -cprime(n,b)*v
def c0(n,b): s=n+b; return np.pi**(n/2)*gamma((s+1-n)/2)/gamma((s+1)/2)
def c1(n,b):        # from c_1 r^{1+b} = lim (phi'(t)-d2q): closed form by analytic continuation of -d2q at t=0
    # -d2q(r,0) regularized: c' * int L^{-(3-b)/2}(-2L... ) -> 2c' Gamma(-(1+b)/2) (r^2/4)^{(1+b)/2} * (-1)
    return -2*cprime(n,b)*gamma(-(1+b)/2)*(1/4)**((1+b)/2)
def E(r,n,b,I=60):
    phi1=lambda t: -b*c0(n,b)*abs(t)**(-1-b)
    s=c1(n,b)*r**(1+b)
    for i in range(1,I+1):
        s+=2*(phi1(i)-(-1)**i*(d2q(r,i,n,b) if r*i<60 else 0))
    s+=2*sum(phi1(i) for i in range(I+1,20000)); return s
for b in (0.2,0.5,0.8):
    rs=[0.05,0.5,1,2,3,5]
    v1=[E(r,1,b) for r in rs]; v3=[E(r,3,b) for r in rs]
    e0=2*sum(2*(-b*c0(1,b)*i**(-1-b)) for i in range(1,200001,2))
    print('beta',b,'E(n=1):',np.round(v1,4),'ratio n=3/n=1:',np.round(np.array(v3)/np.array(v1),6),'E(0+) formula %.4f'%e0)
