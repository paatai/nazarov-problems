# Curated by Paata Ivanisvili
# Supplement of the audit: is the matrix Poisson-A2 constant controlled by the tests on 1_I e (constant vectors e)?
# Hill climbing for A2 / max(T0, T0*), T0 = tests with constant vectors only, r = 1, 2.
import numpy as np, sys
import theorem1 as t1
def const_tests(ts,S,tw,W):
    z=np.exp(2j*np.pi*ts); x=np.exp(2j*np.pi*tw); r=S[0].shape[0]; q=S[0].shape[1]; n=len(ts); m=len(tw)
    gap=min(np.abs(z[:,None]-x[None,:]).min(),1.); rho=1-1e-4*gap; K=1/(x[:,None]-rho*z[None,:])
    M=np.block([[K[j,k]*(W[j].conj().T @ S[k]) for k in range(n)] for j in range(m)])
    def test(M,s,t):
        n=len(t); o=np.argsort(t); b=0.
        for a in range(n):
            A=np.zeros((r,r),complex); B=np.zeros((M.shape[0],r),complex)
            for l in range(n):
                k=o[(a+l)%n]; C=s[k].conj().T; A=A+C.conj().T @ C; B=B+M[:,k*q:(k+1)*q] @ C
                b=max(b,np.linalg.norm(B @ t1.rt(A,-.5,1e-11),2))
        return b
    return test(M,S,ts),test(M.conj().T,W,tw)
def obj(p):
    N,A,a,b=t1.const(*p); u,v=const_tests(*p); return A/max(u,v)
t1.ratio=obj; seed,r,n,steps=map(int,sys.argv[1:5]); rng=np.random.default_rng(seed); out=[]
for kind in ('random','lac','rot'):
    p=max((t1.rand(kind,n,n,r,rng) for _ in range(20)),key=obj); b,p=t1.climb(p,steps,rng); out.append('%s %.3f'%(kind,b))
print('r=%d n=%d seed=%d  A2/max(T0,T0*): '%(r,n,seed)+' | '.join(out),flush=True)
