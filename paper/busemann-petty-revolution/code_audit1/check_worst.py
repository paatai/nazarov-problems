"""Worst errors of Lemma 5.2 over all test normals at two resolutions; the cylinder is not a minimizer of |Pi K||K|^(1-n). Evidence only."""
import numpy as np
from check_projection import *
for n in (3,4,5,6,9):
    out=[]
    for m in (800,3200):
        w=wv=0
        for N in (Smooth(1,1.6,2.5,1.5),Smooth(1.4,.7,1.4,3),Smooth(1,1,2,2)):
            N.pieces=(lambda m=m,N=N: Smooth.pieces(N,m))
            for u in (0.05,0.6,1.7,12.0):
                a=cauchy_point(N,n,u); b=section_point(N,n,u,m)
                w=max(w,abs(a[0]/b[0]-1),abs(a[1]/b[1]-1))
                r,s,t=b[2:]; x=np.sqrt(r*r+s*s)
                ok=(r>1e-3*N.R)&(r<.999*N.R)&(t>1e-3)&(s>1e-3)
                wv=max(wv,np.max(np.abs(N.normal_v(x[ok],t[ok])*u*x[ok]/s[ok]-1)))
        out.append((m,w,wv))
    print("n",n,[f"nodes {m}: Cauchy/(5.2) {w:.1e}, v-relation {v:.1e}" for m,w,v in out])
# cylinder against ball: |Pi Q||Q|^(1-n) / (|Pi B||B|^(1-n))
from scipy.special import gammaln
lo=lambda m: m/2*np.log(np.pi)-gammaln(m/2+1)
r=[np.exp(np.log(2)+(n-1)*lo(n-2)+(n-2)*lo(n)-(2*n-3)*lo(n-1)) for n in range(3,2001)]
print("cylinder/ball ratio: n=3..6",[round(float(v),4) for v in r[:4]],"min over 3..2000",round(float(min(r)),4), "increasing", bool(np.all(np.diff(r)>0)))
