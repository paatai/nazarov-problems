"""Curated by Paata Ivanisvili.
Evidence only: number of components of {F=ell} per unit area, contained in a box of side 32 (500 samples), for the planar field with covariance
(1+|x|^2)^(-3/2) and levels ell = 0, 0.5, ..., 2.5 standard deviations.  Purpose: is nu(ell) maximal at ell = 0?  (It is not.)
"""
import numpy as np
from scipy import ndimage
rng=np.random.default_rng(5)
T,n=32.0,640
freq=2*np.pi*np.fft.fftfreq(n,d=T/n); kx,ky=np.meshgrid(freq,freq,indexing="ij")
amp=np.exp(-0.5*np.hypot(kx,ky)); amp*=n/np.sqrt((amp**2).sum())
st=ndimage.generate_binary_structure(2,1)
lv=[0,.5,1,1.5,2,2.5]; S=np.zeros(len(lv)); S2=np.zeros(len(lv)); K=0
for _ in range(250):
    z=rng.standard_normal((n,n))+1j*rng.standard_normal((n,n)); f=np.fft.ifft2(z*amp)*n
    for g in (f.real,f.imag):
        K+=1
        for i,l in enumerate(lv):
            tot=0
            for s in (g>l,g<l):
                lab,k=ndimage.label(s,structure=st); e=np.unique(np.concatenate([lab[0],lab[-1],lab[:,0],lab[:,-1]])); tot+=k-(e>0).sum()
            S[i]+=tot; S2[i]+=tot*tot
m=S/K; sd=np.sqrt((S2/K-m*m)/K)
for l,a,b in zip(lv,m,sd): print("level %.1f: components per unit area in the box of side 32: %.5f +- %.5f"%(l,a/T**2,b/T**2))
