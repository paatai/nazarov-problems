# Curated by Paata Ivanisvili
# Numerical test (evidence only) of constructor_A4.md: phi(xi) -> nu''(0) as xi -> 0 (this gives (9.11) and Theorem 22(b),(c) at the nodal level), m=2.
# By (0.4) an independent wave e*cos(xi.x+U) changes the mean density of nodal components by (e^2/4) phi(xi) + O(e^4); a constant shift z of the level
# changes it by (z^2/2) nu''(0) + O(z^4). Both are measured with the SAME samples of F (paired second differences), e^2/2 = z^2:
#   ( N(F+g)+N(F-g)-2N(F) ) / (2 z^2 R^2),  g = z:  -> nu''(0)/2 ;   g = e cos(2 pi x_1/w + U):  -> phi(xi)/2,  |xi| = 2 pi/w.
# Field: periodic, spectral density |xi|^{alpha-2} exp(-|xi|^2) (alpha<2), on a torus 2 times larger than the window; mesh 0.4, side R=n*0.4.
# usage: response.py alpha z seed n:samples w1,w2,...
import os, sys, time
os.environ["OPENBLAS_NUM_THREADS"]="1"
import numpy as np
from two_waves import count
al=float(sys.argv[1]); z=float(sys.argv[2]); rng=np.random.default_rng(int(sys.argv[3])); n,ns=map(int,sys.argv[4].split(':')); ws=[float(w) for w in sys.argv[5].split(',')]
h=0.4; N=2*n; k=2*np.pi*np.fft.fftfreq(N,h); kx,ky=np.meshgrid(k,k,indexing='ij'); r=np.hypot(kx,ky); r[0,0]=1
s=r**(al-2)*np.exp(-r**2); s[0,0]=0; s/=s.sum(); amp=np.sqrt(s)*N; A=(n*h)**2; x=(np.arange(n)*h)[:,None]; t0=time.time(); rows=[]
for _ in range(ns):
    f=np.real(np.fft.ifft2(np.fft.fft2(rng.standard_normal((N,N)))*amp))[:n,:n]; c0=count(f)
    row=[(count(f+z)+count(f-z)-2*c0)/(2*z*z*A)]
    for w in ws:
        g=z*np.sqrt(2)*np.cos(2*np.pi*x/w+rng.uniform(0,2*np.pi)); row.append((count(f+g)+count(f-g)-2*c0)/(2*z*z*A))
    rows.append(row)
M=np.array(rows); m=M.mean(0); e=M.std(0,ddof=1)/np.sqrt(ns)
print("alpha=%.2f z=%.2f R=%.0f samples=%d: nu''(0)/2 = %.5f(%.5f); "%(al,z,n*h,ns,m[0],e[0])+"; ".join("w=%.0f: phi/2 = %.5f(%.5f), difference to nu''/2 %.5f(%.5f)"%(w,m[j+1],e[j+1],(M[:,j+1]-M[:,0]).mean(),(M[:,j+1]-M[:,0]).std(ddof=1)/np.sqrt(ns)) for j,w in enumerate(ws))+" | %.0fs"%(time.time()-t0),flush=True)
