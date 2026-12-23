# Curated by Paata Ivanisvili
# Theorem 3(b): P(G in T_R) -> 0 for a field with spectral density chi(|xi|)^2, chi smooth with support in [0.6,1] (so int k = 0
# and Severo's theorem does not apply).  G = field conditioned to have a singular zero at 0 (d = 2).
# T_R: D^2G(0) indefinite, and the two positive cones at 0 lie in different components of {G - eps > 0} in B_R, both reaching dB_R.
# The complementary event contains Good_R (Lemma 10.1): P(G not in Good_R) <= 2 P(G in T_R).
import numpy as np, sys
from scipy import ndimage as ndi
rng=np.random.default_rng(int(sys.argv[1])); ns=int(sys.argv[2]); T=int(sys.argv[3]); M=int(sys.argv[4]); lo=float(sys.argv[5])
k=np.fft.fftfreq(M,1/M); kx,ky=np.meshgrid(k,k,indexing='ij'); r=np.hypot(kx,ky)/T
def bump(t):
    out=np.zeros_like(t); m=np.abs(t)<1; out[m]=np.exp(-1/(1-t[m]**2)); return out
if lo>0: chi=bump((r-(1+lo)/2)/((1-lo)/2))           # band [lo,1]
elif lo==0: chi=bump(r)                                # chi(0) != 0: Severo's case, for comparison
else:                                                  # lo<0: 90% of the variance on the thin ring 0.98<=|xi|<=1, 10% on the band [0.6,1]
    b1=bump((r-0.8)/0.2); b2=((r>=0.98)&(r<=1.0)).astype(float)
    chi=np.sqrt(0.1*b1**2/(b1**2).sum()+0.9*b2/b2.sum())
amp=chi/np.sqrt((chi**2).sum())
h=2*np.pi/M
# covariances with U = (f, f_x/T, f_y/T)(0); convention f(x) = Re or Im of sum_k z_k amp_k exp(-i k.x)
S=amp**2
c0=np.real(np.fft.fft2(S)); sx=np.real(np.fft.fft2(S*(1j*kx/T))); sy=np.real(np.fft.fft2(S*(1j*ky/T)))
v0=c0[0,0]; v1=(S*(kx/T)**2).sum(); v2=(S*(ky/T)**2).sum()
# polar distances
d=np.minimum(np.arange(M),M-np.arange(M))*h*T
X,Y=np.meshgrid(d,d,indexing='ij'); dist=np.hypot(X,Y)
Rs=[6,12,24,48,96]; Rs=[R for R in Rs if R<np.pi*T*0.98]
sh=M//2; dist=np.roll(dist,(sh,sh),(0,1))
r0=max(3.0*h*T,0.25)
ring=(dist>r0)&(dist<=r0+1.5*h*T)
cnt={R:0 for R in Rs}; sad=0; err=0
for n in range(ns):
    z=(rng.standard_normal((M,M))+1j*rng.standard_normal((M,M)))
    F=np.fft.fft2(z*amp); A=(z*amp*(-1j*kx/T)).sum(); B=(z*amp*(-1j*ky/T)).sum()   # real and imaginary part: independent copies
    for part in (np.real,np.imag):
        f=part(F)
        g=f-c0/v0*f[0,0]-sx/v1*part(A)-sy/v2*part(B)
        err=max(err,abs(g[0,0]),abs(g[1,0]-g[-1,0])/(2*h*T),abs(g[0,1]-g[0,-1])/(2*h*T))
        g=np.roll(g,(sh,sh),(0,1))
        pos=g>0
        # number of positive arcs on the small ring
        lab,nl=ndi.label(pos&ring,structure=np.ones((3,3)))
        if nl!=2: continue
        sad+=1
        pos2=pos&(dist>r0)
        for R in Rs:
            m=pos2&(dist<=R)
            L,_=ndi.label(m)
            l1=np.unique(L[lab==1]); l2=np.unique(L[lab==2]); l1=l1[l1>0]; l2=l2[l2>0]
            if len(l1)==0 or len(l2)==0: continue
            if np.intersect1d(l1,l2).size: break          # joined inside B_R: never separated for larger R
            edge=(dist>R-1.5*h*T)&(dist<=R)
            e=np.unique(L[edge])
            if np.intersect1d(l1,e).size and np.intersect1d(l2,e).size: cnt[R]+=1
            else: break
N=2*ns
print(f"T={T} M={M} band=[{lo},1] fields={N} indefinite Hessian: {sad/N:.3f}  (largest |G(0)|, |dG(0)| by differences: {err:.1e})")
print("  R (in units 1/T):  "+"  ".join(f"{R}: {cnt[R]/N:.4f}+-{np.sqrt(max(cnt[R],1))/N:.4f}" for R in Rs))
