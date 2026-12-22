# Curated by Paata Ivanisvili
# numerical margins of H=F/min(tau,1), F=Re G/(tau|M1|), and its s-derivative, on the compact region
import numpy as np, sys
from mult import Mk, C_gamma
d=float(sys.argv[1]); k=float(sys.argv[2]); eps=float(sys.argv[3]); Lmax=int(sys.argv[4]); T0=float(sys.argv[5])
q0=-k*(k-1)/(k-2)
taus=np.concatenate([np.geomspace(1e-3,0.3,40),np.linspace(0.31,T0,int(T0*25))])
ss=np.arange(3.0,d-3+1e-9,0.02)
def H(l,s):
    w=k-1j*taus; Q=q0*(1-w/2)-w*(w-1)/2
    M1=Mk(l,taus,1.0,s,d); MK=Mk(l,taus,k,s,d)
    F=np.real(1j*taus*M1+eps*Q*MK)/(taus*np.abs(M1))
    return F/np.minimum(taus,1.0)
tot=1e9
for l in range(Lmax+1):
    A=np.array([H(l,s) for s in ss])
    dA=np.abs(np.diff(A,axis=0))/0.02
    i,j=np.unravel_index(np.argmin(A),A.shape)
    print('l',l,'min H %.4f at s=%.2f tau=%.3f'%(A.min(),ss[i],taus[j]),' max|dH/ds| %.3f'%dA.max(), ' (s,tau of max deriv)',ss[np.unravel_index(np.argmax(dA),dA.shape)[0]],round(taus[np.unravel_index(np.argmax(dA),dA.shape)[1]],3))
    tot=min(tot,A.min())
print('overall min',tot)
