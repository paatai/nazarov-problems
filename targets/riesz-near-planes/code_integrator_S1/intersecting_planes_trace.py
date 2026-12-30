# Curated by Paata Ivanisvili
"""Third reader's own check (floating point) of the overlapping families: all coordinate j-planes of R^k, n-fold product, s=nj, d=nk.
For x in V_S and the plane T with |S cap T|=m: Theta_T(x,tau)=prod_{S cap T}P_tau1_I(x_i) prod_{T-S}G prod_{S-T}e^{-x_i^2/2tau}; number of such T: C(j,m)C(k-j,j-m).
Also the one-variable condition of Lemma O: sup over t<=1 of theta*C(k-m,j-m)*R(t)^m*G(t)^(j-m), 1<=m<=j-1, and P(chi^2_5<=b^2)<=g."""
import numpy as np
from math import comb
from scipy.stats import chi2
from scipy.optimize import brentq
from orthogonal_planes_trace import phi,grid,diffcdf
from numpy.polynomial.legendre import leggauss
def par(q): a=np.sqrt(2*np.log(q)/(q*q-1)); return a,q*a,2*float(diffcdf(np.array(a),np.array(q*a)))
def trace(q,j,k,n,N=20,vmin=1e-5,vmax=4000.):
    a,b,g=par(q); th=1/(comb(k,j)*g**j); L=[(m,comb(j,m)*comb(k-j,j-m)) for m in range(max(0,2*j-k),j+1)]
    def EA(v):
        x,w=grid(a,b,v); w=w*2*phi(x)/g
        P=diffcdf((a-x)/v,(b-x)/v)+diffcdf((a+x)/v,(b+x)/v); D=(phi((x-a)/v)-phi((x-b)/v)+phi((x+b)/v)-phi((x+a)/v))/v
        H=(w*P).sum(); h=(w*x*D).sum(); G=2*float(diffcdf(np.array(a/v),np.array(b/v))); e=np.exp(-x*x/(2*v*v)); W=(w*e).sum(); V=(w*x*x/v**2*e).sum(); E=A=0
        for m,c in L:
            E+=c*H**m*(G*W)**(j-m)
            A+=c*G**(j-m)*((m*h*H**(m-1)*W**(j-m) if m else 0)-((j-m)*V*W**(j-m-1)*H**m if m<j else 0))
        return th*E,th*A
    xs,ws=leggauss(N); ed=np.linspace(np.log(vmin),np.log(vmax),61); tot=0
    for l,r in zip(ed[:-1],ed[1:]):
        for y,c in zip(xs,ws):
            v=np.exp((r-l)/2*y+(l+r)/2); E,A=EA(v); tot+=(r-l)/2*c*v*(-2*n*A*E**(n-1))
    return a,b,g,th,tot
def lemO(q,j,k):
    a,b,g=par(q); th=1/(comb(k,j)*g**j); t=np.exp(np.linspace(np.log(1e-6),0,6001)); G=chi2.cdf(b*b/t,1)-chi2.cdf(a*a/t,1)
    R=np.zeros_like(t); i=1
    I=np.unique(np.concatenate([np.arange(1,400),np.round(np.exp(np.linspace(np.log(400),np.log(3e6),400))).astype(int)]))
    for i in I: R=np.maximum(R,chi2.cdf(b*b/t,2*i+1)-chi2.cdf(a*a/t,2*i+1))
    return [float((th*comb(k-m,j-m)*R**m*G**(j-m)).max()) for m in range(1,j)], float(chi2.cdf(b*b,5)), g
if __name__=='__main__':
    for j,k,n in ((2,3,20),(2,3,19),(2,3,18),(3,5,12),(4,5,15),(4,5,14),(4,5,13),(5,7,9),(5,7,8),(5,6,12)):
        q=brentq(lambda q:comb(k,j)*par(q)[2]**j-1,1.05,60)+1e-4; a,b,g,th,t=trace(q,j,k,n); s,c5,g=lemO(q,j,k)
        print('j=%d k=%d n=%d (s,d)=(%d,%d) d-s=%d q=%.4f a=%.4f theta=%.5f tr I/c=%.6f | Lemma O: sup %s, P(chi5^2<=b^2)=%.3f <= g=%.3f: %s'%(j,k,n,n*j,n*k,n*(k-j),q,a,th,t,['%.3f'%x for x in s],c5,g,c5<=g))
