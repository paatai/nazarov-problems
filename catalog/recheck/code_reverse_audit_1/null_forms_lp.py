# Reverse status audit 1, note on N058: linear programme on a grid (evidence only, proves nothing).
# Which pairs (s,d) are "positive" in the sense of targets/riesz-null-forms-integer (kernels B = VL with
# L = (P-Q)(PQ)^{-H} R^{1-H} sum_{k<=K} (D/(PQR))^k W_k, s = 2H-1), and does it help to drop the condition for l = 1?
# (For (ii) => (i) of N058 the square functions with l = 1 are bounded by hypothesis.)
# Check against proved facts: (13,400) is positive (Proposition 4.1 there, K = 1); (31,91) is not (constructor_A2.md there, Table 3).
# usage: python3 null_forms_lp.py s1,s2,... d1,d2,... K drop(0|1)
# L = (P-Q)(PQ)^{-H} R^{1-H} sum_k (D/(PQR))^k W_k ; vertex sum of VL = c * p_s ; multipliers (2.9)
import numpy as np, sys, time
from collections import defaultdict
from scipy.special import loggamma, gammaln, gammasgn
from scipy.optimize import linprog

def pmul(a,b):
    r=defaultdict(float)
    for (i,j,k),x in a.items():
        for (l,m,n),y in b.items(): r[(i+l,j+m,k+n)]+=x*y
    return r
D={(2,0,0):1.,(0,2,0):1.,(0,0,2):1.,(1,1,0):-2.,(0,1,1):-2.,(1,0,1):-2.}
def space(H,K):
    """matrix beta (pairs x params) after imposing (K1),(K2)"""
    params=[]   # polynomials F = (PQ)^{H+K} R^{H-1+K} L
    pq={(1,0,0):1.,(0,1,0):-1.}
    Dk=[{(0,0,0):1.}]
    for k in range(K): Dk.append(pmul(Dk[-1],D))
    lin=[]
    for k in range(K+1):
        n=H-1+k
        fac=pmul(pq,Dk[k]); fac={(a+K-k,b+K-k,c+K-k):x for (a,b,c),x in fac.items()}
        for c in range(n+1):
            for a in range((n-c)//2+1):
                b=n-c-a
                W={(a,b,c):1.} if a==b else {(a,b,c):1.,(b,a,c):1.}
                val=sum(x for (i,j,l),x in W.items() if j==0)
                params.append(pmul(fac,W)); lin.append((k,val))
    # beta(u,v): coefficient of P^{u+K} Q^{v+K} R^{H+K-u-v}
    pairs=sorted({(i-K,j-K) for f in params for (i,j,k) in f if i>j})
    idx={p:i for i,p in enumerate(pairs)}
    Bm=np.zeros((len(pairs),len(params)))
    for m,f in enumerate(params):
        for (i,j,k),x in f.items():
            if i>j: Bm[idx[(i-K,j-K)],m]+=x
    # vertex sum of VL
    mon=defaultdict(lambda: defaultdict(float))
    def add(col,a,b,c,x):  # monomial P^a Q^b R^c of B (B symmetric in P,Q): vertex sum -> multiset
        mon[tuple(sorted((a,b,c)))][col]+=x
    for col,(u,v) in enumerate(pairs):
        for (uu,vv,sg) in ((u,v,1.),(v,u,-1.)):
            a,b,c=uu-H,vv-H,1-u-v
            add(col,a,b,c,sg*(uu-vv)); add(col,a+1,b,c-1,sg*c); add(col,a,b+1,c-1,-sg*c)
    # p_s = vertex sum of (P+Q-R)(PQ)^{-H}/2
    cols=len(pairs)
    for (a,b,c,x) in ((1-H,-H,0,.5),(-H,1-H,0,.5),(-H,-H,1,-.5)): add(cols,a,b,c,-x)
    keys=list(mon); Vm=np.zeros((len(keys),cols+1))
    for r,k in enumerate(keys):
        for c,x in mon[k].items(): Vm[r,c]=x
    G=np.hstack([Vm[:,:cols]@Bm, Vm[:,cols:]])
    ex=np.zeros((K+1,len(params)+1))
    for m,(k,val) in enumerate(lin): ex[k,m]=val
    G=np.vstack([G,ex]); 
    sc=np.abs(G).max(axis=1); G=G[sc>0]/sc[sc>0][:,None]
    U,S,Vt=np.linalg.svd(G); rank=(S>1e-10*S[0]).sum(); N=Vt[rank:].T
    Be=Bm@N[:-1]
    # remove combinations with zero beta
    u,s_,vt=np.linalg.svd(Be,full_matrices=False); keep=s_>1e-10*s_[0]
    return pairs,u[:,keep],S[max(0,rank-1)]/S[0],(S[rank]/S[0] if rank<len(S) else 0)

def cfun(n,Delta):
    b=n-1
    if b<=0: return 0.0,-np.inf
    return gammasgn(Delta-n), gammaln(Delta-n)-gammaln(b)
def mult(pairs,s,d,ls,etas):
    H=(s+1)//2; Delta=d/2+1
    L,E=np.meshgrid(ls,etas,indexing='ij'); L=L.ravel().astype(float); E=E.ravel(); x=(L-1)/2
    us=sorted({w for p in pairs for w in p})
    lg={u:loggamma(x+u+1j*E)-loggamma(x+Delta-u-1j*E) for u in us}
    si=np.zeros((x.size,len(pairs))); lo=np.full((x.size,len(pairs)),-np.inf)
    for j,(u,v) in enumerate(pairs):
        sg,lc=cfun(u+v,Delta)
        if sg==0: continue
        z=lg[u]+np.conj(lg[v]); si[:,j]=sg*np.sin(z.imag); lo[:,j]=lc+z.real
    base=lo.max(axis=1); return si*np.exp(lo-base[:,None]),L,E
def grid_rows(pairs,Be,s,d,ls,etas):
    A,L,E=mult(pairs,s,d,ls,etas); M=A@Be; rs=np.abs(M).max(axis=1); return M/rs[:,None],L,E,rs
def adaptive(s,d,K,dr,rounds=8,verbose=True):
    H=(s+1)//2; pairs,Be,a,b=space(H,K)
    ls=list(range(0,31))+[int(v) for v in np.unique(np.round(np.geomspace(34,4000,12)))]
    etas=np.r_[np.geomspace(0.02,1,6)[:-1],np.linspace(1,40,24),np.geomspace(43,2000,12)]
    if dr: ls=[l for l in ls if l!=1]
    M,L,E,rs=grid_rows(pairs,Be,s,d,ls,etas)
    # dense test grid
    lt=[l for l in list(range(0,121))+[int(v) for v in np.unique(np.round(np.geomspace(125,6000,40)))] if not (dr and l==1)]
    et=np.r_[np.geomspace(0.01,1,14)[:-1],np.linspace(1,60,160),np.geomspace(61,4000,50)]
    T,LT,ET,rt=grid_rows(pairs,Be,s,d,lt,et)
    for r in range(rounds):
        U,S,Vt=np.linalg.svd(M,full_matrices=False); keep=S>1e-10*S[0]; W=Vt[keep].T/S[keep]*np.sqrt(M.shape[0])
        M2=M@W; m,n=M2.shape
        c=np.zeros(n+1); c[-1]=-1
        res=linprog(c,A_ub=np.hstack([-M2,np.ones((m,1))]),b_ub=np.zeros(m),bounds=[(-1,1)]*n+[(None,None)],method='highs')
        t=res.x[-1]; k=W@res.x[:-1]; v=T@k; bad=np.argsort(v)[:400]
        nb=(v<0).sum()
        if verbose: print("  round %d rows %d t=%.2e  min on dense grid %.2e at (l,eta)=(%d,%.2f), violations %d"%(r,m,t,v.min(),LT[v.argmin()],ET[v.argmin()],nb),flush=True)
        if t<1e-9: return 'infeasible',t
        if nb==0: return 'feasible',v.min()
        M=np.vstack([M,T[bad[v[bad]<t*0.2]]])
    return 'undecided',t

if __name__=='__main__':
    S=[int(v) for v in sys.argv[1].split(',')]; Ds=[int(v) for v in sys.argv[2].split(',')]; K=int(sys.argv[3]); dr=int(sys.argv[4])
    for s in S:
        for d in Ds:
            r=adaptive(s,d,K,dr,rounds=9,verbose=False)
            print("s=%d d=%d K=%d %s: %s (margin %.1e)"%(s,d,K,"l != 1" if dr else "all l",r[0],r[1]),flush=True)
