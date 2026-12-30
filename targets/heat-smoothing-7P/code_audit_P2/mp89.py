# Curated by Paata Ivanisvili
# Theorems 8, 9: direct LMI in multiprecision; "every u > 0" by Chebyshev nodes in each cell and adaptive refinement (gives upper bounds for c that converge)
import numpy as np, sdpap, time, sys
from scipy.sparse import coo_matrix
def orb(s): a,b,c,d=s; return min([(a,b,c,d),(d,c,b,a),(b,a,d,c),(c,d,a,b)])
sh=lambda s:(s[1],s[2],s[3],s[0])
q=lambda p,r:(p[0],p[1],r[1],r[0])
class Vars:
    def __init__(self,Sv,gamma=False):
        self.idx={('c',):0}; L=[(a,b,c,d) for a in Sv for b in Sv for c in Sv for d in Sv]
        for s in L:
            k=('b',orb(s)); self.idx.setdefault(k,len(self.idx))
        for typ in (['a','g'] if gamma else ['a']):
            for s in L:
                o,o1=orb(s),orb(sh(s))
                if o!=o1: self.idx.setdefault((typ,min(o,o1)),len(self.idx))
        self.m=len(self.idx)
    def beta(self,s): return {self.idx[('b',orb(s))]:1.0}
    def anti(self,typ,s):
        o,o1=orb(s),orb(sh(s))
        if o==o1: return {}
        return {self.idx[(typ,min(o,o1))]:(1.0 if o<o1 else -1.0)}
def add(d,e,f):
    for k,v in e.items(): d[k]=d.get(k,0)+f*v
def blocks(P,fun):
    # fun(p,r)-> (const, dict); returns symmetric/antisymmetric blocks under the simultaneous swap
    out=[]
    B1=[p for p in P if p[0]<=p[1]]; B2=[p for p in P if p[0]<p[1]]; cache={}
    def f(p,r):
        if (p,r) not in cache: cache[(p,r)]=fun(p,r)
        return cache[(p,r)]
    for B,sg in ((B1,1),(B2,-1)):
        if not B: continue
        M=[[None]*len(B) for _ in B]
        for i,p in enumerate(B):
            for j,r in enumerate(B):
                c0,d0=f(p,r); c1,d1=f(p,(r[1],r[0])); wi=1.0 if p[0]!=p[1] else 2**-.5; wj=1.0 if r[0]!=r[1] else 2**-.5
                d={}; add(d,d0,wi*wj); add(d,d1,sg*wi*wj); M[i][j]=(wi*wj*(c0+sg*c1),d)
        out.append(M)
    return out
def solve(m,blks,opt=None,prec=300,eps=1e-14):
    rows=[];cols=[];vals=[];cc=[];off=0;ks=[]
    for M in blks:
        n=len(M); ks.append(n)
        for i in range(n):
            for j in range(n):
                c0=(M[i][j][0]+M[j][i][0])/2; pos=off+i*n+j
                if c0: cc.append((pos,c0))
                d={}; add(d,M[i][j][1],.5); add(d,M[j][i][1],.5)
                for k,v in d.items():
                    if v: rows.append(k); cols.append(pos); vals.append(-v)
        off+=n*n
    used=sorted(set(rows)); assert 0 in used; ren={k:i for i,k in enumerate(used)}; m0=m; m=len(used); rows=[ren[k] for k in rows]
    A=coo_matrix((vals,(rows,cols)),shape=(m,off)).tocsc(); b=np.zeros((m,1)); b[0]=1; c=np.zeros((off,1))
    for p_,v in cc: c[p_]+=v
    from scipy.sparse import csc_matrix
    K=sdpap.SymCone(s=tuple(ks)); J=sdpap.SymCone(f=m)
    o=dict(print='no',mpfPrec=prec,epsilonStar=eps,epsilonDash=eps,maxIteration=600,lambdaStar=1e4,omegaStar=2.0,betaStar=.1,betaBar=.2,gammaStar=.9,lowerBound=-1e10,upperBound=1e10)
    x,y,info,ti,si=sdpap.solve(A,csc_matrix(b),csc_matrix(c),K,J,o)
    y=np.asarray(y.todense()).ravel() if hasattr(y,'todense') else np.asarray(y).ravel()
    z=np.zeros(m0); z[used]=y; return z,info
def mineig(bl,y):
    return min(np.linalg.eigvalsh((lambda X:(X+X.T)/2)(np.array([[c0+sum(v*y[k] for k,v in d.items()) for c0,d in row] for row in M])))[0] for M in bl)
def flat(Sv,nodes=8,rounds=3,verbose=False,**kw):
    Sv=[float(x) for x in Sv]; V=Vars(Sv); pairs=[(x,y) for x in Sv for y in Sv]
    lo={p:(np.sqrt(p[0])-np.sqrt(p[1]))**2 for p in pairs}; hi={p:(np.sqrt(p[0])+np.sqrt(p[1]))**2 for p in pairs}
    br=sorted(set([round(v,12) for v in list(lo.values())+list(hi.values())])); cells=[]
    for u0,u1 in zip(br[:-1],br[1:]):
        P=[p for p in pairs if lo[p]<=(u0+u1)/2<=hi[p]]
        if P: cells.append((u0,u1,P))
    def Kf(u):
        def fun(p,r):
            s=q(p,r); S=sum(s); d={}; add(d,V.anti('a',s),1.0); add(d,V.beta(sh(s)),u); be=.5*u-.5*S+(2*(p[0]-p[1])*(r[0]-r[1])/4/u if u else 0); add(d,V.beta(s),be); d[0]=d.get(0,0)-1.0
            return S/4,d
        return fun
    bl=blocks([(x,x) for x in Sv],Kf(0.0)); seen=set()
    for u0,u1,P in cells:
        if tuple(P) not in seen: seen.add(tuple(P)); bl+=blocks(P,lambda p,r:(0.0,V.beta(q(p,r))))
    U=[]
    for u0,u1,P in cells:
        for k in range(nodes):
            u=.5*(u0+u1)+.5*(u1-u0)*np.cos(np.pi*k/(nodes-1))
            if u<=1e-12: u=(u1-u0)*1e-3
            U.append((u,P))
    bl+=[M for u,P in U for M in blocks(P,Kf(u))]
    for r in range(rounds):
        y,info=solve(V.m,bl,**kw); worst=0; new=[]
        for u0,u1,P in cells:
            for u in np.linspace(u0,u1,41):
                if u<=0: u=(u1-u0)*1e-4
                for M in blocks(P,Kf(u)):
                    X=np.array([[c0+sum(v*y[k] for k,v in d.items()) for c0,d in row] for row in M]); e=np.linalg.eigvalsh((X+X.T)/2)[0]
                    if e<worst: worst=e
                    if e<-1e-9: new.append((e,u,P))
        if verbose: print("   round",r,"c",y[0],"worst eigenvalue between nodes",worst,"vars",V.m,"phase",info.get('phasevalue'),flush=True)
        if not new: break
        new.sort(key=lambda t:t[0]); done=0; used=[]
        for e,u,P in new:
            if all(abs(u-w)>1e-2*(abs(u)+.01) for w in used): used.append(u); bl+=blocks(P,Kf(u)); done+=1
            if done>=12: break
    return y[0],worst,V,y
def cube(Sv,verbose=False,**kw):
    V=Vars(Sv,gamma=True); pairs=[(x,y) for x in Sv for y in Sv]; bl=[]
    for t in range(0,2*max(Sv)+1):
        P=[p for p in pairs if abs(p[0]-p[1])<=t<=sum(p) and (sum(p)-t)%2==0]
        if not P: continue
        if t>=1: bl+=blocks(P,lambda p,r:(0.0,V.beta(q(p,r))))
        def fun(p,r,t=t):
            s=q(p,r); S=sum(s); d={}; add(d,V.anti('a',s),1.0); add(d,V.beta(sh(s)),t); add(d,V.beta(s),.5*t-.5*S+(2*(p[0]-p[1])*(r[0]-r[1])/4/t if t else 0)); d[0]=d.get(0,0)-1.0
            return S/2,d
        bl+=blocks(P,fun); P2=[p for p in P if sum(p)>=t+2]
        def fg(p,r):
            s=q(p,r); d={}; add(d,V.beta(s),2.0); add(d,V.anti('g',s),1.0); return -1.0,d
        if P2: bl+=blocks(P2,fg)
    y,info=solve(V.m,bl,**kw)
    return y[0],(info.get('phasevalue'),'min eig %.1e'%mineig(bl,y),'max |y| %.1e'%abs(y).max(),'vars',V.m),V,y
if __name__=="__main__":
    for S in ([1,2],[1,2,3],[1,2,3,4,5],[2,3,4,5],[4,5,6,7],[4,5,6,7,8],[8,10,12,14],[8,10,12,14,16]):
        t=time.time(); r=cube(S); print("cube",S,"c",r[0],"c/d",r[0]/min(S),r[1],round(time.time()-t,1),"s",flush=True)
    for S in ([1,1.5,2,3],[1,1.5,2,3,4],[1,1.25,1.5,1.75,2]):
        t=time.time(); r=flat(S,verbose=True,rounds=4); print("flat",S,"c",r[0],"worst",r[1],round(time.time()-t,1),"s",flush=True)
