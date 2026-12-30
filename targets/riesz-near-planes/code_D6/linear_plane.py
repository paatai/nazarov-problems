# Curated by Paata Ivanisvili
# Linearization at a k-plane (s=k) of the weighted identity with B=1+k0*P_normal: normal displacement psi on R^k.
# Quadratic form in Fourier variables, decomposed into angular momenta l. Lowest eigenvalue relative to the form exp(-|p|^2/2)|psi|^2(|xi|+1).
import sys, numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.special import eval_gegenbauer, eval_chebyt, erfc
from scipy.linalg import eigh
def Phi(A): A=np.maximum(A,0); return np.pi*(0.5*erfc(np.sqrt(A))+np.sqrt(A/np.pi)*np.exp(-A))
def forms(k,l,k0,L=9.0,N=140,NC=160):
    x,w=leggauss(N); a=(x+1)*L/2; w=w*L/2
    th,wt=leggauss(NC); th=(th+1)*np.pi/2; wt=wt*np.pi/2; c=np.cos(th)
    ang=eval_chebyt(l,c) if k==2 else eval_gegenbauer(l,(k-2)/2,c)/eval_gegenbauer(l,(k-2)/2,1.0)
    W=wt*np.sin(th)**(k-2)*ang
    A=a[:,None,None]; B=a[None,:,None]; K2=np.maximum(A**2+B**2-2*A*B*c[None,None,:],0); K=np.sqrt(K2); E=np.exp(-K2/2)
    f=np.sqrt(np.pi/2)
    M=f*E*((A+B)*(1+k0-K2/2-(A-B)**2/2)+K**3)+Phi(K2/2)-Phi((A**2+B**2)/2)
    N0=E*(1+0.5*(A+B))
    M=(M*W).sum(2); N0=(N0*W).sum(2); r=np.sqrt(w)*a**((k-1)/2)
    M=r[:,None]*M*r[None,:]; N0=r[:,None]*N0*r[None,:]
    g=r*np.exp(-a**2/2)              # constraint for l=0: E_{0,1}psi=0
    return a,(M+M.T)/2,(N0+N0.T)/2,g
def lowest(k,l,k0):
    a,M,N0,g=forms(k,l,k0); n=len(a); P=np.eye(n)
    if l==0: g=g/np.linalg.norm(g); P=np.linalg.svd(np.eye(n)-np.outer(g,g))[0][:,:n-1]
    M=P.T @ M @ P; N0=P.T @ N0 @ P; ev,U=np.linalg.eigh(N0); keep=ev>1e-7*ev.max(); U=U[:,keep]/np.sqrt(ev[keep])
    return np.linalg.eigvalsh(U.T @ M @ U)[0]
if __name__=="__main__":
    for k in (2,3,5,8,12):
        for k0 in (0,(k-1)/4,(k-1)/2,(k-1)*0.75,k-1.0,2.0*(k-1)):
            print("k",k,"k0 %.2f"%k0,"lowest rel. eigenvalue for l=0..5:",[round(float(lowest(k,l,k0)),4) for l in range(6)],flush=True)
