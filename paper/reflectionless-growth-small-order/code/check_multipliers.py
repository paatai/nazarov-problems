# Curated by Paata Ivanisvili
# Tests for the paper "Growth of reflectionless measures for Riesz transforms of order at most three". No proof uses them.
# Part 1: argument A of N_l(y) in (0,pi), and the bounds (3.14), (3.16), for 1 < s <= 3 and 0 < vt < vt_0 (Lemma 3.7).
# Part 2: the same sign for pairs with s > 3 that satisfy the strict digamma inequality (6.1), small vt (Remark 6.1).
import numpy as np
from scipy.special import loggamma, digamma
def th(x,y): return loggamma(x+1j*y).imag
def A(l,y,s,d,vt):
    a=(s+1)/2; p=(l-1-vt)/2; q=(l+d-s+vt)/2
    if p>0: return th(p+a,y)-th(p,y)-th(q+a,y)+th(q,y)
    return th(p+a,y)-th(p+1,y)+np.pi/2+np.arctan(-p/y)-th(q+a,y)+th(q,y)
y=np.logspace(-6,4,4001); L=list(range(0,40))+[60,100,300,1000]
n=0; mn=9; mx=9; bad=0
for d in [2,3,4,5,6,8,12,20,58,200,2000]:
    for s in [1.02,1.3,1.7,2.0,2.4,2.8,2.99,3.0]:
        if s>=d: continue
        v0=min((s-1)/4,np.arctan(2/(d+2))/32)
        for vt in [1e-8*v0,1e-3*v0,.3*v0,.99*v0]:
            for l in L:
                v=A(l,y,s,d,vt); n+=1; mn=min(mn,v.min()); mx=min(mx,((np.pi-v)/np.minimum(1,y)).min())
                if (v<=0).any() or (v>=np.pi).any(): bad+=1
                if l==0:
                    e0=(d+1+vt)/2
                    if (v>np.pi-.5*np.arctan(y/e0)+1e-9).any() or (v<np.arctan((1+vt)/2/y)-1e-9).any(): bad+=1; print('bound',d,s,vt)
print('part 1: cases',n,'violations',bad,'min A',mn,'min (pi-A)/min(1,y)',mx)
G=lambda s,d: digamma(1.5)+digamma((d+1)/2)-digamma(s/2)-digamma((d-s)/2)
n=0; bad=0; w=9
for d,s in [(5,4),(6,4),(6,5),(8,4),(8,5),(8,6),(9,4.5),(10,5),(11,5.5),(11,4),(11,8),(12,9),(20,17),(20,18),(20,17.4),(58,55),(58,56),(200,197),(15,4),(12,5)]:
    assert G(s,d)>0,(d,s,G(s,d))
    for vt in [1e-8,1e-5,1e-4,1e-3]:
        for l in L:
            v=A(l,y,s,d,vt); n+=1; w=min(w,((np.pi-v)/np.minimum(1,y)).min())
            if (v<=0).any() or (v>=np.pi).any(): bad+=1; print('viol',d,s,vt,l,v.min(),(np.pi-v).min())
print('part 2: cases',n,'violations',bad,'min (pi-A)/min(1,y)',w)
