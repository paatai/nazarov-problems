# Curated by Paata Ivanisvili
# Own test of a remark in Section 4.4: the range of Phi = c0 c1/kappa for the disc with two ends 0 and r (all injective
# meromorphic f on D, f(0)=oo). f = F o p_n o ... o p_1, p_k Pick maps, F = 1/w + e w, |e|=1. Phi=(f(r)-a0) f''(r)/(2 f'(r)^2).
# Support function h(theta) = max Re(e^{-i theta} Phi); for a disc h(theta)+h(theta+pi) would be constant.
import numpy as np
from scipy.optimize import minimize
import sys
def phi(par,r,n,B):
    # par shape (B, 2n+1)
    rho=1/(1+np.exp(-par[:,:n])); a=par[:,n:2*n]; e=np.exp(1j*par[:,2*n])
    B=par.shape[0]
    z=np.full(B,r,complex); d1=np.ones(B,complex); d2=np.zeros(B,complex); al=np.ones(B,complex); be=np.zeros(B,complex)
    for k in range(n):
        u=np.exp(1j*a[:,k]); x=u*z; ro=rho[:,k]
        kk=ro*x/(1-x)**2; k1=ro*(1+x)/(1-x)**3*u; k2=ro*(4+2*x)/(1-x)**4*u*u
        s=np.sqrt(4*kk+1); w=(2*kk+1-s)/(2*kk); w2=(2*kk+1+s)/(2*kk); w=np.where(np.abs(w)>1,w2,w)
        g1=(1+w)/(1-w)**3; g2=(4+2*w)/(1-w)**4
        W1=k1/g1; W2=(k2-g2*W1*W1)/g1
        w=w/u; W1=W1/u; W2=W2/u
        d2=W2*d1*d1+W1*d2; d1=W1*d1; z=w
        be=ro*be+2*ro*(1-ro)*u*al**2; al=ro*al
    f=1/z+e*z; f1=(-1/z**2+e)*d1; f2=2/z**3*d1*d1+(-1/z**2+e)*d2
    a0=-be/al**2
    c1=f2/(2*f1)
    return (f-a0)*c1/f1, c1
def obj(p,r,n,th):
    m=len(p); h=1e-6
    P=np.vstack([p,p+h*np.eye(m),p-h*np.eye(m)])
    v=np.real(np.exp(-1j*th)*phi(P,r,n,None)[0])
    return -v[0], -(v[1:m+1]-v[m+1:])/(2*h)
rng=np.random.default_rng(1)
r=float(sys.argv[1]); n=30
H={}
ths=np.arange(0,8)*np.pi/8
ths=np.concatenate([ths,ths+np.pi])
for th in ths:
    best=-1e9
    for tr in range(6):
        p0=np.concatenate([rng.normal(3,0.7,n),np.sort(rng.uniform(-np.pi,np.pi,1))+np.cumsum(rng.normal(0,0.25,n)),rng.uniform(-3,3,1)])
        res=minimize(obj,p0,args=(r,n,th),jac=True,method='L-BFGS-B',bounds=[(-1,9)]*n+[(None,None)]*(n+1),options=dict(maxiter=700,maxfun=1500))
        if -res.fun>best: best=-res.fun
    H[round(th/np.pi*8)]=best
print('r=',r)
for k in range(8): print('theta=%d*pi/8: h=%.5f h(opp)=%.5f width=%.5f'%(k,H[k],H[k+8],H[k]+H[k+8]))
