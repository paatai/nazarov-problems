# Curated by Paata Ivanisvili
# 3.3 (c),(d): (c) random starts give one eigenfunction; (d1) lam1(a,p) strictly increasing in a, (d2) inverse iteration for int|f'|^p / min_c int|f-c|^p on R
# from non-symmetric starts; (d3) random non-monotone, non-odd functions: Lam(p) min_c int|f-c|^p <= int|f'|^p
import numpy as np
from lam import lam1
rng=np.random.default_rng(5)
for p in (1.1,1.4,1.8,3.0):
    v=[]
    for k in range(4):
        c=rng.random(6)*3; w=.05+rng.random(6)*2; v.append(lam1(0.,p,start=lambda s:sum(np.exp(-((s-ci)/wi)**2) for ci,wi in zip(c,w))+1e-3))
    print(f"(c) p={p}: 4 random starts, max deviation of the eigenvalue {max(v)-min(v):.1e}, Lam={v[0]:.8f}")
for p in (1.1,1.3,1.8,3.0):
    a=np.linspace(-3,3,13); v=np.array([lam1(t,p,XM=t+9 if t>0 else 10.) for t in a]); print(f"(d1) p={p}: lam1(a)=",np.round(v,4)," increasing:",bool((np.diff(v)>0).all()))
x=np.linspace(-9,9,36001); dx=x[1]-x[0]; xm=(x[1:]+x[:-1])/2; g=np.exp(-xm**2/2)/np.sqrt(2*np.pi)*dx
def minc(f,p):
    lo,hi=f.min(),f.max()
    for _ in range(80):
        c=(lo+hi)/2; d=f-c; t=(np.sign(d)*abs(d)**(p-1)*g).sum(); lo,hi=(c,hi) if t>0 else (lo,c)
    return (lo+hi)/2
def ratio(h,p):
    f=np.cumsum(h)*dx-h*dx/2; c=minc(f,p); return (abs(h)**p*g).sum()/(abs(f-c)**p*g).sum(),f-c
for p in (1.1,1.3,1.8,3.0):
    L=lam1(0.,p); out=[]
    for start in (lambda x:np.exp(-(x-1.5)**2),lambda x:np.exp(-abs(x+2)*3)+.1*np.exp(-(x-1)**2),lambda x:1/(1+np.exp(4*(x-.7)))):
        h=start(xm)
        for k in range(400):
            r,f=ratio(h,p); psi=np.sign(f)*abs(f)**(p-1); I=np.cumsum((psi*g)[::-1])[::-1]-psi*g/2
            J=-(np.cumsum(psi*g)-psi*g/2); I=np.where(xm>0,I,J); u=np.maximum(I,0)/(g/dx); h=u**(1/(p-1)); h/=(abs(h)**p*g).sum()**(1/p)
        r,f=ratio(h,p); x0=xm[np.argmin(abs(f))]; out.append((round(float(r),6),round(float(x0),3)))
    print(f"(d2) p={p}: limits (ratio, zero x_0) from three non-symmetric starts: {out};  Lam={L:.6f}")
worst=9
for k in range(4000):
    p=rng.choice([1.05,1.1,1.3,1.6,2.,3.]); L=LL[p] if 'LL' in globals() and p in LL else lam1(0.,p); LL=globals().setdefault('LL',{}); LL[p]=L
    n=rng.integers(1,6); h=sum(rng.normal()*np.exp(-((xm-rng.normal()*1.2)/(.05+rng.random()*1.5))**2) for _ in range(n)); r,_=ratio(h,p); worst=min(worst,r/L)
print(f"(d3) 4000 random functions: smallest ratio/Lam = {worst:.5f} (must be >= 1)")
