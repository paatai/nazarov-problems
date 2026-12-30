# Curated by Paata Ivanisvili
# Attempts to refute Lemma 2.1, Theorem 6 and the numbers of Proposition 5 (paper coefficient-problem-type-2, draft 1). Not a proof.
import numpy as np, itertools, math
rng=np.random.default_rng(5)
def lemma21(trials=60):
    worst=9
    for _ in range(trials):
        m=int(rng.integers(1,8)); N=int(rng.integers(1,2*m+3))
        kind=rng.integers(3)
        U=rng.standard_normal((N,m)) if kind==0 else (rng.standard_normal((N,m))*(rng.random((N,m))<.4) if kind==1 else np.eye(m))
        U=U/np.maximum(np.linalg.norm(U,axis=1,keepdims=True),1e-12)*rng.random((len(U),1))**.2
        B=np.abs(rng.standard_normal((4000,m)))*(rng.random((4000,m))<rng.random((4000,1))); B=np.vstack([B[np.linalg.norm(B,axis=1)>0],np.eye(m)]); B/=np.linalg.norm(B,axis=1,keepdims=True)
        d=np.max(B @ np.abs(U).T,axis=1).min()          # an upper bound of d(K), so the test is stricter than the lemma
        if d<1e-9: continue
        S=np.array(list(itertools.product([-1,1],repeat=m)))
        for b in B[rng.integers(len(B),size=25)]:
            M=np.abs((S*b) @ U.T).max(axis=1).mean()    # mean over the signs, exact
            worst=min(worst,M/d**2)
    return worst
def maps(m,size):
    S=list(itertools.product([-1,1],repeat=m)); F={}
    base=rng.standard_normal((m,2**(m-1)))*size*rng.random((m,1))
    if rng.random()<.5: base=np.sign(base)*size
    for s in S:
        v=np.zeros(m)
        for j in range(m):
            rest=[(x+1)//2 for i,x in enumerate(s) if i!=j]; k=int(''.join(map(str,rest)) or '0',2)
            v[j]=s[j]+base[j,k]
        F[s]=v
    return S,F
def V(S,F,t): return sum(np.prod([(1+si*ti)/2 for si,ti in zip(s,t)])*F[s] for s in S)
def flip(s,j): return s[:j]+(-s[j],)+s[j+1:]
def thm6(trials=300):
    wa=wb=9; gm=0
    for _ in range(trials):
        m=int(rng.integers(1,6)); S,F=maps(m,rng.choice([.05,.2,.5,1.5]))
        I=np.array([[max(abs(F[s][i]-F[flip(s,j)][i]) for s in S)/2 for j in range(m)] for i in range(m)])
        r=(I.sum(axis=1)-np.diag(I)).max(); G=max(np.abs(F[s]-F[flip(s,j)]).sum() for s in S for j in range(m)); gm=max(gm,G)
        A=[]; x={}                                     # part (a), the algorithm of the paper
        while len(A)<m:
            L={l:1+sum(I[l,i]*x[i] for i in A) for l in range(m) if l not in A}; l=min(L,key=L.get); x[l]=L[l]; A.insert(0,l)
        t=np.zeros(m)
        for l in A:
            h=V(S,F,t)[l]; t[l]=(1 if h>=0 else -1)*math.exp(-r)*x[l]
        assert np.abs(t).max()<=1+1e-12; wa=min(wa,np.abs(V(S,F,t)).min()*math.exp(r))
        eps=.98*2/G; al=(G/2+1/eps)/2; u=lambda y: np.where(abs(y)<=eps,y*y/(2*eps),abs(y)-eps/2).sum()   # part (b): global maximum of Theta on a grid
        grid=np.array(list(itertools.product(np.linspace(-1,1,{1:401,2:81,3:21,4:11,5:7}[m]),repeat=m)))
        W=np.array([[np.prod([(1+si*ti)/2 for si,ti in zip(s,t)]) for s in S] for t in grid]) @ np.array([F[s] for s in S])
        Th=np.where(abs(W)<=eps,W*W/(2*eps),abs(W)-eps/2).sum(axis=1)-al/2*(grid**2).sum(axis=1)
        k=Th.argmax(); t=grid[k].copy(); step=.1; best=Th[k]
        while step>1e-5:
            imp=False
            for j in range(m):
                for sg in (1,-1):
                    q=t.copy(); q[j]=min(1,max(-1,q[j]+sg*step)); val=u(V(S,F,q))-al/2*(q @ q)
                    if val>best+1e-14: t,best,imp=q,val,True
            if not imp: step/=2
        wb=min(wb,np.abs(V(S,F,t)).min()/eps)
    return wa,wb,gm
print('Lemma 2.1 (random signs): smallest M/(d^2|b|) = %.3f; claimed >= %.4f'%(lemma21(),math.sqrt(math.pi/2)/6))
print('Theorem 6: min |v_i| e^r = %.4f (>= 1), min |v_i|/eps at the maximum of Theta = %.4f (>= 1), largest Gamma %.1f'%thm6())
for N in (1,2,5,50): print('Prop. 5, N=%d: 2 sum(1-k/(N+1))^2 = %.4f >= N/2 = %.1f'%(N,2*sum((1-k/(N+1))**2 for k in range(1,N+1)),N/2))
