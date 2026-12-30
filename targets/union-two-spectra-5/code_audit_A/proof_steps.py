# Curated by Paata Ivanisvili
# Inequalities in the proofs of Theorems 1 and 9 on the graph family: incidence graph of PG(2,q), labels r_v = 5^v (exact integers).
# gamma_1..gamma_N: random orthonormal systems, also concentrated near one vertex. Checks sum|rho|^2 = 1/N, (3.a), (6.a), (6.b), (6.c).
import numpy as np, itertools, math
from collections import defaultdict
rng=np.random.default_rng(3)
def plane(q):
    P=[(1,a,b) for a in range(q) for b in range(q)]+[(0,1,a) for a in range(q)]+[(0,0,1)]; n=len(P)
    return [(i,n+j) for i,x in enumerate(P) for j,y in enumerate(P) if sum(s*t for s,t in zip(x,y))%q==0],2*n
def test(q,conc,Nfrac,e1):
    E,n=plane(q); r=[5**v for v in range(n)]; L1=[r[u]+r[v] for u,v in E]; L2=r; lam=L1+L2; cls=[0]*len(L1)+[1]*len(L2); K=len(lam); N=max(1,int(Nfrac*K))
    special={}                                        # special pair -> assigned point (the edge), so d = 2
    for i,(u,v) in enumerate(E):
        for w in (u,v): special[i,len(L1)+w]=special[len(L1)+w,i]=i
    wt=np.ones(K)
    if conc:
        b=0
        for i,(u,v) in enumerate(E):
            if b in (u,v): wt[i]=conc; wt[len(L1)+(v if u==b else u)]=conc
    G=(rng.normal(size=(K,N))+1j*rng.normal(size=(K,N)))*wt[:,None]; Q,_=np.linalg.qr(G); rho=Q @ Q.conj().T/N; d=np.real(np.diag(rho))
    u=defaultdict(complex); v=defaultdict(complex); w=defaultdict(complex); o=defaultdict(float); B=0; M=defaultdict(int); Y=[defaultdict(float),defaultdict(float)]
    H=defaultdict(complex); pop=set(r)
    for i in range(K):
        for j in range(K):
            if i==j: continue
            k=lam[i]-lam[j]; Y[cls[i]][k]+=d[j]
            if cls[i]==cls[j]: u[k]+=rho[i,j]
            elif (i,j) in special: w[k]+=rho[i,j]; o[k]+=d[special[i,j]]
            else: v[k]+=rho[i,j]; M[k,cls[i]]+=1
            if cls[i]==0: H[k]+=rho[i,j]             # j=2 in Theorem 1: Lambda^(2)=L1, S_2 = everything
    HS=(abs(rho)**2).sum(); assert abs(HS-1/N)<1e-10; assert max(M.values())<=1
    b3=sum(abs(z)**2 for k,z in H.items() if k not in pop)
    assert b3<=2/N+1e-12 and sum(abs(z)**2 for z in u.values())<=2/N+1e-12 and sum(abs(z)**2 for z in v.values())<=4/N+1e-12
    I=math.ceil(2/e1); big=[sum(1 for y in Yj.values() if y>e1) for Yj in Y]
    if N>=I*I: assert max(big)<I
    S={k for Yj in Y for k,y in Yj.items() if y>e1}; S|={-k for k in S}
    for k,z in w.items():
        if k not in S: assert abs(z)**2<=4*e1*o[k]+1e-12
    c=sum(abs(z)**2 for k,z in w.items() if k not in S); assert c<=16*e1+1e-12 and sum(o.values())<=4+1e-9
    return b3*N, c/(16*e1), len(S), max(big), N>=I*I
for q in (2,3,5):
    out=[test(q,c,f,e) for c in (0,3,10,30) for f in (.1,.3,.6) for e in (.5,.2,.05,.02)]
    print('q=%d: %d systems, all inequalities hold; max N*|B_2|^2 = %.2f (bound 2), max of (6.c)/bound = %.3f, max #S = %d, (6.b) tested in %d cases'%(q,len(out),max(x[0] for x in out),max(x[1] for x in out),max(x[2] for x in out),sum(x[4] for x in out)))
