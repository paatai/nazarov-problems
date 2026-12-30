# Curated by Paata Ivanisvili
# Check of Theorem M8: frequencies D*m_j (any integers), D|I| >= 2.8, I=[0,1]: the L2(E)-kernel satisfies K(b,b) <= (4/|E|)^{2(n-1)}
# (this follows from |p(b)| <= (4/|E|)^{n-1} exp(mean over E of log|p|)); also the one-step inequality.
import numpy as np, sys
rng=np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 0)
def gram(lam,E):
    n=len(lam); G=np.zeros((n,n),complex); meas=sum(b-a for a,b in E)
    w=lam[:,None]-lam[None,:]
    for a,b in E:
        with np.errstate(all='ignore'):
            G+=np.where(w==0,b-a,(np.exp(1j*w*b)-np.exp(1j*w*a))/np.where(w==0,1,1j*w))
    return G/meas,meas
worst=-9; ws=-9
for tr in range(3000):
    n=int(rng.integers(2,6)); D=np.pi*rng.choice([.8913,.95,1,1.05,1.5,2,2.1,3,4.3]); m=np.sort(rng.choice(np.arange(0,int(rng.integers(n,3*n+1))),n,replace=False)); lam=D*m
    k=int(rng.integers(1,5)); pts=np.sort(rng.uniform(0,1,2*k)); E=[(pts[2*i],pts[2*i+1]) for i in range(k)]
    if rng.random()<.4: # periodic sets
        per=2*np.pi/D; h=rng.uniform(.02,.5)*per; c=rng.uniform(0,per); E=[(max(0,c+j*per-h/2),min(1,c+j*per+h/2)) for j in range(-1,8) if min(1,c+j*per+h/2)>max(0,c+j*per-h/2)]
    if sum(b-a for a,b in E)<.004: continue
    G,meas=gram(lam,E)
    if np.linalg.cond(G)>1e12: continue
    x=np.linspace(0,1,201); v=np.exp(1j*np.outer(lam,x)); K=np.real(np.einsum('ij,ij->j',v.conj(),np.linalg.solve(G,v)))
    worst=max(worst,np.log(K.max())/2/(n-1)-np.log(4/meas))
    # one step
    c=rng.normal(size=n)+1j*rng.normal(size=n)
    if rng.random()<.5: # many zeros near a point of E
        t=rng.uniform(*E[0]); M=np.array([np.exp(1j*lam*(t+rng.normal(0,.02))) for _ in range(n-1)]); c=np.linalg.svd(M)[2][-1].conj()
    b=rng.uniform(0,1); S=lam[-1]-lam[0]
    p=lambda y:np.exp(1j*np.outer(y,lam)) @ c
    q=[lambda y,e=e:np.exp(1j*np.outer(y,lam)) @ (c*1j*(lam-lam[e])) for e in (0,-1)]
    e=0 if abs(q[0](np.array([b]))[0])>=abs(q[1](np.array([b]))[0]) else 1
    assert abs(q[e](np.array([b]))[0])>=S/2*abs(p(np.array([b]))[0])*(1-1e-9)
    y=np.concatenate([np.linspace(a,bb,4001) for a,bb in E]); wt=np.concatenate([np.full(4001,(bb-a)/4001) for a,bb in E])
    lhs=(wt*np.log(np.abs(q[e](y))/np.abs(p(y)))).sum()/wt.sum()
    ws=max(ws,lhs-np.log(S/2)-np.log(4/meas))
print('max of (1/(n-1))log K^{1/2} - log(4/|E|):',worst,'  one step: lhs-rhs max',ws)
