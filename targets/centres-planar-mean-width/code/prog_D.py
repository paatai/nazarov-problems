# Curated by Paata Ivanisvili
"""Program D.  Claim checked: there is no convex body K (o=0, R=1, above a diameter with the tilt delta to the direction e=g/|g|)
with |g| >= ratio*L(K), delta in [d0,d1].   usage: prog_D.py ratio d0 d1 Delta
For every grid tilt d_j the interval [Lmin,Lmax] of possible lengths is covered by intervals [la,lb]; on each of them one certificate
with k = ratio*la*cos(Delta) (rounded down) and some mu satisfies bound+mu*lb < 0 (ball arithmetic)."""
import sys,math,time
from multiprocessing import Pool
from certlib import *
import certlib
def dn(x): return math.nextafter(float((x).lower()) if isinstance(x,arb) else x,-math.inf)
def up(x): return math.nextafter(float((x).upper()) if isinstance(x,arb) else x,math.inf)
def Lbounds(ratio,dj,D):
    """rigorous: lower and upper bound of L(K) for K with |g|>=ratio*L, tilt in [dj-D,dj+D]"""
    d=arb(dj,D); s,c=d.sin(),d.cos(); r=arb(ratio)
    s=s.max(arb(0)); lo=4.0
    beta=arb.pi()/2-d
    steep=bool(s*s>=c*c)
    for _ in range(40):
        h=(3*r*arb(lo)+s)/2
        if bool(h>1): return None      # contradiction: no such K
        v=2+2*(h*h+c*c).sqrt()
        if steep:
            w=2+2*(1+(beta-h.acos()).sin()).sqrt(); v=arb(max(dn(v),dn(w)))
        n=dn(v)
        if n<=lo+1e-7: break
        lo=n
    smin=dn(arb(dj-D).sin()) if dj-D>0 else 0.0
    hi=min(up((2-arb(smin))/(3*r)),up(2*arb.pi()))
    return lo,hi
MUS=[0.0025*i for i in range(1,20)]+[0.05+0.01*i for i in range(0,30)]
def cover(a):
    ratio,dj,D=a; b=Lbounds(ratio,dj,D)
    if b is None: return dj,0,None,None,9.0
    lo,hi=b; la=lo; n=0; sj=math.sin(dj); worst=1e9; mumem=None
    while la<hi:
        k=dn(arb(ratio)*arb(la)*arb(D).cos())
        hm=dn((3*arb(k)+arb(dj).sin())/2)
        cand=[]
        lst=MUS if mumem is None or n%10==0 else [m for m in MUS if abs(math.log(m/mumem))<0.5]
        for mu in lst:
            p=plan(k,mu,dj,hm)
            if p is None or p[0]>=0: continue
            cand.append((-p[0]/mu,mu,p[1]))
        cand.sort(key=lambda t:-t[0]); done=False
        for lbf,mu,data in cand[:4]:
            if lbf<=la+1e-6: break
            try: v=verify(k,mu,dj,hm,data)
            except ArithmeticError as ex: continue
            lb=dn(-v/arb(mu))-1e-9
            if lb>la+1e-6: done=True; break
        if not done:
            if mumem is not None and lst is not MUS: mumem=None; continue
            return dj,n,la,hi,-1.0
        worst=min(worst,lb-la); la=lb; n+=1; mumem=mu
    return dj,n,lo,hi,worst
if __name__=="__main__":
    ratio,d0,d1,D=map(float,sys.argv[1:5]); t=time.time()
    m=max(1,math.ceil((d1-d0)/(2*D)-1e-9)); D2=(d1-d0)/(2*m)*1.0000001
    js=[(ratio,d0+(2*i+1)*(d1-d0)/(2*m),D2) for i in range(m)]
    if d0==0.0: js=[(ratio,0.0,D2)]+[(ratio,(2*i)*(d1-d0)/(2*m),D2) for i in range(1,m+1)]
    ok=True; tot=0; mn=9
    with Pool() as p:
        for r in p.imap(cover,js):
            tot+=r[1]; mn=min(mn,r[4]); ok=ok and (r[4]>0)
            if r[4]<=0 or len(sys.argv)>5: print("tilt %.4f certificates %d L in [%s,%s] smallest step %.2e"%(r[0],r[1],r[2],r[3],r[4]),flush=True)
    print("ratio",ratio,"tilt [%g,%g]"%(d0,d1),"grid points",len(js),"certificates",tot,"smallest step %.2e"%mn,"RESULT:","ALL CELLS EXCLUDED" if ok else "FAILED","time %.1f s"%(time.time()-t))
