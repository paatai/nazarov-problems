# Curated by Paata Ivanisvili
# Audit of N013: ratio N/(A2 + T + T*) for discrete r x r measures, rho close to 1, with hill climbing.
import numpy as np, sys
def rt(M,p=.5,tol=1e-12):
    w,V=np.linalg.eigh((M+M.conj().T)/2); m=max(w.max(),1e-300)
    return (V*np.where(w>tol*m,np.maximum(w,1e-300)**p,0)) @ V.conj().T
def const(ts,S,tw,W,rho=None):
    # ts, tw positions in [0,1), S, W lists of factors s_k (r x q) with S_k = s_k s_k^*
    r=S[0].shape[0]; z=np.exp(2j*np.pi*ts); x=np.exp(2j*np.pi*tw)
    gap=min(np.abs(z[:,None]-x[None,:]).min(),1.)
    if rho is None: rho=1-1e-4*gap
    K=1/(x[:,None]-rho*z[None,:])
    q=S[0].shape[1]; n=len(ts); m=len(tw)
    # operator on x-coordinates: f(z_k): u_k = s_k^* f(z_k); T: g_j = w_j^* sum_k K_jk s_k u_k
    G=np.array([[W[j].conj().T @ S[k] for k in range(n)] for j in range(m)])   # m n q q
    M=(K[:,:,None,None]*G).transpose(0,2,1,3).reshape(m*q,n*q)
    N=np.linalg.norm(M,2)
    def test(M,s,t,conj):
        n=len(t); order=np.argsort(t); best=0.
        zz=np.exp(-2j*np.pi*t) if conj else np.exp(2j*np.pi*t)
        # columns: vector of 1_I p in coordinates: s_k^*(e0+zz e1)
        C=np.array([np.hstack([s[k].conj().T,zz[k]*s[k].conj().T]) for k in range(n)]) # n q 2r
        for a in range(n):
            A=np.zeros((2*r,2*r),complex); B=np.zeros((M.shape[0],2*r),complex)
            for l in range(n):
                k=order[(a+l)%n]; A=A+C[k].conj().T @ C[k]; B=B+M[:,k*q:(k+1)*q] @ C[k]
                h=rt(A,-.5,1e-11); best=max(best,np.linalg.norm(B @ h,2))
                if a>0 and l==n-1: break
        return best
    T1=test(M,S,ts,True); T2=test(M.conj().T,W,tw,False)
    # A2: grid of points and the limits at the atoms
    A2=0.
    pts=np.concatenate([ts,tw]); hs=np.concatenate([[1.],np.exp(np.linspace(np.log(.7),np.log(1e-3*gap),40))])
    SS=np.array([s @ s.conj().T for s in S]); WW=np.array([s @ s.conj().T for s in W])
    for h in hs:
        for c in (pts if h<1 else pts[:1]):
            Z=(1-h)*np.exp(2j*np.pi*c); p=1-abs(Z)**2
            P=np.tensordot(p/np.abs(z-Z)**2,SS,1); Q=np.tensordot(p/np.abs(x-Z)**2,WW,1)
            A2=max(A2,np.linalg.norm(rt(P) @ rt(Q),2))
    return N,A2,T1,T2
def ratio(p): 
    N,A,a,b=const(*p); return N/(A+a+b)
def rand(kind,n,m,r,rng):
    if kind=='random': ts,tw=rng.random(n),rng.random(m)
    else:
        l=(max(n,m)+1); ts=0.3+2.0**(-1.5-np.arange(n)*1.0-.3*rng.random(n)); tw=0.3+2.0**(-2.0-np.arange(m)*1.0-.3*rng.random(m))
    def fac(k):
        out=[]; 
        for i in range(k):
            v=rng.normal(size=(r,1))+1j*rng.normal(size=(r,1))
            if kind=='rot': v=np.zeros((r,1),complex); v[0]=np.cos(i*.8); v[-1]+=np.sin(i*.8) if r>1 else 0
            out.append(v*np.exp(1.0*rng.normal())*(2.0**(-.5*i) if kind!='random' else 1))
        return out
    return ts,fac(n),tw,fac(m)
def climb(p,steps,rng):
    best=ratio(p); sc=.3
    for it in range(steps):
        ts,S,tw,W=p[0].copy(),list(p[1]),p[2].copy(),list(p[3])
        side=rng.random()<.5; t,F=(ts,S) if side else (tw,W); k=rng.integers(len(t)); u=rng.random()
        if u<.25: t[k]=(t[k]+rng.normal()*sc*np.exp(-3*rng.random()*2)*.1)%1
        elif u<.6: F[k]=F[k]*np.exp(rng.normal()*sc*2)
        else: F[k]=F[k]+sc*np.linalg.norm(F[k])*(rng.normal(size=F[k].shape)+1j*rng.normal(size=F[k].shape))/2
        q=(ts,S,tw,W)
        if np.abs(ts[:,None]-tw[None,:]).min()<1e-7: continue
        v=ratio(q)
        if v>best: best,p=v,q
    return best,p
if __name__=='__main__':
    seed=int(sys.argv[1]); r=int(sys.argv[2]); n=int(sys.argv[3]); steps=int(sys.argv[4]); rng=np.random.default_rng(seed)
    res=[]
    for kind in ('random','lac','rot'):
        starts=max((rand(kind,n,n,r,rng) for _ in range(12)),key=ratio); b,p=climb(starts,steps,rng); N,A,a,b2=const(*p)
        res.append('%s: start %.3f -> %.3f (N=%.3g A2=%.3g T=%.3g T*=%.3g)'%(kind,ratio(starts),b,N,A,a,b2))
    print('r=%d n=%d seed=%d | '%(r,n,seed)+' | '.join(res),flush=True)
