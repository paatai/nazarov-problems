# Curated by Paata Ivanisvili
# SC Theorem 2 / Corollary 3 on finite product spaces: Lambda(t)=||P_t M_f P_t||: log-convexity, slope<=-d, lower bound by k, Lambda(t)<=||f||_q for q>=coth t (cube), final inequalities
import numpy as np, itertools
rng=np.random.default_rng(1)
def space(ns,probs):                       # product of small spaces; orthonormal basis of each factor, first vector = 1
    B=np.ones((1,1)); lev=np.zeros(1,int); pi=np.ones(1); coords=[]
    for m,pr in zip(ns,probs):
        W=np.diag(np.sqrt(pr)); M=rng.normal(size=(m,m)); M[:,0]=1; Q,_=np.linalg.qr(W @ M); Q=Q*np.sign(Q[0,0]*1.) ; b=np.linalg.inv(W) @ Q; b[:,0]=1
        B=np.kron(B,b); lev=(lev[:,None]+np.r_[0,np.ones(m-1,int)][None]).ravel(); pi=np.kron(pi,pr)
    return B,lev,pi                        # columns of B: orthonormal in L2(pi), lev=|A|
def test(B,lev,pi,f,p,d,cube):
    f=f/(pi @ np.abs(f)**p)**(1/p); R=np.sign(f)*np.abs(f)**(p/2); c=B.T @ (pi*R); k=(lev*c*c).sum()
    M=B.T @ ((pi*f)[:,None]*B); L=lambda t:np.linalg.norm(np.exp(-t*lev)[:,None]*M*np.exp(-t*lev),2)
    ts=np.concatenate([[0],np.geomspace(1e-4,3,60)]); v=np.log([L(t) for t in ts]); sl=np.diff(v)/np.diff(ts)
    conv=np.diff(sl).min(); worst=(sl+d).max(); low=min(np.exp(v)-(1-.5711*2*np.sqrt(2*ts*k)*3)); sup=np.log(np.abs(f).max())
    hyp=min(np.log((pi @ np.abs(f)**(1/np.tanh(t)))**np.tanh(t))-x for t,x in zip(ts[1:],v[1:]) if 1/np.tanh(t)<700) if cube else 0
    t0=max((t for t,x in zip(ts,v) if x>=np.log(.5)),default=0)
    return k,conv,worst,low,hyp,(k*np.log(2*np.abs(f).max()))/d
print("columns: min of second slope differences (>=0), max(slope+d) (<=0), min(Lambda-lower bound) (>=0), min(log||f||_{coth t}-log Lambda) (>=0), min k log(2 flat)/d")
for name,ns,pr,cube in (("cube n=6",[2]*6,[[.5,.5]]*6,True),("cube n=8",[2]*8,[[.5,.5]]*8,True),("3-point^4 random weights",[3]*4,[rng.dirichlet([1,1,1]) for _ in range(4)],False),("biased cube n=6, prob .05",[2]*6,[[.05,.95]]*6,False)):
    B,lev,pi=space(ns,pr); n=len(ns)
    for d in (1,2,n//2,n-1):
        res=[]
        for trial in range(12):
            p=[2.,3.,6.,20.,100.][trial%5]; g=rng.normal(size=len(pi)) if trial%3 else np.sign(rng.normal(size=len(pi)))*rng.exponential(size=len(pi))**3
            c=B.T @ (pi*g); c[lev<d]=0; f=B @ c; res.append(test(B,lev,pi,f,p,d,cube))
        r=np.array(res); print(f"{name} d={d}: {r[:,1].min():.1e} {r[:,2].max():.1e} {r[:,3].min():.3f} {r[:,4].min():.3f} {r[:,5].min():.3f};  min k/min(p,d) over the random f: {min(x[0]/min([2.,3.,6.,20.,100.][i%5],d) for i,x in enumerate(res)):.3f}",flush=True)
