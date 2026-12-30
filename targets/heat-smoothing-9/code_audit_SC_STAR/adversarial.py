# Curated by Paata Ivanisvili
# (A) Theorem 4' of the audit: maximise F_f(sigma)/||f||^p over T_d(n) and compare with exp(-d sigma^2(p-1)/(2(p-2)+sigma(p-1)))
# (B) 3.4 for m=1,2 blocks: the symmetrisation really leaves only multiples of G (dimension of the space of invariant functions of degree <= m)
import numpy as np, itertools
from scipy.optimize import minimize
from multiprocessing import Pool
def walsh(n):
    H=np.ones((1,1))
    for _ in range(n): H=np.kron(H,[[1,1],[1,-1]])
    return H,np.array([bin(i).count('1') for i in range(2**n)])
def job(a):
    n,d,p,s=a; H,lev=walsh(n); N=2**n; ids=np.arange(N); keep=ids[lev>=d]; rng=np.random.default_rng(3); sz=np.array([bin(m).count('1') for m in range(N)]); pr=s**sz*(1-s)**(n-sz); M=[(ids&m)==0 for m in range(N)]; best=-9
    def fg(c):
        C=np.zeros(N); C[keep]=c; f=H @ C; sc=np.abs(f).max(); f=f/sc; C=C/sc; D=(np.abs(f)**p).mean(); F=0; g=np.zeros(N)
        for m in range(N):
            e=H @ (C*M[m]); F+=pr[m]*(np.abs(e)**p).mean(); g+=pr[m]*M[m]*(H @ (p*np.abs(e)**(p-1)*np.sign(e)))/N
        q=np.log(F/D); return -q,-(g/F-(H @ (p*np.abs(f)**(p-1)*np.sign(f)))/N/D)[keep]/sc
    for t in range(10):
        c=rng.normal(size=len(keep))*(1 if t%2 else rng.random(len(keep))<.4)
        if not np.abs(c).max(): continue
        z=minimize(fg,c,jac=True,method="L-BFGS-B",options=dict(maxiter=300)); best=max(best,-z.fun)
    return n,d,p,s,-best/(d*s*s*(p-1)/(2*(p-2)+s*(p-1)))
if __name__=="__main__":
    J=[(n,d,p,s) for n in (2,3,4,5) for d in range(1,n+1) for p in (2.,2.3,3.,6.,20.,80.) for s in (.03,.2,.5,.9)]
    with Pool(8) as P: R=P.map(job,J,chunksize=1)
    m=min(R,key=lambda r:r[4]); print("(A) smallest (true exponent)/(claimed exponent) over",len(R),"cases:",round(m[4],4),"at n,d,p,sigma =",m[:4])
    for p in (2.3,3.,6.,20.,80.): print("    p =",p,": smallest quotient",round(min(r[4] for r in R if r[2]==p),3))
    for m in (1,2):
        n=3*m; S=[A for r in range(m+1) for A in itertools.combinations(range(n),r)]; inv=[tuple(sorted(len([i for i in A if i//3==b]) for b in range(m))) for A in S]; odd=[tuple(len([i for i in A if i//3==b]) for b in range(m)) for A in S if all(len([i for i in A if i//3==b])%2 for b in range(m))]
        print(f"(B) m={m}: spectra of degree <= m that are odd in every block:",len(odd),"sets, block types",set(odd)," -> one function after symmetrisation")
