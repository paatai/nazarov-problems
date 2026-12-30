# Curated by Paata Ivanisvili
# (A) SC Section 4: bookkeeping of the decision tree (weights, energies); depth limit [d/2] against ceil(d/2) for odd d
# (B) STAR Theorems 1,2; maximum of sum_j||E_jf||^p/||f||^p on T_d(n) (is (*) violated for large p?); Theorem 4 with gamma>=sigma^2/3 (supplement)
# (C) STAR Theorem 3(c): the hypothesis fails: ratio (||g||_2^{1-th}||g||_q^th/||g||_p) for g=(x1+x2+x3)/sqrt3
import numpy as np, itertools
from scipy.optimize import minimize
rng=np.random.default_rng(2)
def cube(n): return 1-2*((np.arange(2**n)[:,None]>>np.arange(n))&1)
def walsh(n):
    H=np.ones((1,1))
    for _ in range(n): H=np.kron(H,[[1,1],[1,-1]])
    return H,np.array([bin(i).count('1') for i in range(2**n)])
def tree(R,n,tau,maxd):
    leaves=[]; q=[0.]; tot=(R**2).sum(); idx=np.arange(2**n)
    def rec(S,free,depth):
        r=R[S]; m=(r**2).sum(); w=m/tot
        if m==0: return
        I={}
        for i in free:
            pos={s:t for t,s in enumerate(S)}; fl=np.array([pos[s^(1<<i)] for s in S]); I[i]=(((r-r[fl])/2)**2).sum()/m
        big=[i for i in free if I[i]>=tau-1e-12]
        if not big or depth==maxd: leaves.append((w,depth,sum(I.values()),max(I.values(),default=0),bool(big))); return
        i=max(big,key=lambda i:I[i]); q[0]+=w*I[i]
        for b in (0,1): rec(S[((S>>i)&1)==b],[k for k in free if k!=i],depth+1)
    rec(idx,list(range(n)),0); return leaves,q[0]
n=7; bad=0; err=0
for t in range(200):
    X=cube(n); R=np.prod([1+rng.uniform(.6,.999)*X[:,i] if i<rng.integers(1,5) else 1+rng.uniform(0,.2)*X[:,i] for i in range(n)],axis=0)*(1+.1*rng.normal(size=2**n)); r0=R
    H,lev=walsh(n); k=(lev*(H @ R/2**n)**2).sum()/((H @ R/2**n)**2).sum(); d=[5,7,9][t%3]; tau=4*k/d
    for md in (d//2,(d+1)//2):
        L,q=tree(R,n,tau,md); err=max(err,abs(sum(w*e for w,_,e,_,_ in L)+q-k)); good=[l for l in L if l[1]<d/2]; assert sum(l[0] for l in good)>=.5-1e-12 and sum(l[0]*l[1] for l in L)<=d/4+1e-12
        if md==d//2 and any(l[4] for l in good): bad+=1
        if md==(d+1)//2: assert not any(l[4] for l in good)
print("(A) energy identity error",err,"; odd d, depth limit [d/2]: cases (of 200) with a leaf of depth<d/2 that still has an influence >= tau:",bad,"; with ceil(d/2): 0")
def star(a):
    n,d,p,seed=a; r=np.random.default_rng(seed); H,lev=walsh(n); B=H[:,lev>=d]; N=2**n; ids=np.arange(N); best=0; b4=9
    def fg(c):
        f=B @ c; s=np.abs(f).max(); f=f/s; A=np.abs(f); D=(A**p).sum(); num=0; g=np.zeros(N)
        for j in range(n): e=(f+f[ids^(1<<j)])/2; num+=(np.abs(e)**p).sum(); g+=p*np.abs(e)**(p-2)*e
        q=num/D; return -q,-(B.T @ (g-q*p*A**(p-2)*f))/D/s
    for t in range(14):
        c=r.normal(size=B.shape[1])*(1 if t%2 else (r.random(B.shape[1])<.3)); 
        if not np.abs(c).max(): continue
        for _ in range(2): z=minimize(fg,c,jac=True,method="L-BFGS-B",options=dict(maxiter=600)); c=z.x/np.abs(z.x).max()
        best=max(best,-z.fun)
    return n,d,p,best
if __name__=="__main__":
    from multiprocessing import Pool
    J=[(n,d,p,1) for n in (3,4,5,6) for d in range(1,n) for p in (2.5,4.,10.,30.,100.)]
    with Pool(8) as P: R=P.map(star,J,chunksize=1)
    print("(B) max over f in T_d(n) of sum_j||E_jf||^p/||f||^p minus (n-d), largest over all runs:",max(b-(n-d) for n,d,p,b in R))
    H,lev=walsh(5); sub=[sum(1<<j for j in A) for r in range(6) for A in itertools.combinations(range(5),r)]; w=9; ids=np.arange(32); mask=np.array(sub)
    for t in range(3000):
        d=rng.integers(1,6); p=[2.,3.,6.,30.][t%4]; c=rng.normal(size=32)*(lev>=d)*(rng.random(32)<rng.uniform(.1,1)); f=H @ c
        if np.abs(f).max()<1e-9: continue
        f=f/np.abs(f).max(); FA=np.array([(np.abs(H @ (c*((ids&m)==0)/np.abs(H @ c).max()))**p).mean() for m in sub]); sz=np.array([bin(m).count('1') for m in sub])
        for s in (.02,.1,.3,.7): F=(s**sz*(1-s)**(5-sz)*FA).sum()/(np.abs(f)**p).mean(); w=min(w,-np.log(max(F,1e-300))/(d*s*s*(p-1)/(2*(p-2)+s*(p-1))))
    print("    Theorem 4 with the explicit rate: min of -log F_f(sigma) / (d sigma^2(p-1)/(2(p-2)+sigma(p-1))) =",round(w,3),"(claim >= 1)")
    nm=lambda s:((3/4)*3**(-s/2)+(1/4)*3**(s/2))**(1/s) if s<900 else 3**.5
    for p,q in ((2.5,4.),(3.,6.),(4.,1e9),(4.,8.),(10.,1e9),(2.1,2.2)):
        th=(.5-1/p)/(.5-1/q); print(f"(C) p={p} q={q}: ratio per block {nm(2.)**(1-th)*nm(q)**th/nm(p):.5f} > 1")
