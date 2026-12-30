# Curated by Paata Ivanisvili
"""Third reader's own check, second version: x-quadrature graded towards the edges a, b (width v), v from 1e-5; the part v<1e-5 is <= n*k*1e-10."""
import numpy as np
from scipy.special import ndtr,log_ndtr
from numpy.polynomial.legendre import leggauss
phi=lambda x:np.exp(-x*x/2)/np.sqrt(2*np.pi)
X0,W0=leggauss(24)
def grid(a,b,v):
    L=b-a; k=[0]; u=v/2
    while u<L/2: k.append(u); u*=2
    k.append(L/2); k=np.array(k); e=np.concatenate([a+k,(b-k)[::-1][1:]]); l,r=e[:-1],e[1:]
    return ((r-l)[:,None]/2*X0+(l+r)[:,None]/2).ravel(),((r-l)[:,None]/2*W0).ravel()
def diffcdf(p,q): # Phi(q)-Phi(p), stable
    return np.where(p>0,ndtr(-p)-ndtr(-q),ndtr(q)-ndtr(p))
def trace(q,j,M,n,N=20,vmin=1e-5,vmax=4000.):
    a=np.sqrt(2*np.log(q)/(q*q-1)); b=q*a; g=2*diffcdf(np.array(a),np.array(b)); th=1/(M*g**j)
    def EA(v):
        x,w=grid(a,b,v); w=w*2*phi(x)/g
        P=diffcdf((a-x)/v,(b-x)/v)+diffcdf((a+x)/v,(b+x)/v)
        D=(phi((x-a)/v)-phi((x-b)/v)+phi((x+b)/v)-phi((x+a)/v))/v
        H=(w*P).sum(); h=(w*x*D).sum(); G=2*diffcdf(np.array(a/v),np.array(b/v)); e=np.exp(-x*x/(2*v*v)); W=(w*e).sum(); V=(w*x*x/v**2*e).sum()
        return th*(H**j+(M-1)*(G*W)**j), th*j*(h*H**(j-1)-(M-1)*G**j*V*W**(j-1))
    xs,ws=leggauss(N); ed=np.exp(np.linspace(np.log(vmin),np.log(vmax),61)); tot=0; neg=0
    for l,r in zip(np.log(ed[:-1]),np.log(ed[1:])):
        for y,c in zip(xs,ws):
            v=np.exp((r-l)/2*y+(l+r)/2); E,A=EA(v); t=(r-l)/2*c*v*(-2*n*A*E**(n-1)); tot+=t; neg+=min(t,0)
    return th,g,tot,neg
if __name__=='__main__':
    for (s,d,q,j,M,n,cert) in ((18,18432,11353/2000,18,1024,1,'-0.00025 +- 0.00001'),(20,160,10481/2000,5,8,4,'-0.00067 +- 0.00001'),(24,72,2991/500,3,3,8,'-0.0050 +- 0.0001'),(26,78,4.0,2,3,13,'-0.0040 +- 0.0006'),(28,56,6337/1000,2,2,14,'-0.00034 +- 0.00005'),(30,60,6337/1000,2,2,15,'-0.0115 +- 0.0001')):
        assert n*j==s and n*M*j==d
        r=[trace(q,j,M,n,N) for N in (12,20)]; print((s,d),'theta=%.5f g=%.5f tr I/c = %.7f (coarser rule %.7f)  negative part %.4f  certified by the auditor: %s'%(r[1][0],r[1][1],r[1][2],r[0][2],r[1][3],cert))
