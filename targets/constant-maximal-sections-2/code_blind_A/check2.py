# Curated by Paata Ivanisvili
# d=3: P_K(u)-A_K(u,s) computed from the boundary points X=grad h (shoelace), versus (1/2) int (s-d_u f)^2
import numpy as np
from math import pi
def make(eps,seed=0):
    r=np.random.default_rng(seed)
    c=[r.normal(size=3) for _ in range(6)]; w=r.normal(size=4)
    cs=[ci/np.linalg.norm(ci) for ci in c]
    def F(t):
        c0,c1,c2,c3,c4,c5=cs
        return w[0]*(c0 @ t)*(c1 @ t)*(c2 @ t)+w[1]*(c3 @ t)**5+w[2]*(c4 @ t)**2+w[3]*(c5 @ t)**4
    def h(x):
        n=np.sqrt((x**2).sum(0)); return n*(1+eps*F(x/n))
    return F,h
def gradh(h,x,st=1e-3):
    g=np.zeros_like(x)
    for j in range(3):
        E=np.zeros((3,1));E[j]=st
        g[j]=(h(x-2*E)-8*h(x-E)+8*h(x+E)-h(x+2*E))/(12*st)
    return g
def area(P):
    # spectral area of closed curve sampled uniformly in the parameter
    x,y=P; N=len(x); k=np.fft.fftfreq(N,1/N)
    dy=np.fft.ifft(1j*k*np.fft.fft(y)).real; dx=np.fft.ifft(1j*k*np.fft.fft(x)).real
    return .5*np.sum(x*dy-y*dx)*2*pi/N
def test(eps,seed):
    F,h=make(eps,seed)
    r=np.random.default_rng(100+seed)
    Q,_=np.linalg.qr(r.normal(size=(3,3))); u,e1,e2=Q[:,0],Q[:,1],Q[:,2]
    N=256; t=np.arange(N)*2*pi/N
    om=np.outer(e1,np.cos(t))+np.outer(e2,np.sin(t))
    U=u[:,None]
    X0=gradh(h,om); P0=area(np.array([e1 @ X0,e2 @ X0]))
    b=u @ X0
    def A(s):
        q=(s-b).copy()
        for _ in range(50):
            X=gradh(h,om+q*U); val=u @ X-s
            X2=gradh(h,om+(q+1e-4)*U); dv=(u @ X2-u @ X)/1e-4
            q-=val/dv
            if np.abs(val).max()<1e-13: break
        X=gradh(h,om+q*U)
        return area(np.array([e1 @ X,e2 @ X]))
    s0=b.mean()
    V=((b-b.mean())**2).sum()*2*pi/N
    for s in (s0,s0+2*eps):
        E=.5*((s-b)**2).sum()*2*pi/N
        print(f"eps={eps:.0e} s-s0={s-s0:.1e}  P-A={P0-A(s):.6e}  half int (s-b)^2={E:.6e} ratio={(P0-A(s))/E:.5f}  V/2={V/2:.3e}")
for eps in (3e-2,1e-2,3e-3,1e-3):
    for seed in (0,1): test(eps,seed)
