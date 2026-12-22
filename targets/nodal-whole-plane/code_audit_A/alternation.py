# Curated by Paata Ivanisvili
# Checks for Section 7 (deterministic facts (7.1)-(7.3)) on random plane waves: crossing components of the slit annulus S_phi(t,n)
# are found by labelling; q = number of crossing components (both signs) ; signs must alternate from left to right.
# Also: annulus version of the count: number of crossing components of {F>0} (=q+), of {F<0} (=q-): q+=q- if max>=2; (1,0),(0,1),(0,0),(1,1) are the other possible cases.
import numpy as np, sys, time
from scipy.ndimage import label
rng=np.random.default_rng(11); T0=time.time(); budget=float(sys.argv[1]) if len(sys.argv)>1 else 60
st=np.array([[1,1,0],[1,1,1],[0,1,1]])
def nb(B):
    t=np.zeros_like(B)
    for dy,dx in ((0,1),(0,-1),(1,0),(-1,0),(1,1),(-1,-1)): t|=np.roll(np.roll(B,dy,0),dx,1)
    return t
from collections import Counter
ann=Counter(); alt_bad=0; nsec=0; mono_bad=0; slit=Counter()
while time.time()-T0<budget:
    lam=rng.uniform(8,20); t=rng.uniform(10,30); n=t*rng.uniform(1.5,6); half=int(n)+4; N=2*half+1
    J=200; th=rng.uniform(0,2*np.pi,J); ph=rng.uniform(0,2*np.pi,J); x=np.arange(N)-half; k=2*np.pi/lam
    F=((np.exp(1j*(np.outer(x,k*np.sin(th))+ph))@np.exp(1j*np.outer(k*np.cos(th),x))).real)
    Y,X=np.mgrid[-half:half+1,-half:half+1]; d=np.hypot(X,Y); arg=np.arctan2(Y,X)
    A=(d>=t)&(d<=n); inn=nb(d<t)&A; out=nb(d>n)&A
    qs=[]
    for s in (1,-1):
        L,_=label((s*F>0)&A,structure=st); a=set(np.unique(L[inn]))&set(np.unique(L[out])); a.discard(0); qs.append(len(a))
    ann[tuple(qs)]+=1
    phi=rng.uniform(0.3,2.5); S=A&(np.abs(arg)>=phi)
    comps=[]
    for s in (1,-1):
        L,_=label((s*F>0)&S,structure=st); a=set(np.unique(L[inn&S]))&set(np.unique(L[out&S])); a.discard(0)
        for c in a:
            ang=np.mod(arg[(L==c)&out],2*np.pi); comps.append((ang.min(),s))
    comps.sort(); sg=[c[1] for c in comps]; nsec+=1; slit[len(sg)]+=1
    if any(sg[i]==sg[i+1] for i in range(len(sg)-1)): alt_bad+=1
print("annulus: (q+,q-) counts",dict(ann)); print("slit annuli",nsec,"number of crossing components",dict(sorted(slit.items())),"alternation violated:",alt_bad)
