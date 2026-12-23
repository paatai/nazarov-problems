"""Illustration only: crossing probabilities at level 0 and the diameter of the domain of the origin for
   kappa(x)=(b-|x|^2)e^{-|x|^2/2}, b=2.5 (covariance negative for |x|>1.58).  Torus of N^2 points, spacing h; connectivity of the
   triangular lattice (self-dual, so the square is crossed with probability 1/2 exactly also in the discrete model)."""
import numpy as np, sys
from scipy.ndimage import label
rng=np.random.default_rng(7); N,h,b,M=512,.4,2.5,int(sys.argv[1])
w=2*np.pi*np.fft.fftfreq(N,h); W2=w[:,None]**2+w[None,:]**2; amp=np.sqrt((b-2+W2)*np.exp(-W2/2))
S=np.array([[1,1,0],[1,1,1],[0,1,1]]); sizes=(12,24,48,96); cnt={(s,r):[0,0] for s in sizes for r in (1,2,3)}; diam=[]
def crossed(A):
    L,_=label(A,S); return np.intersect1d(L[:,0][L[:,0]>0],L[:,-1][L[:,-1]>0]).size>0
for it in range(M):
    z=rng.normal(size=(N,N))+1j*rng.normal(size=(N,N)); g=np.fft.ifft2(amp*z)
    for G in (g.real,g.imag):
        A=G>0
        for s in sizes:
            for r in (1,2,3):
                for i in range(0,N-s+1,2*s):
                    for j in range(0,N-r*s+1,(r+1)*s):
                        c=cnt[s,r]; c[0]+=crossed(A[i:i+s,j:j+r*s]); c[1]+=1
        c0=N//2; L,_=label(A==A[c0,c0],S); ii,jj=np.nonzero(L==L[c0,c0])
        diam.append(h*max(np.ptp(ii),np.ptp(jj)))        # larger side of the bounding box
for r in (1,2,3): print("ratio %d:"%r,"  ".join("s=%.1f: %.3f+-%.3f"%(s*h,cnt[s,r][0]/cnt[s,r][1],(.25/cnt[s,r][1])**.5) for s in sizes))
d=np.array(diam); print("P(diam G_0 > R):","  ".join("%g: %.3f"%(R,(d>R).mean()) for R in (3,6,12,24,48,96)))
