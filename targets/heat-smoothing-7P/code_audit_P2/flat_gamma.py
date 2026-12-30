# Curated by Paata Ivanisvili
# A stronger form of Theorem 8: G = a + beta' u - beta v + gamma u v with gamma' = -gamma. Conditions on P_u for every u>0:
# (1') beta - gamma u >= 0,  (2') a+(beta'+beta/2)u-beta S/2+2 beta dd'/u + gamma u (S-u)/2 - 2 gamma dd' >= 0.  Comparison of the values of c with and without gamma.
import warnings; warnings.filterwarnings("ignore")
import numpy as np, time, sys
from mp89 import Vars,orb,sh,q,add,blocks,solve,mineig
def flat(Sv,use_gamma,nodes=8,rounds=5,quiet=True,**kw):
    Sv=[float(x) for x in Sv]; V=Vars(Sv,gamma=use_gamma); pairs=[(x,y) for x in Sv for y in Sv]
    lo={p:(np.sqrt(p[0])-np.sqrt(p[1]))**2 for p in pairs}; hi={p:(np.sqrt(p[0])+np.sqrt(p[1]))**2 for p in pairs}
    br=sorted(set([round(v,12) for v in list(lo.values())+list(hi.values())])); cells=[(u0,u1,[p for p in pairs if lo[p]<=(u0+u1)/2<=hi[p]]) for u0,u1 in zip(br[:-1],br[1:])]; cells=[c for c in cells if c[2]]
    def Kf(u):
        def fun(p,r):
            s=q(p,r); S=sum(s); dd=(p[0]-p[1])*(r[0]-r[1])/4; d={}; add(d,V.anti('a',s),1.0); add(d,V.beta(sh(s)),u); add(d,V.beta(s),.5*u-.5*S+(2*dd/u if u else 0)); d[0]=d.get(0,0)-1.0
            if use_gamma: add(d,V.anti('g',s),.5*u*(S-u)-2*dd)
            return S/4,d
        return fun
    def Bf(u):
        def fun(p,r):
            s=q(p,r); d={}; add(d,V.beta(s),1.0); 
            if use_gamma: add(d,V.anti('g',s),-u)
            return 0.0,d
        return fun
    bl=blocks([(x,x) for x in Sv],Kf(0.0)); seen=set()
    for u0,u1,P in cells:
        if use_gamma: bl+=blocks(P,Bf(max(u0,0)))+blocks(P,Bf(u1))
        elif tuple(P) not in seen: seen.add(tuple(P)); bl+=blocks(P,Bf(0.0))
        for k in range(nodes):
            u=.5*(u0+u1)+.5*(u1-u0)*np.cos(np.pi*k/(nodes-1)); bl+=blocks(P,Kf(u if u>1e-12 else (u1-u0)*1e-3))
    for r in range(rounds):
        y,info=solve(V.m,bl,**kw); worst=0; new=[]
        for u0,u1,P in cells:
            for u in np.linspace(u0,u1,41):
                if u<=0: u=(u1-u0)*1e-4
                e=mineig(blocks(P,Kf(u)),y); worst=min(worst,e)
                if e<-1e-8: new.append((e,u,P))
        if not quiet: print("   ",r,y[0],worst,info.get('phasevalue'),flush=True)
        if not new: break
        new.sort(key=lambda t:t[0]); used=[]
        for e,u,P in new:
            if all(abs(u-w)>1e-2*(abs(u)+.01) for w in used): used.append(u); bl+=blocks(P,Kf(u))
            if len(used)>=12: break
    return y[0],worst,V,y
if __name__=="__main__":
    for S in ([1,2],[1,1.01],[1,1.5,2],[1,1.05,1.1],[1,2,4],[1,1.25,1.5,2]):
        t=time.time(); r0=flat(S,False,eps=1e-12); r1=flat(S,True,eps=1e-12); print(S,"without gamma",round(r0[0],6),"with gamma",round(r1[0],6),"worst",f"{r0[1]:.0e} {r1[1]:.0e}",round(time.time()-t,1),"s",flush=True)
