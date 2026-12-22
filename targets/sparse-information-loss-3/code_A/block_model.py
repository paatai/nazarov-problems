# Curated by Paata Ivanisvili
# Sanity check (evidence only) of the example with a common zero (core and peaks), p = 2, n = 2.
# Kernel: Omega(phi) = cos(phi)^2 exp(i phi) (condition (J) holds, common zeros at +-e_2).
# Discretization: one representative point cloud per dyadic annulus (angular/radial cells), the core, and small
# clusters around the points p_i = 2^{-i} e_2 with the weight g(v) = max(|v|,delta)^(-alpha).
# The matrix entries are K(x-y) sqrt(w(x) sigma-type masses); cells that contain or touch the diagonal are dropped,
# so the number computed is a proxy for the off-diagonal (long range) part of the norm, which is the part at risk.
import numpy as np, sys

def omega(z):
    r = np.hypot(z[...,0], z[...,1]); c = z[...,0]/r; s = z[...,1]/r
    return c*c*(c+1j*s)/r**2

def omega_nozero(z):              # Omega = exp(i phi): (J) holds, no zero
    r = np.hypot(z[...,0], z[...,1])
    return (z[...,0]+1j*z[...,1])/r**3

def build(N, kern, peaks=True, nang=16, nrad=2, alpha=3.0):
    m = N; delta = N**(-2.0/(alpha-2.0)); L0 = int(np.ceil(np.log2(N)))+1
    X=[]; vol=[]; w=[]; grp=[]
    X.append([0.0,0.0]); vol.append(np.pi*4.0**(-m)); w.append(4.0**(-m)); grp.append(-1)
    for i in range(m):
        for a in range(nrad):
            r1=2.0**(-i-1+a/nrad); r2=2.0**(-i-1+(a+1)/nrad); r=np.sqrt(r1*r2)
            for t in range(nang):
                th=2*np.pi*(t+0.5)/nang
                X.append([r*np.cos(th),r*np.sin(th)]); vol.append(np.pi*(r2**2-r1**2)/nang); w.append(N*r**2); grp.append(i)
    if peaks:
        ks=int(np.ceil(np.log2(1/delta)))
        for i in range(1,m-L0):
            p=np.array([0.0,2.0**(-i)])
            for k in range(3,ks+1,2):               # shells |v| ~ 2^-k, every second one
                rho=2.0**(-k)
                for t in range(4):
                    th=2*np.pi*(t+0.5)/4
                    v=rho*np.array([np.cos(th),np.sin(th)])
                    X.append(list(p+2.0**(-i)*v)); vol.append(np.pi*rho**2*4.0**(-i)*3)
                    w.append(N*4.0**(-i)*max(rho,delta)**(-alpha)); grp.append(1000+i)
    X=np.array(X); vol=np.array(vol); w=np.array(w); grp=np.array(grp)
    return X,vol,w,grp

def offnorm(N,kern,peaks=True):
    X,vol,w,grp=build(N,kern,peaks)
    D=X[:,None,:]-X[None,:,:]; d=np.hypot(D[...,0],D[...,1])
    size=np.sqrt(vol)
    close=d<1.5*np.maximum(size[:,None],size[None,:])
    np.fill_diagonal(close,True)
    D2=D.copy(); D2[close]=1.0
    A=kern(D2); A[close]=0.0
    M=np.sqrt(w)[:,None]*np.sqrt(vol)[:,None]*A*np.sqrt(vol)[None,:]/np.sqrt(w)[None,:]
    # sparse lower bound: sum_i <sigma>_{R_i} on the peaks
    lower=0.0
    for i in range(N):
        sel=(grp==1000+i); lower+=np.sum(w[sel]*vol[sel])*16.0**i/np.pi**2
    return np.linalg.norm(M,2), np.sqrt(lower), len(X)

print('N  ||T||_off/N (zero at e_2)   ||T||_off/N (no zero)   lower bound ||A_S||/N^2    size')
for N in (8,12,16,24,32,48):
    a,lo,sz=offnorm(N,omega); b,_,_=offnorm(N,omega_nozero)
    print(N, round(a/N,3), round(b/N,3), round(lo/N**2,3), sz, flush=True)
