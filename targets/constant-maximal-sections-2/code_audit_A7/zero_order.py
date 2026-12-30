# Curated by Paata Ivanisvili
# d = 3. Cross terms of V under phi -> phi + psi, psi = high-frequency wave with compact support (odd extension).
# F(u) = 2 int_{C_u} d_u phi d_u psi - (1/pi) (int d_u phi)(int d_u psi).  Claim: R^{-1}F = 2 chi s' (<grad phi, eta> - m_phi(eta)) + small,
# so it has order zero in lambda although sup|F| -> 0.  Also sup |S psi| -> 0 (no caustics).
import numpy as np
from math import pi
n=180; x,wt=np.polynomial.legendre.leggauss(n); nph=2*n; ph=2*pi*np.arange(nph)/nph
st=np.sqrt(1-x*x); U=np.stack([np.outer(st,np.cos(ph)),np.outer(st,np.sin(ph)),np.outer(x,np.ones(nph))],-1)
phi=lambda p: p[...,0]**3+2*p[...,0]*p[...,1]*p[...,2]-0.5*p[...,2]**3
def chi(a,b):
    r2=((a-0.7)**2+(b-0.6)**2)/0.45**2; return np.where(r2<1,np.exp(1-1/np.maximum(1-r2,1e-12)),0)
def psi_half(p,lam):
    z=1+p[...,2]; a=p[...,0]/z; b=p[...,1]/z
    return chi(a,b)*np.sin(lam*a)/lam*2/(1+a*a+b*b)
def psi(p,lam):
    up=np.where(p[...,2:3]>-0.6,p,np.array([0,0,1.0])); q=-p; dn=np.where(q[...,2:3]>-0.6,q,np.array([0,0,1.0]))
    return psi_half(up,lam)-psi_half(dn,lam)
def circle(u,m):
    a=np.where(np.abs(u[...,2:3])<0.9,np.array([0,0,1.0]),np.array([1.0,0,0])); v=np.cross(u,a); v/=np.linalg.norm(v,axis=-1,keepdims=True); w=np.cross(u,v)
    t=2*pi*np.arange(m)/m; return v[...,None,:]*np.cos(t)[:,None]+w[...,None,:]*np.sin(t)[:,None]
def du(f,th,u,h=1e-4): return (f(np.cos(h)*th+np.sin(h)*u)-f(np.cos(h)*th-np.sin(h)*u))/(2*np.sin(h))
def legendre_even(F):
    # coefficients via FFT in longitude and Gauss quadrature; division by 2 pi P_l(0)
    Fm=np.fft.fft(F,axis=1)/nph; out=np.zeros_like(Fm); L=n-1
    P0=np.zeros(L+1); P0[0]=1
    for l in range(2,L+1,2): P0[l]=-P0[l-2]*(l-1)/l
    pmm=np.ones(n)*np.sqrt(0.5)
    for m in range(0,L+1):
        if m>0: pmm=pmm*st*np.sqrt((2*m+1)/(2*m))
        a=pmm; b=np.sqrt(2*m+3)*x*pmm; l=m
        for l in range(m,L+1):
            if l==m: q=a
            elif l==m+1: q=b
            else:
                al=np.sqrt((4*l*l-1)/(l*l-m*m)); be=np.sqrt(((l-1)**2-m*m)/(4*(l-1)**2-1)); a,b=b,al*(x*b-be*a); q=b
            if l%2==0:
                for s in ((m,) if m==0 else (m,-m)):
                    out[:,s]+=q*((wt*q) @ Fm[:,s])/(2*pi*P0[l])
    return np.fft.ifft(out*nph,axis=1).real
for lam in (12,24,48):
    m=720; F=np.zeros((n,nph)); S=np.zeros((n,nph)); mp=np.zeros((n,nph))
    for i in range(n):
        u=U[i]; th=circle(u,m); uu=u[:,None,:]
        g=du(phi,th,uu); k=du(lambda p:psi(p,lam),th,uu); w=2*pi/m
        F[i]=2*w*(g*k).sum(1)-(w*g.sum(1))*(w*k.sum(1))/pi; S[i]=w*k.sum(1)
    a=legendre_even(F)
    # prediction at the grid points theta = U
    z=1+U[...,2]; A=U[...,0]/np.where(z>0.4,z,1); B=U[...,1]/np.where(z>0.4,z,1); c=np.where(z>0.4,chi(A,B),0)
    idx=np.argwhere(c>0.05); pred=[];num=[]
    for i,j in idx:
        p=U[i,j]; e=np.array([1,0,-A[i,j]])/z[i,j]; e=e-(e @ p)*p; e/=np.linalg.norm(e)
        thc=circle(e[None],400)[0]; mphi=du(phi,thc,e[None]).mean(); gp=du(phi,p[None],e[None])[0]
        pred.append(2*c[i,j]*np.cos(lam*A[i,j])*(gp-mphi)); num.append(a[i,j])
    pred=np.array(pred); num=np.array(num)
    print('lambda=%d sup|F|=%.4f sup|S psi|=%.4f  sup|R^-1F| on patch=%.4f  sup|pred|=%.4f  sup|diff|=%.4f'%(lam,np.abs(F).max(),np.abs(S).max(),np.abs(num).max(),np.abs(pred).max(),np.abs(num-pred).max()))
