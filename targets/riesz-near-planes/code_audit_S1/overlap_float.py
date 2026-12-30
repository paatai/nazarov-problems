# Curated by Paata Ivanisvili
# float exploration: N-fold product of "all coordinate j-planes of R^k" with density theta 1{a<=|x_i|<=b}; s=jN, d=kN
import numpy as np
from math import comb, sqrt, log, pi, exp
from scipy.special import erf
from scipy.optimize import brentq
ph=lambda z: np.exp(-z*z/2)/sqrt(2*pi); Pd=lambda u,w:(erf(w/sqrt(2))-erf(u/sqrt(2)))/2
gx,gw=np.polynomial.legendre.leggauss(40)
def par(q): a=sqrt(2*log(q)/(q*q-1)); return a,q*a,2*Pd(a,q*a)
def tr(j,k,N,q):
    a,b,g0=par(q); th=1/(comb(k,j)*g0**j); tot=0; seg=[0,.03,.1,.2,.4,.7,1,1.5,2,3,5,8,14,30,100]
    for lo,hi in zip(seg,seg[1:]):
        for v,w in zip((hi-lo)/2*gx+(hi+lo)/2,(hi-lo)/2*gw):
            pts=sorted({a,b,*[a+c*v for c in (1,2,4,8) if a+c*v<b],*[b-c*v for c in (1,2,4,8) if b-c*v>a]}); X=np.concatenate([(y-x)/2*gx+(x+y)/2 for x,y in zip(pts,pts[1:])]); W=np.concatenate([(y-x)/2*gw for x,y in zip(pts,pts[1:])])*ph(X)*2/g0
            P=Pd((a-X)/v,(b-X)/v)+Pd((a+X)/v,(b+X)/v); D=(ph((X-a)/v)-ph((X-b)/v)+ph((X+b)/v)-ph((X+a)/v))/v
            Ah=W @ P; al=W @ (X*D); wh=W @ np.exp(-X*X/2/v/v); G=2*Pd(a/v,b/v); be=-G*(W @ (X*X/v/v*np.exp(-X*X/2/v/v))); B=wh*G
            E=A=0
            for l in range(max(0,2*j-k),j+1):
                c=comb(j,l)*comb(k-j,j-l); E+=c*Ah**l*B**(j-l); A+=c*((l*Ah**(l-1)*al*B**(j-l) if l else 0)+((j-l)*Ah**l*B**(j-l-1)*be if l<j else 0))
            tot+=w*th*A*(th*E)**(N-1)
    return -2*N*tot
if __name__=="__main__":
    print('check 28/56 type (2 orthogonal planes is not in this family); (j,k,N):')
    for j,k,N in ((4,5,15),(2,3,20),(3,5,12),(1,2,30),(5,6,12),(5,7,9),(3,4,18),(4,6,10),(4,7,8),(2,4,14)):
        gmin=max((comb(k-m,j-m)/comb(k,j))**(1/m) for m in range(1,j+1)); q=brentq(lambda q:par(q)[2]-gmin,1.01,60); a,b,g0=par(q)
        print((j,k,N),'s=%d d=%d codim %d: g0>=%.4f a=%.4f b=%.4f q=%.4f trace/c=%.5f ; with a=.3: %.5f'%(j*N,k*N,(k-j)*N,gmin,a,b,q,tr(j,k,N,q),tr(j,k,N,brentq(lambda q:par(q)[0]-.3,1.5,60))),flush=True)
