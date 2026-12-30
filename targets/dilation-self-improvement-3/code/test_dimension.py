# Curated by Paata Ivanisvili
# For mu = |x|^d dx on the cone of half-angle eps: smallest N=n+m for which the dimension-free inequality with
# constant 1 fails for a cap of a needle with density q(s) = (1+s^2)^{d/2} (s-s0)^{N-1} on an interval seen under angle 2 eps.
# Failure for caps <=> log Q is not concave, Q(tau)=int_a^tau q  <=>  (log q)'(tau) Q(tau) > q(tau).
import numpy as np
def defect(N,eps,d,s0,s1):       # interval [s1, s2] seen under the angle 2 eps; max over tau of L'(tau) Q/q - 1
    s2=np.tan(np.arctan(s1)+2*eps); G=4000
    s=np.linspace(s1,s2,G+1); L=.5*d*np.log1p(s*s)+(N-1)*np.log(np.maximum(s-s0,1e-300)/(s2-s0))
    h=s[1]-s[0]; q=np.exp(L-L.max())
    Q=np.concatenate([[0],np.cumsum((q[1:]+q[:-1])*h/2-h**2/12*(np.diff(q)/h)*0)])
    Lp=d*s/(1+s*s)+(N-1)/np.maximum(s-s0,1e-300)
    v=Lp[1:]*Q[1:]/q[1:]-1; k=int(np.argmax(np.where(q[1:]>1e-200,v,-9))); return v[k]
def fails(N,eps,d):
    best=-9
    for s1 in np.array([-1.5,-1.25,-1,-.75,-.5,0])*eps:
        for t in np.linspace(.05,3,60):   # s1-s0 = t*sqrt((N-1)/d)
            best=max(best,defect(N,eps,d,s1-t*np.sqrt((N-1)/d),s1))
    return best
for d in (2,):
    for eps in (.4,.3,.2,.15,.1):
        lo,hi=2,4
        while fails(hi,eps,d)<=1e-5 and hi<10**6: lo,hi=hi,2*hi
        while hi-lo>max(1,lo//50):
            mid=(lo+hi)//2
            if fails(mid,eps,d)>1e-5: hi=mid
            else: lo=mid
        print('d=%g eps=%.3f  (D) fails for needles from N ~ %d on;  N*eps^2=%.2f  N*eps^2/log(1/eps)^2=%.2f'%(d,eps,hi,hi*eps**2,hi*eps**2/np.log(1/eps)**2),flush=True)
