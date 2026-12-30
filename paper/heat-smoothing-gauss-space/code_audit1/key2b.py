# Curated by Paata Ivanisvili
# the single value 1.0142 of key2.py (case G, n=1, p=12, tau=0.6): same K0, finer quadratures
import numpy as np
import sys; sys.argv=['x','5']
import importlib.util
src=open('key2.py').read().split("jobs=[")[0]; exec(src)
# reproduce the random stream
cs=None
for (p,tau) in [(2.0,.15),(2.0,.6),(2.5,.15),(2.5,.6),(4.0,.15),(4.0,.6),(12.0,.15)]:
    for _ in range(6): rng.normal(size=4); rng.normal(size=4)
c1=rng.normal(size=4)+1j*rng.normal(size=4); c2=rng.normal(size=4)+1j*rng.normal(size=4)
def val(c,p,tau,m,dH=14,scale=None):
    r=p/(p-1); L=np.exp(2*tau); A=(L+1)/2; B=(L-1)/2
    # composite grid: uniform in y, eta, with 3x3 refinement near the zeros of K0 by cell averaging of |K0|^(r-2)
    Y=np.linspace(-8.5*np.sqrt(A),8.5*np.sqrt(A),m); T=np.linspace(-8.5*np.sqrt(B),8.5*np.sqrt(B),m)
    h=Y[1]-Y[0]; k=T[1]-T[0]; y,e=np.meshgrid(Y,T,indexing='ij'); y=y.ravel(); e=e.ravel(); z=y+1j*e
    w=np.exp(-y*y/2/A-e*e/2/B)/(2*np.pi*np.sqrt(A*B))*h*k
    # normalisation used in key2 (L2 norms of monomials)
    nk=np.array([np.sqrt(np.sum(w*np.abs(z**j)**2)) for j in range(4)])
    co=c/nk; K=sum(co[j]*z**j for j in range(4)); roots=np.roots(co[::-1])
    # average of |K0|^(r-2) over the cell, by 40x40 midpoint subgrid offset, for cells near a zero
    s=np.abs(K)**(r-2)
    near=np.zeros(len(z),bool)
    for q in roots: near|=(np.abs(y-q.real)<4*h)&(np.abs(e-q.imag)<4*k)
    o=(np.arange(60)+.5)/60-.5; oy,oe=np.meshgrid(o*h,o*k)
    for i in np.where(near)[0]:
        zz=z[i]+oy+1j*oe; s[i]=np.mean(np.abs(sum(co[j]*zz**j for j in range(4)))**(r-2))
    a2=np.abs(K)**2*s
    ph1=-L/2*(y**2/A**2+e**2/B**2)+.5*(L/A+L/B); ph2=L*B/A**3*y**2+L*A/B**3*e**2-.5*L*L/(A*B)**2
    S=np.sqrt(w*s); M=np.array([z**j*S for j in range(dH+1)]).T; M=M/np.linalg.norm(M,axis=0)
    b=ph1*K*S/2; sol=np.linalg.lstsq(M,b,rcond=1e-12)[0]; res=np.sum(np.abs(M @ sol-b)**2)
    return res/(np.sum(w*ph2*a2)/4)
for m in (161,301,601,1001): print(m,'%.5f %.5f'%(val(c1,12.,.6,m),val(c2,12.,.6,m)),' degH 20: %.5f'%val(c2,12.,.6,m,20),flush=True)
