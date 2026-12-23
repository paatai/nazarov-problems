# Independent check of Lemma 2.2 (a)-(c), (2.3)-(2.5) and of the size of tau, kappa in (2.7), for finite n.
# t_jk = E a_j(x) conj a_k(y) is computed by quadrature from E_j^x, E_k^y (inner product of H = (2n+1)/(4 pi) L^2 on the unit sphere).
import numpy as np
from numpy.polynomial.legendre import leggauss
from math import lgamma,pi
def lam(n,kmax,ct):
    """lambda_k(theta), k=0..kmax, normalised associated Legendre functions without Condon-Shortley sign"""
    ct=np.asarray(ct,float); st=np.sqrt(np.maximum(0,1-ct*ct)); out=[]
    for k in range(kmax+1):
        # P_n^{(k)} (k-th derivative) via three-term recurrence of Gegenbauer type, normalised at the start in log scale
        logc=0.5*(lgamma(n-k+1)-lgamma(n+k+1))
        # p_m = (k-th derivative of P_m): p_k=(2k-1)!!, p_{k+1}=(2k+1) x p_k, (m-k+1)p_{m+1}=(2m+1)x p_m-(m+k)p_{m-1}
        l0=lgamma(2*k+1)-k*np.log(2)-lgamma(k+1)
        with np.errstate(divide='ignore'):
            pref=np.where(st>0,np.exp(np.clip(logc+l0+k*np.log(np.where(st>0,st,1)),-700,700)),1.0 if k==0 else 0.0)
        pm1=np.zeros_like(ct); p=np.ones_like(ct); scale=np.zeros_like(ct)
        for m in range(k,n):
            pn=((2*m+1)*ct*p-(m+k)*pm1)/(m-k+1)
            pm1,p=p,pn
            big=np.maximum(np.abs(p),np.abs(pm1))>1e100
            if big.any():
                p=np.where(big,p*1e-100,p); pm1=np.where(big,pm1*1e-100,pm1); scale=scale+np.where(big,100*np.log(10),0)
        logp=np.where(st>0,logc+l0+k*np.log(np.where(st>0,st,1)),0.0 if k==0 else -1e9)
        out.append(np.exp(np.clip(logp+scale,-745,700))*p)
    return np.array(out)
def tmat(n,K,theta):
    N=n+2; x,w=leggauss(N); M=2*n+4
    ph=2*pi*np.arange(M)/M
    ct=np.repeat(x,M); st=np.sqrt(1-ct**2); P=np.tile(ph,N); W=np.repeat(w,M)*2*pi/M
    # frame at x: north pole, u = e1; geodesic from x in direction e1; y=(sin th,0,cos th); parallel frame at y
    X=np.stack([st*np.cos(P),st*np.sin(P),ct])
    ey=np.array([np.sin(theta),0,np.cos(theta)]); u1=np.array([np.cos(theta),0,-np.sin(theta)]); u2=np.array([0,1.0,0])
    cy=ey@X; py=np.arctan2(u2@X,u1@X)
    lx=lam(n,K,x); lx=np.repeat(lx,M,axis=1); ly=lam(n,K,np.clip(cy,-1,1))
    ks=range(-K,K+1); sg=lambda k:(-1)**k if k<0 else 1
    Ex=np.array([sg(k)*lx[abs(k)]*np.exp(1j*k*P) for k in ks]); Ey=np.array([sg(k)*ly[abs(k)]*np.exp(1j*k*py) for k in ks])
    return (2*n+1)/(4*pi)*(np.conj(Ex)*W)@Ey.T   # t_jk=<E_k^y,E_j^x>
def check(n,K,theta):
    nb=np.sqrt(n*(n+1)); T=tmat(n,K+1,theta); D=nb*np.sin(theta); idx=lambda k:k+K+1
    im=np.abs(T.imag).max(); t=T.real
    l0,l1=lam(n,1,np.array([np.cos(theta)]))[:,0]
    init=[t[idx(0),idx(0)]-l0,t[idx(1),idx(0)]-l1,t[idx(0),idx(1)]+l1,t[idx(1),idx(1)]-l0-(1-np.cos(theta))/D*l1]
    al=lambda k:np.sqrt((n+k)*(n-k+1)); r=0
    for j in range(-K,K+1):
        for k in range(-K,K+1):
            a=al(j+1)*t[idx(j+1),idx(k)]+al(j)*t[idx(j-1),idx(k)]-2*(j*np.cos(theta)-k)/np.sin(theta)*t[idx(j),idx(k)]
            b=al(k+1)*t[idx(j),idx(k+1)]+al(k)*t[idx(j),idx(k-1)]-2*(j-k*np.cos(theta))/np.sin(theta)*t[idx(j),idx(k)]
            r=max(r,abs(a)/nb,abs(b)/nb)
    t0=t[1:-1,1:-1]; om=l0-1j*l1
    ks=np.arange(-K,K+1); m=ks[:,None]-ks[None,:]
    varpi=0.5*(om*(1j)**m+np.conj(om)*(1j)**(-m))
    Phi=(n+.5)*theta-pi/4
    e=abs(om/np.sqrt(2/(pi*D))-np.exp(-1j*Phi))*D
    return D,im,max(map(abs,init)),r,np.abs(t0-varpi).max()*D**1.5/K**2,np.abs(t0).max()*D**.5,e,(t0**2).sum(1).max()*D/K,np.linalg.norm(t0,2)**2*D/K**2
if __name__=="__main__":
    print("n K theta | D |Im t| init rec (relative) | |t-varpi|D^1.5/K^2  max|t|D^.5  |omega err|D | tau D/K  kappa^2 D/K^2")
    for n in (30,80):
        for K in (1,2,4):
            for th in (0.3,1.1,2.0,2.7):
                r=check(n,K,th); print(n,K,th,"| %.2f %.1e %.1e %.1e | %.3f %.3f %.3f | %.3f %.3f"%r)
