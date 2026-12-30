# Curated by Paata Ivanisvili
# grid test for G'_p: does the zero of the limit from a non-odd start move to 0 when the mesh is refined? (uniform grid, plain sums) ; sup q int(kB)^q/D
import numpy as np
from math import sqrt,pi
from lam import lam1
def sup(q,n,it,x0,sub=0.0):
    p=q/(q-1); X=np.linspace(-9,9,n)+sub; d=X[1]-X[0]; G=np.exp(-X*X/2)/sqrt(2*pi)*d; G/=G.sum(); w=p-1; h=np.exp(-abs(X-x0)/w)
    old=0
    for k in range(it):
        f=np.cumsum(h)*d-h*d/2; m=(f*G).sum(); f-=m; y=np.sign(f)*abs(f)**(p-1); yc=y-(y*G).sum(); a=yc*G; I=np.cumsum(a[::-1])[::-1]-a/2; J=-(np.cumsum(a)-a/2)
        u=np.maximum(np.where(X>0,I,J),0)/(G/d); val=q*(2/pi)**(q/2)*(u**q*G).sum()/(abs(f)**p*G).sum(); h=u**(q-1); h/=(h**p*G).sum()**(1/p)
        if abs(val-old)<1e-13: break
        old=val
    i=np.argmax(f>0); z=X[i-1]-f[i-1]*d/(f[i]-f[i-1]); return val,z,k
for q in (12.,20.):
    p=q/(q-1); ex=q*(2/pi)**(q/2)*lam1(0.,p)**-(q-1); print(f"q={q}: value for the odd function {ex:.6f}")
    for n in (9001,18001,36001,72001):
        v,z,k=sup(q,n,20000,.3); print(f"   dx={18/(n-1):.5f}: limit value {v:.6f} (difference {v-ex:+.2e}), zero {z:+.5f}, iterations {k}")
