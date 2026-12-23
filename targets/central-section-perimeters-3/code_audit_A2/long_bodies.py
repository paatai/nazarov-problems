# Homogeneous form of Lemma 3.1, avg(1/rho) * avg(per)/(2 pi) < 1 + D/2, outside the range (1.3),(1.4): ellipsoids of revolution with semi-axes 1,1,a (polars of zonoids).  High precision 1D/2D quadrature.
import numpy as np
from scipy.special import ellipe
x,w=np.polynomial.legendre.leggauss(60)
def quad(f,br): return sum((w*f(.5*(p+q)+.5*(q-p)*x)).sum()*.5*(q-p) for p,q in zip(br[:-1],br[1:]))
for a in (1.2,2,3,6,10,20,50,100,1000,1/6.,1/20.,1/100.):
    # p(phi)=sqrt(cos^2/a^2+sin^2), rho=1/p ; per of the section with normal at angle g to the axis: ellipse with semi-axes 1 and m=1/sqrt(sin(g)^2/a^2+cos(g)^2)
    br=[0]+[np.pi/2*2.0**(-j) for j in range(24,-1,-1)]; bs=sorted(set(br+[np.pi/2-b for b in br]))
    p=lambda f:np.sqrt(np.cos(f)**2/a**2+np.sin(f)**2)
    avgp=quad(lambda f:p(f)*np.sin(f),bs); D=quad(lambda f:((np.sin(f)*np.cos(f)*(1-1/a**2))/p(f)**2)**2*np.sin(f),bs)
    def per(g): m=1/np.sqrt(np.sin(g)**2/a**2+np.cos(g)**2); M=np.maximum(m,1); k=np.minimum(m,1)/M; return 4*M*ellipe(1-k*k)
    A=avgp*quad(lambda g:per(g)*np.sin(g),bs)/(2*np.pi)
    print("a=%8.3f: D=%.4f  avg(1/rho)avg(per)/(2pi)=%.5f  1+D/2=%.5f  gap/D=%+.4f"%(a,D,A,1+D/2,(1+D/2-A)/D))
# linear images of the octahedron: p=|x1|+|x2|+|x3|/a (polar of a box, a zonotope); in every octant p=<x,n>, |grad p|^2=|n|^2-p^2
from scipy.special import ellipe
print("double pyramids conv(+-e1,+-e2,+-a e3):")
for a in (.05,.2,.5,1,2,3,6,10,30,100):
    n2=2+1/a**2; brf=[0]+[np.pi/2*2.0**(-j) for j in range(22,-1,-1)]; brf=sorted(set(brf+[np.pi/2-b for b in brf])); brt=np.linspace(0,np.pi/2,9)
    F=np.concatenate([.5*(p+q)+.5*(q-p)*x for p,q in zip(brf[:-1],brf[1:])]); WF=np.concatenate([w*.5*(q-p) for p,q in zip(brf[:-1],brf[1:])])
    T=np.concatenate([.5*(p+q)+.5*(q-p)*x for p,q in zip(brt[:-1],brt[1:])]); WT=np.concatenate([w*.5*(q-p) for p,q in zip(brt[:-1],brt[1:])])
    FF,TT=np.meshgrid(F,T,indexing='ij'); WW=WF[:,None]*WT*np.sin(FF)*8/(4*np.pi)
    P=np.sin(FF)*(np.cos(TT)+np.sin(TT))+np.cos(FF)/a; x2=np.maximum(n2/P**2-1,0); D=(WW*x2).sum(); avgp=(WW*P).sum(); Ecal=np.sqrt(1+x2)*ellipe(x2/(1+x2))*2/np.pi; mp=(WW*Ecal/P).sum(); A=avgp*mp
    lo,hi=mp**-1/P.max(),mp**-1/P.min()
    print("a=%7.2f: D=%.4f A=%.5f 1+D/2=%.5f gap/D=%+.4f ; range of rho after normalization: %.3f to %.3f (check avg p: %.6f = %.6f)"%(a,D,A,1+D/2,(1+D/2-A)/D,lo,hi,avgp,(2+1/a)/2))
