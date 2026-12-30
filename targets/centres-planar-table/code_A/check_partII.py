# Curated by Paata Ivanisvili
# numerical checks for Part II (case 6): identity J = -1/2 int M^2 cos, side-gap integral formula, pair condition, midpoint lemma
import numpy as np
from explore import feats
from scipy.spatial import ConvexHull
pi=np.pi
rng=np.random.default_rng(3)
def M_of(V,th):
    # V ccw polygon, normal angle theta measured clockwise from e=(0,1): u=(sin th, cos th)
    W=np.roll(V,-1,axis=0); E=W-V; l=np.hypot(E[:,0],E[:,1]); nx,ny=E[:,1]/l,-E[:,0]/l
    a=np.arctan2(nx,ny)  # theta of edge normals in (-pi,pi]
    N=np.array([(l*(a<=t)).sum() for t in th]); return N,a,l
err=0
for it in range(200):
    P=rng.normal(size=(rng.integers(3,12),2)); V=P[ConvexHull(P).vertices]
    L,A,g,b,s=feats(V); V=V*2*pi/L; L,A,g,b,s=feats(V)
    th=(np.arange(200000)+.5)/200000*2*pi-pi
    a=None
    N,a,l=M_of(V,th[:1])
    o=np.argsort(a); N=np.r_[0,np.cumsum(l[o])][np.searchsorted(a[o],th,side='right')]
    M=N-(th+pi)
    J=-.5*(M**2*np.cos(th)).mean()*2*pi
    err=max(err,abs(J-L*(b-s)[1]))
print('identity error',err)
# R(chi,eps)
for it in range(5):
    q=rng.uniform(-.5,1.4); p=rng.uniform(.8,1.55); chi=pi-p-q
    if chi<=0.1: continue
    B=-np.cos(q)*(chi*np.sin(p)-np.cos(p)-np.cos(q))/(1-np.cos(chi))
    x=np.linspace(0,chi,20001); D=x*np.sin(q+x)+np.cos(q+x)-np.cos(q)+B*(1-np.cos(x))/np.cos(q)
    R=np.trapezoid(D,x); e=pi/2-p
    A1=2*(1-np.cos(chi))-chi*np.sin(chi)-(chi-np.sin(chi))**2/(1-np.cos(chi)); A2=chi*(2+np.cos(chi))-3*np.sin(chi)
    print('D(end)',D[-1],'R',R,'formula',A1*np.cos(e)+A2*np.sin(e))
