# Curated by Paata Ivanisvili : exact brute-force test of Theorem J* and Corollary 5. All end points are integers (unit 1/U), points z and mirrors on the half grid, so all closed conditions
# are tested also at the end points. own implementation from the text of the theorem (no code of line A).
import numpy as np,sys
U=60; rng=np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 1); INF=10**9
MUT=''
def test(cor5):
    x1=int(rng.integers(0,U//2)); a=U//2+x1; a1=U//2-x1                       # units 1/U
    s0=int(rng.integers(0,2*x1+1))
    A=int(rng.integers(1,a+1)); A1=int(rng.integers(1,a1+1))
    if (A+A1>2*a1+s0)!=(MUT=='A+A1 too large'): return None
    if cor5 and A<s0 and MUT!='A<s0': return None
    if MUT=='A<s0' and A>=s0: return None
    def comps(n,lo,hi):
        out=[]
        for _ in range(n):
            if hi-lo<2: break
            p=int(rng.integers(lo,hi)); q=min(hi,p+int(rng.integers(1,max(2,U//3)))); out.append((p,q))
        return out
    lowF=1 if cor5 else max(1,s0)
    FR=[(p,q,int(rng.integers(1,10))) for p,q in comps(rng.integers(0,4),lowF,4*U)]; FL=[(p,q,int(rng.integers(1,10))) for p,q in comps(rng.integers(0,4),1,4*U)]
    NR=comps(rng.integers(0,3),max(1,s0),A); NL=comps(rng.integers(0,3),1,A1)
    # components of N and F may overlap in this random test: harmless (N wins, phi=+inf there), but b must still be >= on F
    M=6*U; g=np.arange(1,2*M+1)                                                # distances in half units: s=g/2
    bfun=lambda F,s2,e2:max([w for p,q,w in F if 2*p<=e2 and 2*q>=s2],default=0)    # arguments doubled: max{beta: p<=e, q>=s}
    B=lambda F,s2:max([w for p,q,w in F if 2*q>=s2],default=0)
    r=np.array([max(bfun(FR,s,s),bfun(FL,s+2*A1,max(s,2*s0)+2*U),B(FR,s+2*A+2*A1),B(FL,s+2*A+4*A1)) for s in g]); l=np.array([max(bfun(FL,u,u),bfun(FR,u+2*A,u+2*U+2*s0),B(FL,u+2*A+2*A1),B(FR,u+4*A+2*A1)) for u in g])
    if MUT=='no B_R in r': r=np.array([max(bfun(FR,s,s),bfun(FL,s+2*A1,max(s,2*s0)+2*U),B(FL,s+2*A+4*A1)) for s in g])
    if MUT=='no B_L in lambda': l=np.array([max(bfun(FL,u,u),bfun(FR,u+2*A,u+2*U+2*s0),B(FR,u+4*A+2*A1)) for u in g])
    if MUT=='s+1 instead of max(s,s0)+1': r=np.array([max(bfun(FR,s,s),bfun(FL,s+2*A1,s+2*U),B(FR,s+2*A+2*A1),B(FL,s+2*A+4*A1)) for s in g])
    if MUT=='u+1 instead of u+1+s0': l=np.array([max(bfun(FL,u,u),bfun(FR,u+2*A,u+2*U),B(FL,u+2*A+2*A1),B(FR,u+4*A+2*A1)) for u in g])
    if cor5 and MUT!='no majorant':
        for k in range(2*s0-2,0,-1): r[k-1]=max(r[k-1],r[k])                    # s=g/2<s0: majorant on (0,s0)
    inN=lambda F,s2:any(2*p<=s2<=2*q for p,q in F)
    def phi(z2):                                                                # z2 = 2z in units 1/U ; K=[-U/2,U/2] -> |z2|<=U
        if abs(z2)<=U: return INF
        s=abs(z2)-U
        if s>2*M: return 0
        return (INF if inN(NR,s) else r[s-1]) if z2>0 else (INF if inN(NL,s) else l[s-1])
    P={z:phi(z) for z in range(-2*M,2*M+1)}; bad=cnt=0
    for v in range(2*A,2*(U+s0)+1):                                             # v in half units; mirror c=v/2 ; image 2c-z: 2(2c-z)=2v'-z2 with v=v'/2
        c2=v/2.                                                                 # 2c = v/2 (units), so 2*(2c) = v
        for z2 in range(int(np.floor(v/2))+1,2*M+1):
            im=v-z2
            if im in P: cnt+=1; bad+=P[im]<P[z2]
    for v in range(2*A1,2*U+1):
        for z2 in range(-2*M,-int(np.floor(v/2))):
            im=-v-z2
            if im in P: cnt+=1; bad+=P[im]<P[z2]
    # weight must dominate the bounds on F
    for p,q,w in FR: bad+=any(r[s-1]<w for s in range(2*p,min(2*q,2*M)+1))
    for p,q,w in FL: bad+=any(l[s-1]<w for s in range(2*p,min(2*q,2*M)+1))
    # steps: breadth first search with the mirrors of the theorem: is every point outside K carried to x1 ? (points on the half grid)
    reach={2*x1}; fr=[2*x1]; 
    while fr:                                                                    # inverse steps: y=2c-x with y>=c (right) or y<=c (left)
        nx=[]
        for x in fr:
            for v in range(2*A,2*(U+s0)+1):
                y=v-x
                if 2*y>=v and abs(y)<=2*M and y not in reach: reach.add(y); nx.append(y)
            for v in range(2*A1,2*U+1):
                y=-v-x
                if 2*y<=-v and abs(y)<=2*M and y not in reach: reach.add(y); nx.append(y)
        fr=nx
    miss=[y for y in range(-2*M,2*M+1) if abs(y)>U and y not in reach]; cov=[x for x in range(-U,U+1) if (x>=max(2*x1,2*A-2*x1) or x<=-2*x1-2*A1) and x not in reach]
    # smallest weight: closure of b under all these mirrors
    r2=np.array([bfun(FR,s,s) for s in g]); l2=np.array([bfun(FL,u,u) for u in g]); R2=dict(zip(g,r2));
    return bad,cnt,len(miss)+len(cov),(x1,s0,A,A1,FR,FL,NR,NL)
def run(cor5,N,label):
    n=b=c=m=k=0; t0=0
    while n<N:
        t=test(cor5); t0+=1
        if t is None:
            if t0>200000: break
            continue
        n+=1; b+=t[0]; c+=t[1]; m+=t[2]; k+=(t[0]+t[2]>0)
        if (t[0] or t[2]) and not MUT: print('PROBLEM',t[3])
    print('%-58s configurations %d, conditions %d, violated %d, points not carried to x1 %d, bad configurations %d'%(label,n,c,b,m,k),flush=True)
N=int(sys.argv[2]) if len(sys.argv)>2 else 60
run(False,N,"Theorem J*"); run(True,N,"Corollary 5")
for MUT,c5 in (('no B_R in r',0),('no B_L in lambda',0),('s+1 instead of max(s,s0)+1',0),('u+1 instead of u+1+s0',0),('A+A1 too large',0),('no majorant',1),('A<s0',1)): run(bool(c5),max(40,N//10),'MUTATION '+MUT)
