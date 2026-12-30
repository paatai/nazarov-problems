# Curated by Paata Ivanisvili
# (X) + two-slit lemma: is  min_lambda (2+2 p_max(lambda)) n2 + L lambda <= Ycrit ?
import numpy as np, sys
from expo import martin
from crit2 import Ycrit
def two(gam,y,N=3000):
    G=[(-1,1),(1+gam,1+gam+y)]; h,xs,P=martin(G)
    ph=(np.arange(N)+.5)*np.pi/N; a,b=1,1+gam; x=(a+b)/2-(b-a)/2*np.cos(ph)
    k=np.abs(np.polyval(P[::-1],x))/np.sqrt((x+1)*(1+gam+y-x)); p=k.sum()*np.pi/N
    return h[0],h[1],p,2+y
# table over (gam,y): ratio lam/m, p/m, len/m
gams=np.geomspace(1e-9,60,110); ys=np.geomspace(1e-7,2,120)
try: TB=np.load('two.npy')
except Exception:
    TB=np.array([[two(g,y) for y in ys] for g in gams]); np.save('two.npy',TB)
rat=TB[:,:,1]/TB[:,:,0]; pp=TB[:,:,2]/TB[:,:,0]; ln=TB[:,:,3]/TB[:,:,0]
def pmax(m,lam):
    """largest p with Len(m,lam;p)<=2"""
    q=lam/m; best=0.0
    # for each gamma interpolate y with ratio q
    for i in range(len(gams)):
        r=rat[i]
        if q<r[0] or q>r[-1]: continue
        l=np.interp(np.log(q),np.log(r),ln[i]); 
        if l*m<=2: best=max(best,np.interp(np.log(q),np.log(r),pp[i])*m)
    if best==0 and 2*m+2*lam<=2: return np.inf
    # if even the largest gamma is allowed -> infinite
    r=rat[-1]
    if r[0]<=q<=r[-1] and np.interp(np.log(q),np.log(r),ln[-1])*m<=2: return np.inf
    return best
def test(r,g):
    h,xs,P=martin([(0,1),(1+g,1+g+r)]); n2=h[1]; L=1+r+g; sb=(1+r)/2
    m=max((1+r)/L,(1+r-r*(1+sb/g))/(1-r) if r<1 else 0); Y=min(Ycrit(r,g),1+r); best=np.inf;bl=0
    for lam in np.geomspace(1e-6,m*.98,120):
        p=pmax(m,lam); v=(2+2*p)*n2+L*lam
        if v<best: best=v;bl=lam
    return best/Y,bl,m
if __name__=="__main__":
    for r in (1,.6,.3,.15,.07,.03,.01,.003,.001,1e-4):
        print(r,[(g,round(test(r,g)[0],3)) for g in (1e-4,1e-3,.003,.01,.03,.06,.1,.15,.2,.28)],flush=True)
