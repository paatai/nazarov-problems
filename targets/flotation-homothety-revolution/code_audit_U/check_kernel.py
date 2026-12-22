# Curated by Paata Ivanisvili
# Independent checks for the audit of Theorem 2+ (evidence only).
import numpy as np
rng=np.random.default_rng(20261221)
# (2): mixed difference = length of the intersection; positive iff |t-z|<a+b
N=2_000_000
a,b=rng.exponential(1,N),rng.exponential(1,N); z=rng.normal(0,2,N); t=rng.exponential(1,N)
psi=lambda r:np.maximum(r-t,0)
L=psi(z+a+b)-psi(z-a+b)-psi(z+a-b)+psi(z-a-b)
R=np.maximum(0,np.minimum(b,t-z+a)-np.maximum(-b,t-z-a))
print('max |(2) lhs-rhs|',abs(L-R).max(),' min lhs',L.min())
print('sign condition fails:',np.sum((R>1e-12)!=(a+b-abs(t-z)>1e-12)))
R2=np.minimum(np.minimum(2*a,2*b),np.maximum(0,a+b-abs(t-z)))
print('closed form min(2a,2b,(a+b-|t-z|)_+):',abs(R-R2).max())
m=abs(t-z)<np.maximum(a,b)/2
print('Step 3: k>=min(a,b) if |t-z|<max(a,b)/2: violations',np.sum(R[m]<np.minimum(a,b)[m]-1e-12))
# linearization at the ball: c_m(t)/c_2(t)=P_{m-2}^{(n+4)}(t)
from scipy.special import eval_gegenbauer
from scipy.integrate import quad
def P(m,n,s):
    if n==2: return np.cos(m*np.arccos(s))
    al=(n-2)/2; return eval_gegenbauer(m,al,s)/eval_gegenbauer(m,al,1.0)
def c(m,n,t):
    th=np.arccos(t)
    return quad(lambda x:(np.cos(x)-t)*P(m,n,np.cos(x))*np.sin(x)**(n-2),0,th,epsabs=1e-13,epsrel=1e-12,limit=200)[0]
worst=0; mx=-1
for n in (2,3,4,5,8,13):
    for t in (0,0.05,0.2,0.5,0.8,0.95):
        for mm in (4,6,8,10,12):
            r=c(mm,n,t)/c(2,n,t); worst=max(worst,abs(r-P(mm-2,n+4,t))); mx=max(mx,r)
print('multiplier ratio: max error against P_{m-2}^{(n+4)}(t)',worst,' max ratio',mx)
