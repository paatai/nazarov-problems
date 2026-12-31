# Curated by Paata Ivanisvili : brute-force test of the CONCLUSION of Theorem J* and Corollary 5 for an interval T' of length 1.
# Then A^l_x(T_0,T') = h(x) = the largest function with h <= l off T_0 and (-Laplace)^{1/2} h <= 1  = min over stopping rules (stop only off T_0) of E_x[time + l(X)].
# Discrete process: jump kernel 1/(pi h((i-j)^2-1/4)) symmetric, decreasing, row sums 0: the reflection principle is exact for mirrors of the lattice. No code of line A.
import numpy as np,sys,time
U=24; h=1./U; M=5*U; n=2*M; idx=np.arange(-M,M)                          # cell k: centre (k+1/2)/U ; K: k=-U/2..U/2-1
D=np.subtract.outer(idx,idx).astype(float); G=-1./(np.pi*h*(D*D-.25))
rng=np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 1)
half=U//2; Kc=(idx>=-half)&(idx<half)
def value(T0,l):                                                          # obstacle problem, policy iteration
    S=T0.copy()
    for it in range(200):
        x=l.copy(); iS=np.where(S)[0]; iC=np.where(~S)[0]
        x[iS]=np.linalg.solve(G[np.ix_(iS,iS)],1-G[np.ix_(iS,iC)] @ l[iC])
        if it==0: V=x.copy()                                              # V=u_{T0}+E l on T_0
        res=1-G @ x                                                         # must be >=0 where we stop (else continue)
        S2=T0|(S&(x<=l+1e-13))|((~S)&(res<-1e-11))
        if (S2==S).all(): return x,V
        S=S2
    raise RuntimeError
def draw(cor5,MUT=''):
    k1=int(rng.integers(0,half)); a=U+2*k1+1; a1=U-2*k1-1                 # units 1/(2U)
    s0=int(rng.integers(0,2*(2*k1+1)+1)) if rng.random()<.5 else 2*(2*k1+1)
    if rng.random()<.5:
        A=a; A1=min(a1,2*a1+s0-A)
        if A1<=0: return None
    else:
        A=int(rng.integers(1,a+1)); A1=int(rng.integers(1,a1+1))
        if A+A1>2*a1+s0: return None
    if cor5 and A<s0: return None
    def comps(nn,lo,hi,free):
        out=[]
        for _ in range(nn):
            if hi-lo<1: break
            p=int(rng.integers(lo,hi)); q=min(hi,p+int(rng.integers(1,max(2,U)))); 
            if all(q<c or p>d for c,d in free): out.append((p,q)); free.append((p,q))
        return out
    # end points in cells: right component = 1/2+[p,q]/U ; distance conditions: units 1/(2U)
    up=lambda x:-(-x//2)
    NR=comps(rng.integers(0,3),max(1,up(s0)),A//2,fr:=[]); NL=comps(rng.integers(0,3),1,A1//2,fl:=[])
    Fr=comps(rng.integers(0,4),1 if cor5 else max(1,up(s0)),3*U,fr); Fl=comps(rng.integers(0,4),1,3*U,fl)
    be=lambda:float(rng.random()*2) if rng.random()<.8 else float(rng.random()*8)
    FR=[(2*p,2*q,be()) for p,q in Fr]; FL=[(2*p,2*q,be()) for p,q in Fl]
    b=lambda F,s,e:max([w for p,q,w in F if p<=e and q>=s],default=0.); B=lambda F,s:max([w for p,q,w in F if q>=s],default=0.)
    r=lambda s:max(b(FR,s,s),0 if MUT=='r1' else b(FL,s+A1,max(s,s0)+2*U),0 if MUT=='r2' else B(FR,s+A+A1),0 if MUT=='r3' else B(FL,s+A+2*A1))
    lam=lambda u:max(b(FL,u,u),0 if MUT=='l1' else b(FR,u+A,u+2*U+s0),0 if MUT=='l2' else B(FL,u+A+A1),0 if MUT=='l3' else B(FR,u+2*A+A1))
    l=np.zeros(n); T0=Kc.copy()
    for i,k in enumerate(idx):
        if k>=half: l[i]=r(2*(k-half)+1)
        elif k<-half: l[i]=lam(2*(-half-k)-1)
    if cor5 and MUT!='maj':                                               # monotone majorant on (0,s0): all half grid points and cell centres
        vals=[(s,r(s)) for s in range(1,s0)]
        for i,k in enumerate(idx):
            s=2*(k-half)+1
            if k>=half and s<s0: l[i]=max(v for t,v in vals if t>=s)
    for p,q in NR: T0|=(idx>=half+p)&(idx<half+q)
    for p,q in NL: T0|=(idx<-half-p)&(idx>=-half-q)
    x2=2*idx+1; X1=2*k1+1
    cov=Kc&((x2>=max(X1,A-X1)*1)|(x2<=-X1-A1)) if False else Kc&((x2>=np.maximum(X1,2*A//2-X1))|(x2<=-X1-A1))
    return k1,A,A1,s0,NR,NL,FR,FL,T0,l,cov
def run(cor5,N,MUT=''):
    m=0; worst=-9; bad=0; worstout=-9; t0=time.time(); badoff=0
    while m<N:
        d=draw(cor5,MUT)
        if d is None: continue
        m+=1; k1,A,A1,s0,NR,NL,FR,FL,T0,l,cov=d; i1=k1+M
        hh,V=value(T0,l); rhs=V[i1]; nk=cov|(T0&~Kc); nk[i1]=False
        off=~T0
        e=(hh[nk]-rhs).max() if nk.any() else -9; eo=(hh[off]-rhs).max(); worst=max(worst,e,eo); nb=(e>1e-9)or(eo>1e-9); bad+=nb
        if nb and not MUT: print('VIOLATION',e,eo,d[:8])
        rest=Kc&~cov; rest[i1]=False
        if rest.any(): worstout=max(worstout,(hh[rest]-rhs).max())
    print('%-12s %-6s configurations %5d  largest (A_x - bound) over covered x, N and the complement of T_0: %.2e   configurations with a violation: %d ; x in K not covered: largest difference %.3f   (%.0f s)'%('Corollary 5' if cor5 else 'Theorem J*',MUT,m,worst,bad,worstout,time.time()-t0),flush=True)
if __name__=='__main__':
    N=int(sys.argv[2]) if len(sys.argv)>2 else 300
    run(False,N); run(True,N)
    for MUT in ('r1','r2','r3','l1','l2','l3'): run(False,N//2,MUT)
    run(True,N//2,'maj')
