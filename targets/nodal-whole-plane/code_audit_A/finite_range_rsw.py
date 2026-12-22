# Curated by Paata Ivanisvili
# Illustration for Theorem G (no part of a proof): crossing probabilities h(rho*b, b) for a finite-range colouring of the triangular lattice
# with strongly oscillating covariance (so without positive association) and independent flips with probability delta.
# Vertex (i,j) = i + j exp(i pi/3); neighbours (+-1,0),(0,+-1),(1,-1),(-1,1).  sigma_v = eta_v sgn (K*W)(v), K radial with bounded support.
import numpy as np, sys, time
from scipy.ndimage import label
rng=np.random.default_rng(3); T0=time.time(); budget=float(sys.argv[1]) if len(sys.argv)>1 else 120
L=512; delta=0.02; st=np.array([[0,1,1],[1,1,1],[1,1,0]])
i=np.arange(L); i=np.where(i>L//2,i-L,i); I,J=np.meshgrid(i,i)            # axis 0 = j, axis 1 = i
r2=I*I+I*J+J*J; r=np.sqrt(r2)
from scipy.special import j0
K=np.where(r<=9,j0(1.1*r)*np.cos(np.pi*r/18)**2,0.0)                      # radial kernel, support radius 9: range of dependence 18
Kh=np.fft.rfft2(K); cov=np.fft.irfft2(np.abs(Kh)**2,s=(L,L)); cov/=cov[0,0]
print("range of dependence 18, most negative correlation of the Gaussian field %.3f"%cov.min())
def sample():
    F=np.fft.irfft2(np.fft.rfft2(rng.normal(size=(L,L)))*Kh,s=(L,L)); s=F>0
    return s^(rng.random((L,L))<delta)
def crossed(s,a,b,j0_,i0_):
    jj=np.arange(b+1)[:,None]; w=int(a)+b//2+3; ii=np.arange(-(b//2)-1,w)[None,:]; re=ii+jj/2.0
    M=(re>=0)&(re<=a); S=s[(j0_+jj)%L,(i0_+ii)%L]&M; lab,n=label(S,structure=st)
    if n==0: return False
    A=np.unique(lab[M&(re<=0.5)]); B=np.unique(lab[M&(re>=a-0.5)]); c=np.intersect1d(A,B); return bool((c>0).any())
bs=[8,16,32,64,96]; rhos=[0.5,1.0,2.0,3.0]; cnt={(b,q):[0,0] for b in bs for q in rhos}; ns=0
while time.time()-T0<budget:
    s=sample(); ns+=1
    for b in bs:
        for q in rhos:
            for t in range(max(1,min(24,(L//(int(q*b)+b))**2))):
                c=cnt[(b,q)]; c[0]+=1; c[1]+=crossed(s,q*b,b,rng.integers(L),rng.integers(L))
print("samples",ns); print("b    "+"   ".join("h(%.1fb,b)"%q for q in rhos))
for b in bs: print("%3d  "%b+"   ".join("%.3f+-%.3f"%(cnt[(b,q)][1]/cnt[(b,q)][0],2*(cnt[(b,q)][1]/cnt[(b,q)][0]*(1-cnt[(b,q)][1]/cnt[(b,q)][0])/cnt[(b,q)][0])**.5) for q in rhos))
