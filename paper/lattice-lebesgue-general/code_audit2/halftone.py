# Curated by Paata Ivanisvili
"""Theorem 1.5 and Proposition 8.1 on a grid: properties of Phi, Wiener norms for n = 1, sections and connectedness for n = 2. Evidence only."""
import numpy as np
from scipy import ndimage
r=1/20
def bump(x): 
    x=(x+.5)%1-.5; y=np.zeros_like(x); m=abs(x)<r; y[m]=np.exp(-1/(1-(x[m]/r)**2)); return y
g=np.linspace(-.5,1.5,400001); B=np.cumsum(bump(g)); Z=B[np.searchsorted(g,.5)]-B[np.searchsorted(g,-.5)]; B/=Z
F=lambda x:np.interp(x,g,B)                      # distribution function on [-.5,1.5], period mass 1
def Phi(u,t):                                    # mass of rho on the arc [u-t,u], u in [0,1), t in [0,1]
    u=u%1.; lo=u-t; k=np.floor(lo+.5); return (F(u-np.floor(u+.5))+np.floor(u+.5))-(F(lo-k)+k)
S=lambda s:np.where(s<=0,0,np.where(s>=1,1,np.exp(-1/np.clip(s,1e-9,1))/(np.exp(-1/np.clip(s,1e-9,1))+np.exp(-1/np.clip(1-s,1e-9,1)))))
chi=lambda x:1-S(abs(x)-1)
# (a),(b)
u=np.random.default_rng(0).random(200000); t=np.random.default_rng(1).random(200000); P=Phi(u,t)
one=(u>=r)&(u<=t-r); zero=(u>=t+r)&(u<=1-r)
print("Phi in [0,1]:",P.min()>=-1e-9 and P.max()<=1+1e-9," =1 on [r,t-r]:",abs(P[one]-1).max()<1e-6," =0 on [t+r,1-r]:",abs(P[zero]).max()<1e-6," strictly between elsewhere (share):",round(np.mean((P[~one&~zero]>1e-9)&(P[~one&~zero]<1-1e-9)),4))
# n=1: Wiener norm does not depend on M
n=2**20; x=(np.arange(n)/n-.5)*16; A=lambda f:np.abs(np.fft.fft(f)).sum()/n
th0=chi(x); print("n=1: |theta_0|_A = %.3f"%A(th0)); 
for M1 in (8,32,128):
    th1=Phi(M1*x,th0); print("  M1=%d: |theta_1|_A = %.3f, |S_1|/|S_0| = %.3f"%(M1,A(th1),np.mean((th1>1e-9)&(th1<1-1e-9))/np.mean((th0>1e-9)&(th0<1-1e-9))),end="")
    print("; theta_2 with M2 = 16 M1, 64 M1:",[round(A(Phi(k*M1*x,th1)),3) for k in (16,64)])
# n=2: sections and connectedness
m=2401; y=np.linspace(-2,2,m); X1,X2=np.meshgrid(y,y,indexing='ij'); th=chi(X1)*chi(X2); Ms=(2,5,11)
for i,M in enumerate(Ms):
    th=Phi(M*X1,th); E=th>1-1e-7; I=ndimage.binary_erosion(E); ok=True
    for row in range(m):
        c=np.flatnonzero(E[row]); 
        if len(c): ok&=(len(c)==c[-1]-c[0]+1) and abs(y[c[0]]+y[c[-1]])<1e-9 and y[c[-1]]>=1-1e-9
    lab1=ndimage.label(E)[1]; W=E|E.T; lab2=ndimage.label(W)[1]
    print("n=2, step %d (M=%d): nonempty sections are symmetric intervals containing [-1,1]: %s; components of E_i: %d, of E_i and its reflection together: %d"%(i+1,M,ok,lab1,lab2),flush=True)
