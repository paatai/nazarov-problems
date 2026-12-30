# Curated by Paata Ivanisvili
"""Numerical check of (3.2) and of the bounds in III.3 for random smooth bodies h=1+sum of harmonics (L=2 pi)."""
import numpy as np
rng=np.random.default_rng(3); n=20000; th=-np.pi/2+2*np.pi*(np.arange(n)+.5)/n; dt=2*np.pi/n; half=n//2; worst=-9
for trial in range(400):
    K=rng.integers(2,12); h=np.ones(n); dh=np.zeros(n); S=np.ones(n); N=th.copy()
    amp=rng.random()*.9
    ks=np.arange(2,K+1); A=rng.normal(size=K-1)/(ks**2-1); Bc=rng.normal(size=K-1)/(ks**2-1); 
    def ser(f): return sum(f(k,a,b) for k,a,b in zip(ks,A,Bc))
    s=ser(lambda k,a,b:(1-k*k)*(a*np.cos(k*th)+b*np.sin(k*th))); sc=amp/max(1e-9,-s.min()); A*=sc; Bc*=sc
    h=1+ser(lambda k,a,b:a*np.cos(k*th)+b*np.sin(k*th)); dh=ser(lambda k,a,b:k*(-a*np.sin(k*th)+b*np.cos(k*th))); S=1+ser(lambda k,a,b:(1-k*k)*(a*np.cos(k*th)+b*np.sin(k*th)))
    M=ser(lambda k,a,b:(1-k*k)/k*(a*np.sin(k*th)-b*np.cos(k*th)))      # M'=S-1
    J=-.5*(M**2*np.cos(th)).sum()*dt
    U=slice(0,half); L=slice(half,n); c=np.cos(th[U]); si=np.sin(th[U]); w=h[U]+h[L]; dw=dh[U]+dh[L]
    pts=np.stack([h*np.sin(th)+dh*np.cos(th),h*np.cos(th)-dh*np.sin(th)],1); D=np.sqrt(w**2+dw**2).max()
    D=max(D,w.max()); xi=D-w; Mo=.5*(M[U]-M[L]); H=(M[U]+M[L])-dw
    J2=.5*(xi*c*(S[L]-S[U])).sum()*dt+(xi*Mo*si).sum()*dt-(H*Mo*c).sum()*dt
    b1=(np.abs(Mo)<=.5*(np.pi-D+xi)+1e-9).all(); b2=(H.max()-H.min())<=np.pi*(D-2)+1e-6
    first=.5*(xi*c*(S[L]-S[U])).sum()*dt; b3=first<=((1.5*D*xi-.75*xi**2)*c).sum()*dt+1e-9
    E=np.pi*(D-2)*(np.sqrt(9*D*D/4+(np.pi-D)**2/4)+.5*(np.pi-D)+np.pi/4*(D-2))
    worst=max(worst,abs(J)/E); 
    if abs(J-J2)>1e-6 or not(b1 and b2 and b3) or abs(J)>E: print('PROBLEM',trial,J,J2,b1,b2,b3,E)
print('400 random bodies: (3.2) and all bounds confirmed; max |J|/E(D) =',round(worst,4))
