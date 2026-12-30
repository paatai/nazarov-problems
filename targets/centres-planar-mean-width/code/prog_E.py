# Curated by Paata Ivanisvili
"""Program E (localisation).  K: tilt delta in [0,d1], ratio r0 <= |g|/L < r1.  Shows L in [L1,L2], then A in [A1,A2], then (k,mu) in the box Q.
usage: prog_E.py r0 r1 d1 Delta L1 L2"""
import sys,math,time
from prog_D import *
def cover_range(ratio,dj,D,la,hi):
    """cover [la,hi] by certificates; True if everything is excluded"""
    n=0
    while la<hi:
        k=dn(arb(ratio)*arb(la)*arb(D).cos()); hm=dn((3*arb(k)+arb(dj).sin())/2); cand=[]
        for mu in MUS:
            p=plan(k,mu,dj,hm)
            if p is not None and p[0]<0: cand.append((-p[0]/mu,mu,p[1]))
        cand.sort(key=lambda t:-t[0]); done=False
        for lbf,mu,data in cand[:4]:
            if lbf<=la+1e-7: break
            try: v=verify(k,mu,dj,hm,data)
            except ArithmeticError: continue
            lb=dn(-v/arb(mu))-1e-9
            if lb>la+1e-7: done=True; break
        if not done: return False,n,la
        la=lb; n+=1
    return True,n,la
def area(a):
    """bounds for A from certificates with k' below / above the possible values of g.e_j"""
    r0,r1,dj,D,L1,L2=a; lo=dn(arb(r0)*arb(L1)*arb(D).cos()); hi=up(arb(r1)*arb(L2)); hm=dn(2*arb(lo)); n=0
    Amax=9.0; Amin=0.0
    for i in range(1,25):
        for sg in (-1,1):
            k=lo-0.002*i if sg<0 else hi+0.002*i; best=None
            for j in range(0,40):
                mu=0.06+0.004*j; p=plan(k,mu,dj,hm)
                if p is None: continue
                v=p[0]+mu*L2
                if best is None or v<best[0]: best=(v,mu,p[1])
            if best is None: continue
            try: v=verify(k,best[1],dj,hm,best[2])
            except ArithmeticError: continue
            n+=1; q=v+arb(best[1])*arb(L2)
            if sg<0: Amax=min(Amax,up(q/(arb(lo)-arb(k))))
            else: Amin=max(Amin,dn(-q/(arb(k)-arb(lo))))
    return Amin,Amax,n
def job(a):
    r0,r1,dj,D,L1,L2=a; lo,hi=Lbounds(r0,dj,D)
    x=cover_range(r0,dj,D,lo,L1); y=cover_range(r0,dj,D,L2,hi)
    return dj,x,y,area(a)
if __name__=="__main__":
    r0,r1,d1,D,L1,L2=map(float,sys.argv[1:7]); t=time.time()
    m=max(1,math.ceil(d1/(2*D)-1e-9)); D2=d1/(2*m)*1.0000001
    js=[(r0,r1,(2*i)*d1/(2*m),D2,L1,L2) for i in range(m+1)]; ok=True; n=0; A1=9.0; A2=0.0
    with Pool() as p:
        for r in p.imap(job,js):
            ok=ok and r[1][0] and r[2][0]; n+=r[1][1]+r[2][1]+r[3][2]; A1=min(A1,r[3][0]); A2=max(A2,r[3][1])
            print("tilt %.5f  L<=L1 excluded: %s  L>=L2 excluded: %s  A in [%.5f,%.5f]"%(r[0],r[1],r[2],r[3][0],r[3][1]),flush=True)
    print("L in [%g,%g]:"%(L1,L2),"PROVED" if ok else "FAILED","  A in [%.5f,%.5f]"%(A1,A2),"  certificates",n,"time %.1f s"%(time.time()-t))
    print("k in [%.6f,%.6f]   mu in [%.6f,%.6f]"%(dn(arb(r0)*arb(L1)),up(arb(r1)*arb(L2)),dn(arb(r0)*arb(A1)),up(arb(r1)*arb(A2))))
