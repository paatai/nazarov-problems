# Curated by Paata Ivanisvili
# NUMERICAL EXPERIMENT (no part of any proof), Section 21 of many_intervals.md.
# The closed system for a pair of finite unions S, Sigma (|S|=|Sigma|=1): start with a = |hull Sigma| u_S, b = |hull S| u_Sigma and with the a priori
# bounds of Theorem 15 for all fillings of the gaps (also Theorems 1, 5 and the hull bound), then iterate (S1) and (S2) of Lemma 13 for all hulls of
# consecutive components. bound6 returns (best bound for A(S,Sigma), system, a priori, d(S), d(Sigma)).
# usage: python3 closed_system.py seed seconds Mmax [LO]   adversarial search: minimize (1-2*bound)/min(d(S),d(Sigma)); lengths, gaps >= e^LO (default -11)
import numpy as np, sys, time
LO=float(sys.argv[4]) if len(sys.argv)>4 else -11.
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
def step(A,B,a,b):
    """improve a (list of arrays on nodes of A) using b on B; |A|=|B|=1"""
    M=A['M']; N=B['M']; P=A['P']; sb=[x.max() for x in b]
    # (S1): intervals J=hull of comps i..j of B
    best=[np.inf]*0
    cand=[(B['S'][j][1]-B['S'][i][0],max([sb[t] for t in range(N) if t<i or t>j],default=0.)) for i in range(N) for j in range(i,N)]
    a=[np.minimum(a[m],min_over(cand,P[m][1])) for m in range(M)]
    # (S3): bases I = hull of comps i..j of A
    for i in range(M):
        for j in range(i,M):
            al,be=A['S'][i][0],A['S'][j][1]; R=range(j+1,M); L=range(0,i); e=np.array([])
            sR,mR=mono(np.concatenate([P[r][0] for r in R])-be,np.concatenate([a[r] for r in R])) if j+1<M else (e,e)
            sL,mL=mono(al-np.concatenate([P[r][0] for r in L]),np.concatenate([a[r] for r in L])) if i>0 else (e,e)
            for m in range(i,j+1):
                x=P[m][0]; a[m]=np.minimum(a[m],B['L']*np.sqrt(np.maximum((x-al)*(be-x),0))+Eout(x,al,be,sR,mR,sL,mL))
    return a
def min_over(cand,u): return np.min([c*u+s for c,s in cand],axis=0)
def rnd(rng,Mmax,lo=-2.,glo=-2.,ghi=.7):
    M=rng.integers(1,Mmax+1); L=10**rng.uniform(lo,0,M); L/=L.sum(); g=10**rng.uniform(glo,ghi,M-1); S=[];x=0.
    for i in range(M): S.append((x,x+L[i])); x+=L[i]+(g[i] if i<M-1 else 0)
    return S,L,g
def T1(S,mS,Sg):
    """best of (1.1),(1.2) over fillings of the gaps of Sg shorter than g0; |S|=1"""
    N=len(Sg); g=[Sg[i+1][0]-Sg[i][1] for i in range(N-1)]; best=(Sg[-1][1]-Sg[0][0])*mS
    for g0 in sorted(set(g)):
        cl=[]; cur=list(Sg[0])
        for i in range(1,N):
            if g[i-1]>=g0-1e-15: cl.append(cur); cur=list(Sg[i])
            else: cur[1]=Sg[i][1]
        cl.append(cur); ln=sorted([c[1]-c[0] for c in cl],reverse=True); s,s2=ln[0],ln[1]; sb=(s+s2)/2; G=min(cl[i+1][0]-cl[i][1] for i in range(len(cl)-1))
        best=min(best,.5*s2*(1+sb/G)+(s-s2)*mS,(1/np.pi)*(sb+G)*np.log(1/np.tan(np.pi*G/(4*(sb+G))))+.5*(s-s2)*mS)
    # T5: two clusters of length c
    e=[x for c in Sg for x in c]
    for i in range(N-1): best=min(best,2*max(Sg[i][1]-Sg[0][0],Sg[-1][1]-Sg[i+1][0])*mS)
    return best

def clusters(S,g0):
    cl=[[S[0][0],S[0][1],[0]]]
    for i in range(1,len(S)):
        if S[i][0]-S[i-1][1]>=g0-1e-15: cl.append([S[i][0],S[i][1],[i]])
        else: cl[-1][1]=S[i][1]; cl[-1][2].append(i)
    return cl

def multi(cl):
    """clusters (l,r,idx): returns order, bounds for |F_j| exponents (rank>=2), factors f_m"""
    ln=np.array([c[1]-c[0] for c in cl]); o=np.argsort(-ln); sg=np.append(ln[o],0.); sb=(sg[0]+sg[1])/2; n=len(cl); f=np.zeros(n+1)
    for m in range(2,n+1):
        idx=sorted(o[:m]); g=min(cl[idx[i+1]][0]-cl[idx[i]][1] for i in range(m-1)); f[m]=(g+sb)/(g+sg[m])
    b=np.zeros(n)   # b[k] for rank k (0-based), k>=1
    acc=0.
    for m in range(n,1,-1):
        acc+=.5*(sg[m-1]-sg[m])*f[m]; b[m-1]=acc
    return o,sg,b,f
def fillings(S):
    N=len(S); g=sorted(set(S[i+1][0]-S[i][1] for i in range(N-1))); return [clusters(S,g0) for g0 in g]
def apriori6(S,mo):
    """bounds on the comps of S; mo = m(other set)"""
    N=len(S); out=np.full(N,np.inf); w=np.inf
    for cl in fillings(S):
        if len(cl)<2: continue
        o,sg,b,f=multi(cl); top=b[1]+(sg[0]-sg[1])*mo; w=min(w,top)
        for r,j in enumerate(o):
            v=top if r==0 else b[r]
            for m in cl[j][2]: out[m]=min(out[m],v)
    return out,w
def bound6(S,Sg,it=12):
    A=data(S); B=data(Sg); d1,d2=1-2*A['h'].max(),1-2*B['h'].max()
    aS,w1=apriori6(S,(1-d2)/2) if len(S)>1 else (np.array([np.inf]),np.inf); aB,w2=apriori6(Sg,(1-d1)/2) if len(Sg)>1 else (np.array([np.inf]),np.inf)
    a=[np.minimum(B['hull']*A['P'][m][1],aS[m]) for m in range(A['M'])]; b=[np.minimum(A['hull']*B['P'][m][1],aB[m]) for m in range(B['M'])]; old=9
    w=min(T1(S,(1-d1)/2,Sg),T1(Sg,(1-d2)/2,S),w1,w2); v=9
    a=[np.minimum(x,w) for x in a]; b=[np.minimum(x,w) for x in b]
    for _ in range(it):
        a=step(A,B,a,b); b=step(B,A,b,a); v=min(max(x.max() for x in a),max(x.max() for x in b)); a=[np.minimum(x,v) for x in a]; b=[np.minimum(x,v) for x in b]
        if old-v<1e-6: break
        old=v
    return min(v,w),v,w,d1,d2

def mk(x,M,N):
    L=np.exp(x[:M]); L/=L.sum(); g=np.exp(x[M:2*M-1]); L2=np.exp(x[2*M-1:2*M-1+N]); L2/=L2.sum(); g2=np.exp(x[2*M-1+N:])
    S=[];p=0.
    for i in range(M): S.append((p,p+L[i])); p+=L[i]+(g[i] if i<M-1 else 0)
    T=[];p=0.
    for i in range(N): T.append((p,p+L2[i])); p+=L2[i]+(g2[i] if i<N-1 else 0)
    return S,T,L,g,L2,g2

def grow(x,M,N,rng):   # insert a small component into S or Sigma of a good configuration
    L=x[:M]; g=x[M:2*M-1]; L2=x[2*M-1:2*M-1+N]; g2=x[2*M-1+N:]
    if rng.random()<.5: i=rng.integers(0,M+1); L=np.insert(L,i,L.max()+rng.uniform(-7,-2)); g=np.insert(g,min(i,M-1),rng.uniform(-6,1)); M+=1
    else: i=rng.integers(0,N+1); L2=np.insert(L2,i,L2.max()+rng.uniform(-7,-2)); g2=np.insert(g2,min(i,N-1),rng.uniform(-6,1)); N+=1
    return np.concatenate([L,g,L2,g2]),M,N
def obj(x,M,N):
    if np.any(x<LO) or np.any(x>3.5): return 9.
    try: S,T,L,g,L2,g2=mk(x,M,N); r=bound6(S,T)
    except Exception: return 9.
    return (1-2*r[0])/min(r[3],r[4])
if __name__=='__main__':
    rng=np.random.default_rng(int(sys.argv[1])); t0=time.time(); lim=float(sys.argv[2]); Mmax=int(sys.argv[3]); best={}
    out=sys.stdout
    while time.time()-t0<lim:
        q=10**rng.uniform(-2.3,-.4); L0=np.log([1-q,q]); x=np.concatenate([L0 if rng.random()<.5 else L0[::-1],[rng.uniform(-3,.8)],L0 if rng.random()<.5 else L0[::-1],[rng.uniform(-3,.8)]]); M=N=2; v=obj(x,M,N)
        while M+N<=2*Mmax:
            st=.4; n=0
            while st>.03 and n<260 and time.time()-t0<lim:
                y=x+st*rng.normal(size=len(x))*(rng.random(len(x))<.45); w=obj(y,M,N); n+=1
                if w<v: v,x=w,y; st=min(st*1.3,.8)
                else: st*=.975
            if v<best.get((M,N),(9,))[0]: best[(M,N)]=(v,x.copy()); S,T,L,g,L2,g2=mk(x,M,N); r=bound6(S,T); print('%5d'%(time.time()-t0),(M,N),'margin %.4f best %.5f d %.4f %.4f'%(v,r[0],r[3],r[4]),'S',np.round(L,5).tolist(),np.round(g,4).tolist(),'Sig',np.round(L2,5).tolist(),np.round(g2,4).tolist(),file=out,flush=True)
            if v<0 or time.time()-t0>lim: break
            c=[grow(x,M,N,rng) for _ in range(10)]; c=[(obj(*z),)+z for z in c]; c.sort(key=lambda z:z[0]); v,x,M,N=c[0]
    print('END',{k:round(b[0],4) for k,b in sorted(best.items())},file=out,flush=True)
