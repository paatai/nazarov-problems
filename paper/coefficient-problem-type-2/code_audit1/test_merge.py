# Curated by Paata Ivanisvili
# Tests made at the merge of the paper audits (paper coefficient-problem-type-2, version 1.1). Not a proof.
# (1) Theorem 6(a) with the constant 1/(1+r) and its proof with weights p_j; (2) Proposition 7.1 by a monotone iteration.
import numpy as np, itertools
rng=np.random.default_rng(11)
def flip(s,j): return s[:j]+(-s[j],)+s[j+1:]
def maps(m,size):
    S=list(itertools.product([-1,1],repeat=m)); base=rng.standard_normal((m,2**(m-1)))*size*rng.random((m,1)); F={}
    if rng.random()<.4: base=np.sign(base)*size
    for s in S:
        v=np.zeros(m)
        for j in range(m):
            k=int(''.join(str((x+1)//2) for i,x in enumerate(s) if i!=j) or '0',2); v[j]=s[j]+base[j,k]
        F[s]=v
    return S,F
def theorem6a(trials):
    worst=9; cond=9; big=0
    for _ in range(trials):
        m=int(rng.integers(1,6)); S,F=maps(m,rng.choice([.05,.2,.5,1.5])); A=np.array(S,float); W=np.array([F[s] for s in S])
        V=lambda t: np.prod((1+A*t)/2,axis=1) @ W
        I=np.array([[max(abs(F[s][i]-F[flip(s,j)][i]) for s in S)/2 for j in range(m)] for i in range(m)])
        r=(I.sum(axis=1)-1).max(); big=max(big,r); R=1.02*(1+r); p=np.linalg.solve((np.eye(m)-I/R).T,np.ones(m))
        cond=min(cond,((R*p-p @ I)/p).min()); eps=.98/R; al=(R+1/eps)/2
        th=lambda t: (p*np.where(abs(v:=V(t))<=eps,v*v/(2*eps),abs(v)-eps/2)).sum()-al/2*(p*t*t).sum()
        g=np.array(list(itertools.product(np.linspace(-1,1,{1:401,2:61,3:17,4:9,5:6}[m]),repeat=m)))
        k=int(np.argmax([th(t) for t in g])); t=g[k].copy(); best=th(t); step=.2
        while step>1e-6:
            imp=False
            for j in range(m):
                for sg in (1,-1):
                    q=t.copy(); q[j]=min(1,max(-1,q[j]+sg*step)); val=th(q)
                    if val>best+1e-14: t,best,imp=q,val,True
            if not imp: step/=2
        worst=min(worst,np.abs(V(t)).min()/eps)
    return worst,cond,big
def balance(trials):
    """from t=1 one lowers, for every j, the side with the larger maximum to the smaller maximum; every solution stays below t"""
    low=9; err=0
    for _ in range(trials):
        m=int(rng.integers(1,8)); A=np.array(list(itertools.product([-1,1],repeat=m))); L=np.exp(rng.standard_normal(A.shape)*rng.choice([.3,1,3])); t=np.ones(len(A))
        for it in range(200000):
            old=t.copy()
            for j in range(m):
                a=(t*L[:,j])[A[:,j]==1].max(); b=(t*L[:,j])[A[:,j]==-1].max(); t=np.minimum(t,min(a,b)/L[:,j])
            if np.abs(old-t).max()<=1e-15: break
        G=[((t*L[:,j])[A[:,j]==1].max(),(t*L[:,j])[A[:,j]==-1].max()) for j in range(m)]
        err=max(err,max(abs(a/b-1) for a,b in G)); low=min(low,t.max())
    return low,err
w,c,b=theorem6a(250); print('Theorem 6(a): min |V_i|/eps at the maximum point = %.4f (>= 1), min (R p_j - sum_i p_i I_ij)/p_j = %.3f (>= 0), largest r = %.1f'%(w,c,b))
l,e=balance(400); print('Proposition 7.1: 400 systems, m <= 7: smallest max t = %.12f (= 1), largest relative difference of the two maxima %.1e'%(l,e))
