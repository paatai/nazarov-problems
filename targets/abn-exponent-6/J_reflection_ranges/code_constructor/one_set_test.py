# Curated by Paata Ivanisvili
# NUMERICAL TEST of the dichotomy in one_set.md, Theorem 21(b) (no part of a proof).   T = list of intervals (l,r), |T| = 1.
#   value(T) returns (v,(free,d,h,W)): v <= 0 means that T is fine: v = min(2 free-1, h-d, 2W-1); v = -1 if (R) holds.
# (F) free = max of the transplantation bound with universal bounds beta_i, best base = hull of consecutive components (S2)
# (R) reach conditions for a component [a,b], l=b-a, reaches eR,eL beyond b,a, first gaps gR,gL next to [a,b]:
#     eR+eL/2 <= l/2, eL+eR/2 <= l/2, 3eR <= l+2gR (if eR>0), 3eL <= l+2gL (if eL>0);  also: at most two components
# (W) T_0 = consecutive components around [a,b] satisfying (R); L(s) = largest beta_i of the other components that reach distance >= s from [a,b];
#     W = max_x [u_{T_0}(x)+E_x L(dist(X,[a,b]))], exit from [a,b] (both sides get L)
# (H') d(T) = 1-2 max u_T >= h(T) = min over admissible pairs (kappa,beta) of 1-(1-2 beta)/kappa; pairs: (|hull|,0), (sigma_1-sigma_2,B_2) and (|J|,max beta outside J) for all fillings
# universal bounds beta_i: (B1) Theorem 19 for all fillings; (B2) clusters: A*(C) calR(h1-h2,h2,g), A*(C)=|C|/2 for <=2 components or (R), else min(|hull C|/2, .8825|C|, free(C), W(C))
# usage: python3 one_set_test.py seed seconds LO Mmax   adversarial search for sets with v > 0 (lengths, gaps >= e^LO), components added one by one
import numpy as np, sys, time
from functools import lru_cache
NG=12; GX,GW=np.polynomial.legendre.leggauss(NG)
V=np.vander(GX,NG,increasing=True); INTM=np.array([[ (GX[i]**(j+1)-(-1)**(j+1))/(j+1) for j in range(NG)] for i in range(NG)]) @ np.linalg.inv(V)   # integral from -1 to GX[i]
def half(a,g,npan): e=np.linspace(0,np.arcsinh(np.sqrt(a/g)),npan+1); return e
def profile(S,extra=0):
    """returns list per component of (x sorted, u) and heights"""
    M=len(S); hull=S[-1][1]-S[0][0]; seg=[]
    for i,(l,r) in enumerate(S):
        gL=(l-S[i-1][1]) if i>0 else 10*hull; gR=(S[i+1][0]-r) if i<M-1 else 10*hull; a=(r-l)/2
        for side in (0,1):
            g=gL if side==0 else gR; n=int(6+2*np.arcsinh(np.sqrt(a/g)))+extra; e=half(a,g,n); H=(e[1]-e[0]); v=(e[:-1,None]+H*(GX+1)/2); y=g*np.sinh(v)**2; f=2*np.sqrt(y+g)
            d=y if side==0 else (r-l)-y; f=f/np.sqrt((r-l)-y)
            for j,(lj,rj) in enumerate(S):
                if j==i: continue
                if j<i: d1=d+(l-lj); d2=(d+(l-rj)) if side==0 else (r-y-rj)
                else: d1=((r-l)-d+(lj-r)) if side==0 else (y+(lj-r)); d2=(r-l)-d+(rj-r)
                f=f/np.sqrt(np.abs(d1)*np.abs(d2))
            seg.append((i,side,l+d,f*H/2))
    X=[s[2] for s in seg]; t=np.array([(l+r)/2 for l,r in S])
    for it in range(800):
        t0=t.copy()
        for i in range(M):
            num=den=0.
            for s in seg:
                if s[0]!=i: continue
                p=s[3]*GW
                for j in range(M):
                    if j!=i: p=p*(s[2]-t[j])
                num+=(p*s[2]).sum(); den+=p.sum()
            t[i]=num/den
        if np.abs(t-t0).max()<1e-14*hull: break
    out=[]
    for i in range(M):
        xs=[];us=[]
        for s in seg:
            if s[0]!=i: continue
            p=s[3].copy()
            for j in range(M): p=p*(s[2]-t[j])
            tot=(p*GW).sum(1); cum=np.concatenate([[0],np.cumsum(tot)[:-1]]); u=cum[:,None]+p @ INTM.T; xs.append(s[2].ravel()); us.append(np.abs(u).ravel())
        x=np.concatenate(xs); u=np.concatenate(us); o=np.argsort(x); out.append((x[o],u[o]))
    return out,np.array([u.max() for x,u in out])
def FR(s,A,B): c=(A+B)[:,None]; return (2/np.pi)*np.arctan(np.sqrt(s[None,:]*A[:,None]/((s[None,:]+c)*B[:,None])))   # exit within distance s beyond the end at distance B; A = distance to the other end
def Eout(xs,al,be,sR,mR,sL,mL):
    """E_x of monotone (outward nonincreasing) functions given at distances s (sorted) by values m"""
    A=np.maximum(xs-al,1e-300); B=np.maximum(be-xs,1e-300); t=np.zeros_like(xs)
    if len(sR): t+=(FR(sR,A,B)*(mR-np.concatenate([mR[1:],[0]]))[None,:]).sum(1)
    if len(sL): t+=(FR(sL,B,A)*(mL-np.concatenate([mL[1:],[0]]))[None,:]).sum(1)
    return t
def mono(x,v): o=np.argsort(x); x=x[o]; return x,np.maximum.accumulate(v[o][::-1])[::-1]

def data(S): P,h=profile(S); return dict(S=S,P=P,h=h,M=len(S),hull=S[-1][1]-S[0][0],L=sum(r-l for l,r in S))
def clusters(S,g0):
    cl=[[S[0][0],S[0][1],[0]]]
    for i in range(1,len(S)):
        if S[i][0]-S[i-1][1]>=g0-1e-15: cl.append([S[i][0],S[i][1],[i]])
        else: cl[-1][1]=S[i][1]; cl[-1][2].append(i)
    return cl

def fillings(S):
    N=len(S); g=sorted(set(S[i+1][0]-S[i][1] for i in range(N-1))); return [clusters(S,g0) for g0 in g]

def s2(A,a):
    M=A['M']; P=A['P']; a=list(a)
    for i in range(M):
        for j in range(i,M):
            al,be=A['S'][i][0],A['S'][j][1]; R=range(j+1,M); L=range(0,i); e=np.array([])
            sR,mR=mono(np.concatenate([P[r][0] for r in R])-be,np.concatenate([a[r] for r in R])) if j+1<M else (e,e)
            sL,mL=mono(al-np.concatenate([P[r][0] for r in L]),np.concatenate([a[r] for r in L])) if i>0 else (e,e)
            for m in range(i,j+1):
                x=P[m][0]; a[m]=np.minimum(a[m],A['L']*np.sqrt(np.maximum((x-al)*(be-x),0))+Eout(x,al,be,sR,mR,sL,mL))
    return a
U0=np.concatenate([[0.],np.geomspace(1e-4,1,40)]); U1=np.linspace(.02,1,30)
@lru_cache(maxsize=800000)
def cR2(D,q1,g,s2,sb,tau,nc=24,nl=18):
    """rigorous: min(T15 factor, psh test function Psi=max((2/pi)Re arccos(a/c)-Lam p,0), Lam>=4/c). D=sig1-sig2,q1=sig2-tau, on Z a>=top-2p, top=D+2(g+s2)"""
    T15=(g+sb)/(g+tau); top=D+2*(g+s2); q1=max(q1,1e-13)
    c=D+(top-D)*np.linspace(.03,1.,nc)[:,None]; lam0=np.maximum((4/np.pi)/np.sqrt(np.maximum(c**2-D**2,1e-300)),4/c); lam=lam0*np.exp(np.linspace(0,3.2,nl))[None,:]
    Pin=(2/np.pi)*np.arccos(D/c)-lam*q1
    p0=(top-c)/2; PZ=np.zeros(lam.shape)
    for u in U0:
        p=p0+u*c; PZ=np.maximum(PZ,(2/np.pi)*np.arccos(np.clip(1-2*(p-p0)/c,-1,1))-lam*p)
    ok=np.ones(lam.shape,bool)
    for u in U1:
        z=u*(D+c)/2; ok&=lam*z>=(2/np.pi)*(np.arccos(np.clip((D-2*z)/c,-1,1))-np.arccos(D/c))-1e-12
    v=np.where(ok&(Pin-PZ>1e-9),(1-PZ)/np.maximum(Pin-PZ,1e-9),np.inf); return min(T15,float(v.min()))
X8,W8=np.polynomial.legendre.leggauss(6)
rd=lambda x: float('%.4g'%x)
def cR(D,q1,g,s2,sb,tau): return cR2(rd(D),rd(q1),rd(g),rd(s2),rd(sb),rd(tau),16,12)
CA={}
def Ast(K):
    """upper bound for A*_+(K), any partner, no hypothesis"""
    n=len(K); m=sum(r-l for l,r in K)
    if n<=2: return .5*m
    key=tuple(np.round([(v-K[0][0])/m for I in K for v in I],5))
    if key in CA: return CA[key]*m
    v=min(.5*(K[-1][1]-K[0][0])/m,.8825)
    if v>.5:
        Kn=[((l-K[0][0])/m,(r-K[0][0])/m) for l,r in K]
        try: v=.5 if Rgood(Kn) else min(v,freeval(Kn),Wtest(Kn)[0])
        except Exception: pass
        v=max(v,.5)
    CA[key]=v; return v*m
def bclusters(T,cl):
    n=len(cl); h=np.array([c[1]-c[0] for c in cl]); o=np.argsort(-h); sg=np.append(h[o],0.); sb=(sg[0]+sg[1])/2; D=sg[0]-sg[1]; s2_=sg[1]; gm=np.zeros(n+1)
    for m in range(2,n+1):
        idx=sorted(o[:m]); gm[m]=min(cl[idx[i+1]][0]-cl[idx[i]][1] for i in range(m-1))
    out=np.full(n,np.inf); acc=0.
    for m in range(n,1,-1):
        a,b=sg[m],sg[m-1]
        if b>a:
            for x,w in zip(X8,W8): t=a+(b-a)*(x+1)/2; acc+=.5*w*(b-a)/2*cR(D,s2_-t,gm[m],s2_,sb,t)
        out[o[m-1]]=acc
    B2=acc; out[o[0]]=B2+.5*D; R0=cR(D,s2_,gm[n],s2_,sb,0.); ast=np.array([Ast([T[m] for m in c[2]]) for c in cl])
    return np.minimum(out,ast*R0),B2,D,h,o
def universal(T):
    out=np.full(len(T),np.inf)
    for cl in fillings(T):
        if len(cl)<2: continue
        b=bclusters(T,cl)[0]
        for j,c in enumerate(cl):
            for m in c[2]: out[m]=min(out[m],b[j])
    return out
def pairs(T):
    out=[(T[-1][1]-T[0][0],0.)]
    for cl in fillings(T):
        if len(cl)<2: continue
        b,B2,D,h,o=bclusters(T,cl); out.append((D,B2)); out.append((h[o[0]],max(b[j] for j in o[1:])))
    return out
def hT(T): return min(1-(1-2*b)/c if c>1e-12 else (-1. if b<=.5 else 1.) for c,b in pairs(T))
def freeval(T):
    A=data(T); M=A['M']; P=A['P']; bA=universal(T); w=max(bA); a=[np.full_like(P[m][1],min(bA[m],w)) for m in range(M)]; return min(max(x.max() for x in s2(A,a)),w)
def reach_ok(l,eR,eL,gR,gL,e=1e-12): return eR+.5*eL<=.5*l+e and eL+.5*eR<=.5*l+e and (eR<=0 or 3*eR<=l+2*gR+e) and (eL<=0 or 3*eL<=l+2*gL+e)
def ranges(T):
    N=len(T)
    for i,(a,b) in enumerate(T):
        l=b-a
        for n0 in range(i,-1,-1):
            eL=a-T[n0][0]; gL=a-T[i-1][1] if n0<i else 0.
            if eL>.5*l+1e-12: break
            for n1 in range(i,N):
                eR=T[n1][1]-b; gR=T[i+1][0]-b if n1>i else 0.
                if eR>.5*l+1e-12: break
                if reach_ok(l,eR,eL,gR,gL): yield i,n0,n1
def Rgood(T): return len(T)<=2 or any(n0==0 and n1==len(T)-1 for i,n0,n1 in ranges(T))
def exit2(x,a,b,D):
    A=x-a; B=b-x; l=b-a; f=lambda A,B:(2/np.pi)*np.arctan(np.sqrt(D*A/((D+l)*B))); return f(A,B)+f(B,A)
def Wtest(T):
    bA=universal(T); best=9.; arg=None; cache={}
    for i,n0,n1 in ranges(T):
        a,b=T[i]; T0=T[n0:n1+1]; far=[m for m in range(len(T)) if m<n0 or m>n1]
        if len(T0)>1:
            if (n0,n1) not in cache: cache[(n0,n1)]=profile(T0)
            P,h=cache[(n0,n1)]; x,u=P[i-n0]; mo=max(P[k][1].max() for k in range(len(T0)) if k!=i-n0)
        else: x=a+(b-a)*(1-np.cos(np.linspace(.02,np.pi-.02,80)))/2; u=np.sqrt((x-a)*(b-x)); mo=0.
        val=u.copy(); cur=0.
        for D,be in sorted(((max(a-T[m][0],T[m][1]-b),bA[m]) for m in far),key=lambda z:-z[0]):
            if be>cur: val=val+(be-cur)*exit2(x,a,b,D); cur=be
        v=max(val.max(),mo+cur)
        if v<best: best=v; arg=(i,n0,n1)
    return best,arg
def value(T):
    if Rgood(T): return -1.,None
    d=1-2*data(T)['h'].max(); fr=freeval(T); h=hT(T); W=Wtest(T)[0]; return min(2*fr-1,h-d,2*W-1),(fr,d,h,W)
def make(L,g):
    L=np.array(L,float); L/=L.sum(); S=[];p=0.
    for i in range(len(L)): S.append((p,p+L[i])); p+=L[i]+(g[i] if i<len(L)-1 else 0)
    return S
if __name__=='__main__':
    seed,lim,LO,Mm=int(sys.argv[1]),float(sys.argv[2]),float(sys.argv[3]),int(sys.argv[4]); rng=np.random.default_rng(seed); t0=time.time(); best={}; cnt=0
    def obj(x,M):
        if np.any(x<LO) or np.any(x>3): return -9.
        try: v,r=value(make(np.exp(x[:M]),np.exp(x[M:])))
        except Exception: return -9.
        return -5. if r is None else v/r[1]
    while time.time()-t0<lim:
        M=3; q=10**rng.uniform(-3,-.31,2); L=np.array([1.,q[0],q[1]]); rng.shuffle(L); x=np.concatenate([np.log(L),rng.uniform(max(LO,-9),1,2)]); v=obj(x,M)
        while M<=Mm:
            st=.6; n=0
            while st>.02 and n<160 and time.time()-t0<lim:
                y=x+st*rng.normal(size=len(x))*(rng.random(len(x))<.5); w=obj(y,M); n+=1; cnt+=1
                if w>v: v,x=w,y; st=min(st*1.3,.9)
                else: st*=.97
            if v>best.get(M,(-9,))[0]:
                best[M]=(v,x.copy()); L=np.exp(x[:M]); L/=L.sum(); g=np.exp(x[M:]); r=value(make(L,g))[1]; print('%4d'%(time.time()-t0),M,'v/d %.4f'%v,'free %.5f d %.4f h %.4f W %.5f'%r if r else 'R','L',np.round(L,5).tolist(),'g',np.round(g,5).tolist(),flush=True)
            if time.time()-t0>lim: break
            c=[]
            for _ in range(8):
                L=x[:M]; g=x[M:]; i=rng.integers(0,M+1); L2=np.insert(L,i,L.max()+rng.uniform(-10,-1)); g2=np.insert(g,min(i,M-1),rng.uniform(max(LO,-10),1)); z=np.concatenate([L2,g2]); c.append((obj(z,M+1),z))
            c.sort(key=lambda z:-z[0]); v,x=c[0]; M+=1
    print('END',cnt,{k:round(float(b[0]),4) for k,b in sorted(best.items())})
