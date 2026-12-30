# Curated by Paata Ivanisvili
# A=(2-y)^4: H_A(x)/N_6(x) through the sum rule (all terms positive), for slow waves plus a wave at frequency pi
import numpy as np
from numpy.polynomial.legendre import leggauss
def loga2(x,phi):
    n=len(x)//2; p=1+x[0::2]/2; q=x[1::2]; P=np.r_[p,1.0]; E=2*np.cos(phi)
    up=np.exp(-1j*phi*n); u=np.exp(-1j*phi*(n-1))
    for m in range(n-1,-1,-1):
        um=((E-q[m])*u-P[m+1]*up)/P[m]; up,u=u,um
    # B part: |b|^2 computed directly, log|a|^2=log1p(|b|^2)
    d=np.exp(-1j*phi)-np.exp(1j*phi)
    B=(u-np.exp(1j*phi)*up)/d
    return np.log1p(np.abs(B)**2)
def FA(E):  # int_2^E (2-y)^4 sqrt(y^2-4) dy
    X,W=leggauss(60); a=np.sqrt(abs(E)-2); s=a/2*(X+1); w=a/2*W
    y=2+s*s; 
    return (w*(2-np.sign(E)*y)**4*s*np.sqrt(4+s*s)*2*s).sum()
def HA(x,t):
    X,W=leggauss(12); tot=0
    ed=np.unique(np.r_[0,np.geomspace(1e-3*t,0.5,60),np.linspace(0.5,np.pi-0.5,120),np.pi-np.geomspace(1e-4*t,0.5,70),np.pi])
    ph=np.concatenate([(a+b)/2+(b-a)/2*X for a,b in zip(ed[:-1],ed[1:])]); w=np.concatenate([(b-a)/2*W for a,b in zip(ed[:-1],ed[1:])])
    WA=4*np.sin(ph)**2*(2-2*np.cos(ph))**4
    tot=(w*WA*loga2(x,ph)).sum()/(2*np.pi)
    # eigenvalues outside: matrix with free ends long enough
    n=len(x)//2; pad=int(60/t); p=np.r_[np.ones(pad),1+x[0::2]/2,np.ones(pad)]; q=np.r_[np.zeros(pad),x[1::2],np.zeros(pad)]
    ev=np.linalg.eigvalsh(np.diag(q)+np.diag(p[1:],1)+np.diag(p[1:],-1))
    ex=ev[(ev>2+1e-9)|(ev<-2-1e-9)]
    return tot+sum(FA(e) for e in ex),len(ex)
def N6(x):
    y=np.r_[np.zeros(8),x,np.zeros(8)]
    for _ in range(4): y=y[1:]-y[:-1]
    return (y**2).sum()+(np.abs(x)**6).sum()
rng=np.random.default_rng(2)
def bump(X):
    y=np.zeros_like(X); k=np.abs(X)<1; y[k]=np.exp(1-1/(1-X[k]**2)); return y
rs=[]
for t in (0.25,0.12):
    lo,hi=9e9,0
    for _ in range(40):
        N=int(1.0/t)+1; j=np.arange(-2*N,2*N); X=t*j/2; amp=10**rng.uniform(-0.5,0.8)
        c=rng.normal(size=4); V=amp*bump(X)*(c[0]+c[1]*X*2+c[2]*np.cos(5*X)+c[3]*np.sin(7*X))
        dV=np.gradient(V,X)*0.5    # derivative with respect to t*j
        k=rng.choice([0,1,2]); r=[0*V,-(1/32)*dV**2,rng.normal()*amp**2*bump(X)][k]
        x=t*t*V+t**6*(-1.0)**j*r
        if np.abs(x).max()>0.4: continue
        h,ne=HA(x,t); q=h/N6(x); lo=min(lo,q); hi=max(hi,q)
    print("t=%.2f  H_A/N_6 in [%.4f, %.3f]"%(t,lo,hi))
