# Tests on the random plane wave (scaling limit; lengths in units 1/n).  Evidence only, no proof uses this file.
# Part A: the deterministic claim behind Theorem 2: for every realisation one of (i), (ii_j), (iii_j) holds.
# Part B: Theorem 3(a): sigma_r(x) in {-1,0,1}; mean square of the average over a disc of radius lambda*r/2 and P(|average|=1).
import numpy as np, sys
from scipy import ndimage as ndi
rng=np.random.default_rng(20261222)
S4=ndi.generate_binary_structure(2,1); S8=ndi.generate_binary_structure(2,2)
def field(X,Y,L):                                   # grid X x Y, L directions, Gaussian amplitudes; variance 1
    t=2*np.pi*(np.arange(L)+rng.random())/L; a=(rng.normal(size=L)+1j*rng.normal(size=L))/np.sqrt(L)
    return ((np.exp(1j*np.outer(X,np.cos(t)))*a)@np.exp(1j*np.outer(np.sin(t),Y))).real
def crossings(mask,D,r1,r2,struct,h):               # number of components of mask in the annulus r1<=D<=r2 that meet both boundary circles
    A=(D>=r1-h)&(D<=r2+h); lab,k=ndi.label(mask&A,structure=struct)
    if k==0: return 0
    a=np.unique(lab[(D<=r1+h)&A]); b=np.unique(lab[(D>=r2-h)&A]); s=np.intersect1d(a,b); return int((s>0).sum())
def partA(R,K,trials,h):
    m=int(np.ceil(2*np.pi*(K+1))); Rout=(2*K+1)*R+2; X=np.arange(-Rout,Rout+h,h); L=int(2.2*Rout*1.5)+40
    XX,YY=np.meshgrid(X,X,indexing='ij'); D0=np.hypot(XX,YY); th=2*np.pi*np.arange(m)/m; c=(K+1)*R*np.c_[np.cos(th),np.sin(th)]
    cnt=dict(i=0,ii=0,iii=0,none_ii_iii=0,violation=0); pii=0; piii=0
    for _ in range(trials):
        F=field(X,X,L); P=F>0; Q=~P
        i=crossings(Q,D0,R,(2*K+1)*R,S8,h)==0        # circuit of + (4-connected)  <=>  no crossing of - (8-connected)
        e2=e3=False
        for cx,cy in c:
            D=np.hypot(XX-cx,YY-cy)
            a2=crossings(P,D,R,K*R,S4,h)==0          # circuit of - <=> no crossing of +
            a3=crossings(P,D,2*R,(K-1)*R,S4,h)>=2
            pii+=a2; piii+=a3; e2|=a2; e3|=a3
        cnt['i']+=i; cnt['ii']+=e2; cnt['iii']+=e3
        if not e2 and not e3:
            cnt['none_ii_iii']+=1; cnt['violation']+=(not i)
    p=cnt['i']/trials; a=piii/trials/m
    print(f'A: R={R} K={K} m={m} trials={trials}: p={p:.3f} a={a:.4f} bound (1-ma)/(1+m)={(1-m*a)/(1+m):.4f}; realisations without (ii),(iii): {cnt["none_ii_iii"]}, of these without (i): {cnt["violation"]}',flush=True)
def partB(R,lams,trials,h):
    lam=max(lams); Rout=(lam/2+3)*R+2; X=np.arange(-Rout,Rout+h,h); L=int(2.2*Rout*1.5)+60; XX,YY=np.meshgrid(X,X,indexing='ij')
    g=np.arange(-int(lam/2)-1,int(lam/2)+2)*R; pts=[(a,b) for a in g for b in g if np.hypot(a,b)<=lam/2*R+1e-9]; w=int(np.ceil((3*R+2)/h))
    res=np.zeros((trials,len(pts)),int)
    for t in range(trials):
        P=field(X,X,L)>0
        for j,(a,b) in enumerate(pts):
            i0=int(round((a+Rout)/h)); j0=int(round((b+Rout)/h)); sl=(slice(max(i0-w,0),i0+w+1),slice(max(j0-w,0),j0+w+1)); D=np.hypot(XX[sl]-a,YY[sl]-b)
            res[t,j]=(crossings(P[sl],D,R,3*R,S4,h)>0)*1-(crossings(~P[sl],D,R,3*R,S8,h)>0)*1
    dist=np.array([np.hypot(a,b) for a,b in pts])
    for l in lams:
        s=res[:,dist<=l/2*R+1e-9]; m=s.mean(1); print(f'B: R={R} lambda={l} points={s.shape[1]}: E avg^2={np.mean(m**2):.4f}  lambda*E avg^2={l*np.mean(m**2):.3f}  P(|avg|=1)={np.mean(np.abs(m)==1):.4f}  E avg={m.mean():.3f}',flush=True)
if __name__=='__main__':
    if sys.argv[1]=='A':
        for R,K,tr,h in [(0.5,3.2,600,.12),(0.7,4,600,.15),(1,3.5,600,.2),(1,5,400,.2),(1.5,4,400,.25),(2,3.2,300,.25)]: partA(R,K,tr,h)
    else:
        partB(6,[2,4,6,8,12,16],1200,.5); partB(12,[2,4,6,8],500,.6)
