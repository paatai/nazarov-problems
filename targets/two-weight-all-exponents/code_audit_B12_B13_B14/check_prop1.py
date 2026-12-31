# Curated by Paata Ivanisvili
# n017 B13, Proposition 1, search for a counterexample. Binary tree with L levels, 2^L leaves, M=1, A_P = left half, B_P = right half (then T0 has the entries kappa_P |X_i-Y_j|^m for i<j, P the smallest common interval).
# X_i, Y_j ARBITRARY real numbers, kappa_P >= 0, sigma_j, w_i > 0 arbitrary. Ratio = (norm of T0 from L^p(sigma) to L^p(w)) / (best constant in (t1),(t2),(t1*),(t2*)); tests over all dyadic Q and c in {values in Q, midpoints of
# neighbouring values, infinity}. The norm of a nonnegative matrix by the nonlinear power iteration (converges to the global maximum). Hill climbing from several random starts. Printed: largest ratio for each L, p, m.
import numpy as np, sys, time
rng=np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 1); FULL=not (len(sys.argv)>3 and sys.argv[3]=='control')   # control: only (t1),(t1*), without the tests (t2),(t2*)
def common(L):
    n=2**L; i,j=np.meshgrid(np.arange(n),np.arange(n),indexing='ij'); lev=np.zeros((n,n),int); idx=np.zeros((n,n),int)
    for l in range(L):
        s=(i>>(L-l))==(j>>(L-l)); lev[s]=l; idx[s]=(2**l-1+(i>>(L-l)))[s]
    return idx, i<j
def norm(B,p,it=60):
    q=p/(p-1); f=np.ones(B.shape[1])
    for _ in range(it):
        g=B @ f; h=B.T @ g**(p-1); s=h.max()
        if s<=0: return 0.
        f=(h/s)**(q-1)
    return ((B @ f)**p).sum()**(1/p)/(f**p).sum()**(1/p)
def tests(K,Y,s,w,p,m,L):          # sup over Q, c of |T(1_Q|Y-c|^(m(q-1)))|_{L^p(w)}/|..|_{L^p(s)}
    q=p/(p-1); n=len(Y); b=0; F=[]
    for l in range(L+1):
        z=n>>l
        for a in range(0,n,z):
            v=np.unique(Y[a:a+z]); 
            if len(v)>24: v=v[np.linspace(0,len(v)-1,24).astype(int)]
            c=np.concatenate([v,(v[1:]+v[:-1])/2,[np.inf]]) if FULL else np.array([np.inf])
            G=np.zeros((len(c),n)); G[:-1,a:a+z]=abs(Y[None,a:a+z]-c[:-1,None])**(m*(q-1)); G[-1,a:a+z]=1; F.append(G)
    F=np.concatenate(F); d=(F**p) @ s; g=d>0; F=F[g]; N=((F*s[None]) @ K.T)**p @ w; return (N/d[g]).max()**(1/p)
def ratio(u,L,p,m,idx,up):
    n=2**L; k=np.exp(u[:n-1]); X=u[n:2*n]; Y=u[2*n:3*n]; s=np.exp(u[3*n:4*n]); w=np.exp(u[4*n:5*n]); q=p/(p-1)
    K=np.where(up,k[np.where(up,idx,0)],0)*abs(X[:,None]-Y[None])**m
    N=norm(w[:,None]**(1/p)*K*s[None]**(1/q),p); t=max(tests(K,Y,s,w,p,m,L),tests(K.T,X,w,s,q,m,L)); return N/t if t>0 else 0
T0=time.time(); lim=float(sys.argv[2]) if len(sys.argv)>2 else 200.
cases=[(p,m,L) for L in (2,3,4,5) for p,m in ((2.,1.),(1.5,1.),(3.,2.),(1.2,1.))]
for p,m,L in cases:
    n=2**L; idx,up=common(L); best=0; t0=time.time(); ev=0; share=lim*{2:.05,3:.12,4:.28,5:.55}[L]/4
    while time.time()-t0<share:
        u=rng.normal(size=5*n)*rng.choice([.5,1.5,3.]); r=ratio(u,L,p,m,idx,up); st=1.; t1=time.time(); fail=0
        while time.time()-t0<share and time.time()-t1<share/2.5 and fail<400:
            v=u.copy(); j=rng.integers(0,5*n,rng.integers(1,max(2,n//2)+1)); v[j]+=rng.normal(size=len(j))*st; rr=ratio(v,L,p,m,idx,up); ev+=1
            if rr>r: u,r=v,rr; st=min(st*1.3,4); fail=0
            else: st=max(st*.97,.02); fail+=1
        best=max(best,r)
    print('p=%.1f m=%.0f levels L=%d (%2d+%2d points): largest norm/tests found %.3f  (%d evaluations)'%(p,m,L,n,n,best,ev),flush=True)
print('time %.0f s'%(time.time()-T0))
