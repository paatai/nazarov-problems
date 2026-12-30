# Curated by Paata Ivanisvili
# New step in the proof of Corollary F.2 (Lemma B.1 on a disc of radius n/4 of S_n):
# unit vectors of the spans of two groups of points at distance d have scalar product <= C d^{-1/2}, uniformly in n.
# The functionals (value, gradient, traceless Hessian) at y, normalised, are D(R_y)^T e_m, |m|<=2, in the space of
# spherical harmonics of degree n, so all Gram matrices come from rotation matrices.
import numpy as np
from numpy.polynomial.legendre import leggauss
def pbar(n,x):
    x=np.asarray(x,float); s=np.sqrt(np.maximum(0,1-x*x)); P=np.zeros((n+1,x.size)); pmm=np.full(x.size,np.sqrt(1/(4*np.pi)))
    for m in range(n+1):
        if m>0: pmm=pmm*s*np.sqrt((2*m+1)/(2*m))
        if m==n: P[m]=pmm; break
        p0=pmm; p1=x*np.sqrt(2*m+3)*pmm
        for l in range(m+2,n+1):
            a=np.sqrt((4*l*l-1)/(l*l-m*m)); b=np.sqrt(((l-1)**2-m*m)/(4*(l-1)**2-1)); p0,p1=p1,a*(x*p1-b*p0)
        P[m]=p1
    return P
def Y(n,X):
    P=pbar(n,X[:,2]); ph=np.arctan2(X[:,1],X[:,0]); O=np.zeros((2*n+1,len(X))); O[n]=P[0]
    for m in range(1,n+1): O[n+m]=np.sqrt(2)*P[m]*np.cos(m*ph); O[n-m]=np.sqrt(2)*P[m]*np.sin(m*ph)
    return O
def build(n):
    gx,gw=leggauss(n+2); Np=2*n+4; ph=2*np.pi*np.arange(Np)/Np; s=np.sqrt(1-gx**2)
    X=np.stack([np.outer(s,np.cos(ph)).ravel(),np.outer(s,np.sin(ph)).ravel(),np.repeat(gx,Np)],1); w=np.repeat(gw,Np)*2*np.pi/Np
    return (Y(n,X)*w) @ Y(n,np.stack([X[:,0],-X[:,2],X[:,1]],1)).T
def zmat(n,C,al):
    m=np.arange(1,n+1); co=np.cos(m*al)[:,None]; si=np.sin(m*al)[:,None]; a=C[n+1:].copy(); b=C[:n][::-1].copy(); O=C.copy()
    O[n+1:]=a*co+b*si; O[:n]=(-a*si+b*co)[::-1]; return O
def functionals(n,XR,x):
    # coefficients c -> (m=-2..2 coefficients of c in the frame at x); returns 5 x (2n+1)
    th=np.arccos(np.clip(x[2],-1,1)); ph=np.arctan2(x[1],x[0]); I=np.eye(2*n+1)
    M=zmat(n,I,ph); M=XR @ M; M=zmat(n,M,-th); M=XR.T @ M
    return M[n-2:n+3]
def corr(A,B):
    ua,_=np.linalg.qr(A.T); ub,_=np.linalg.qr(B.T); return np.linalg.svd(ua.T @ ub)[1][0]
def pt(rad,ph): return np.array([np.sin(rad)*np.cos(ph),np.sin(rad)*np.sin(ph),np.cos(rad)])
rng=np.random.default_rng(5)
for n in (61,121,241):
    XR=build(n); N=np.sqrt(n*(n+1)); print('n=%d, orthogonality of XR %.1e'%(n,abs(XR @ XR.T-np.eye(2*n+1)).max()))
    for d in (5,10,20,40,80,120):
        if d>n/2: continue
        best=0
        for t in range(12):
            h=rng.uniform(0.3,1.5); a1=rng.uniform(0,6.28); a2=rng.uniform(0,6.28)
            A=np.vstack([functionals(n,XR,pt(0.0,0.0)),functionals(n,XR,pt(h/N,a1))])
            c=pt(d/N,0.0); e1=np.array([np.cos(d/N),0,-np.sin(d/N)]); e2=np.array([0,1.,0]); v=np.cos(h/N)*c+np.sin(h/N)*(np.cos(a2)*e1+np.sin(a2)*e2)
            B=np.vstack([functionals(n,XR,c),functionals(n,XR,v)]); best=max(best,corr(A,B))
        print('  distance %3d: max scalar product of unit vectors %.4f, times sqrt(d): %.3f'%(d,best,best*np.sqrt(d)),flush=True)
