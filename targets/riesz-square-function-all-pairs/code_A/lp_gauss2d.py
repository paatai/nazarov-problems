# Curated by Paata Ivanisvili
# d=infinity LP over Gaussian zero-sum atoms: signed measure M(lambda,rho), odd under lambda->1-lambda (rho fixed), kappa=lambda^2+rho.
# coefficient of (y.z)^l (divided by 2^l and by a positive Gamma factor) has multiplier
#  J_l(tau) = int dM lambda^l kappa^{-(s+l)/2} cos((tau/2) log kappa)  >= 0 for all l,tau
import numpy as np, sys, time
from scipy.optimize import linprog
s=float(sys.argv[1]); L1=(len(sys.argv)>2 and sys.argv[2]=='l1')
lam=np.unique(np.concatenate([np.linspace(0.52,1.0,13),1-np.geomspace(1e-3,0.4,8),np.linspace(1.0,1.5,8)[1:],np.array([1.7,2,2.5,3,4])]))
rho=np.unique(np.concatenate([np.geomspace(1e-4,1e3,36)]))
LA,RH=[a.ravel() for a in np.meshgrid(lam,rho,indexing='ij')]
kap=LA**2+RH; lam2=1-LA; kap2=lam2**2+RH
taus=np.concatenate([[0,1e-2,3e-2,0.1],np.linspace(0.2,20,70),np.geomspace(21,1e4,30)])
Ls=list(range(0,16))+[18,20,24,30,40,60,100,200,1000]
def block(l):
    x=LA/np.sqrt(kap); x2=lam2/np.sqrt(kap2)
    a=np.sign(x)**l*np.exp(l*np.log(np.abs(x)+1e-300)-s/2*np.log(kap))[None,:]*np.cos(np.outer(taus/2,np.log(kap)))
    b=np.sign(x2)**l*np.exp(l*np.log(np.abs(x2)+1e-300)-s/2*np.log(kap2))[None,:]*np.cos(np.outer(taus/2,np.log(kap2)))
    M=a-b
    return M/np.abs(M).max(axis=1,keepdims=True)
A=np.vstack([block(l) for l in Ls]); W=np.concatenate([np.where(l==1,(1+taus)**-6.0,0*taus) for l in Ls])
cs=np.abs(A).max(axis=0); A=A/cs
n=A.shape[1]; t0=time.time()
if L1:
    r=linprog(np.ones(2*n),A_ub=np.hstack([-A,A]),b_ub=-W,bounds=[(0,None)]*(2*n),method='highs-ipm')
    x=None if r.x is None else r.x[:n]-r.x[n:]
    print('s',s,'status',r.status,'l1',r.fun,'time',round(time.time()-t0,1))
else:
    r=linprog(np.r_[np.zeros(n),-1],A_ub=np.hstack([-A,W[:,None]]),b_ub=np.zeros(len(A)),bounds=[(-1,1)]*n+[(None,1)],method='highs-ds',options=dict(time_limit=400))
    x=None if r.x is None else r.x[:-1]
    print('s',s,'status',r.status,'delta',None if r.x is None else r.x[-1],'time',round(time.time()-t0,1))
if x is not None:
    m=x/cs
    idx=np.argsort(-np.abs(x))[:40]
    for i in idx:
        if abs(x[i])>1e-7: print('  lam=%.4f rho=%.4g kappa=%.4f kappa_mirror=%.4g  mass=%.4g (normalized %.3g)'%(LA[i],RH[i],kap[i],kap2[i],m[i],x[i]))
    J=(A@x).reshape(len(Ls),len(taus)); mn=J.min(axis=1)
    tight=[(l,round(float(taus[j]),2)) for li,l in enumerate(Ls) for j in range(len(taus)) if J[li,j]<1e-7]
    print('  min',mn.min(),' tight (l,tau):',tight[:40])
