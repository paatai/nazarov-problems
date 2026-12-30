# Curated by Paata Ivanisvili
# Theorem G' for n = 1: phi(sigma) = log N*_sigma(f), N*_sigma(f) = 1/min{N_sigma(K): int f K dgamma = 1}, K = polynomial of degree <= L.
import numpy as np
from numpy.polynomial.hermite_e import hermegauss
from scipy.optimize import minimize
xg,wg=hermegauss(90); wg=wg/wg.sum(); k=wg>1e-18; xg,wg=xg[k],wg[k]
XX,YY=np.meshgrid(xg,xg,indexing='ij'); W=np.outer(wg,wg)
half=YY>0; XX,YY,W=XX[half],YY[half],2*W[half]          # symmetry zeta -> conj zeta for real coefficients
def h(z,L):
    H=np.zeros((L+1,)+z.shape,complex); H[0]=1; H[1]=z
    for j in range(1,L): H[j+1]=(z*H[j]-np.sqrt(j)*H[j-1])/np.sqrt(j+1)
    return H
def logNstar(b,p,s,L=14):
    q=p/(p-1); tau=(np.exp(2*s)-1)/2; H=h(np.sqrt(1+tau)*XX+1j*np.sqrt(tau)*YY,L)*np.exp(-s*np.arange(L+1))[:,None]   # scaled basis
    bb=np.zeros(L+1); bb[:len(b)]=b; bb=bb*np.exp(-s*np.arange(L+1))                 # int f K = sum bb_j c_j
    def F(c):
        l=bb @ c; K=c @ H; a=np.abs(K)+1e-300; I=(W*a**q).sum(); g=(H.real @ (W*a**(q-2)*K.real)+H.imag @ (W*a**(q-2)*K.imag))
        return np.log(I)/q-np.log(abs(l)), g/I-bb/l
    best=-9
    for st in range(3):
        c0=bb.copy() if st==0 else bb+.3*np.linalg.norm(bb)*np.random.default_rng(st).normal(size=L+1)
        o=minimize(F,c0,jac=True,method='BFGS',options={'gtol':1e-10,'maxiter':2000}); best=max(best,-o.fun)
    return best
xq,wq=hermegauss(150); wq=wq/wq.sum()
def energy(b,p):
    H=h(xq.astype(complex),len(b)).real[:len(b)]; f=b @ H; Nf=(b*np.arange(len(b))) @ H; n=(wq*np.abs(f)**p).sum(); return n**(1/p),(wq*np.abs(f)**(p-2)*f*Nf).sum()/n
S=np.array([.02,.05,.1,.2,.3,.4,.5,.7,.9,1.1,1.3,1.6,2.,2.4])
for p,b in ((4.,[0,1.,.7]),(3.,[0,0,1.,-.5,.3]),(6.,[0,1.,0,.4]),(2.2,[0,1.,1.,1.])):
    b=np.array(b); nf,kk=energy(b,p); d=int(np.flatnonzero(b)[0]); phi=np.array([logNstar(b/nf,p,s) for s in S])
    sl=np.diff(phi)/np.diff(S); print('p',p,'coefficients',list(b),'d',d,'k/d',round(kk/d,4),'(>=2/p =',round(2/p,3),')')
    print('   slopes of phi:',np.round(sl,4),' increasing:',bool((np.diff(sl)>-2e-4).all()),' first slope vs -(p/2)k =',round(-p/2*kk,4),' last vs -d =',-d,' phi<=0:',bool((phi<1e-6).all()))
