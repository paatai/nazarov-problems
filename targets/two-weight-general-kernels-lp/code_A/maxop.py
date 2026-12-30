# Curated by Paata Ivanisvili
# Test of (M1): norm on L^r(sigma) of sup_Q P_Q (directional) and of the scalar version, D=2, V=(1,q), chain S_j={x_j,..,x_N}.
# p=4: e=p'=4/3, r=(p/2)'=2.  Hill climbing over log sigma and q; lower bounds for the norm are found by power iteration.
import numpy as np, sys
e=4/3
def lewis(V,s,it=60):
    H=(V*s[:,None]).T @ V+1e-300*np.eye(V.shape[1])
    for _ in range(it):
        try: K=np.linalg.solve(H,V.T).T
        except np.linalg.LinAlgError: return None
        F2=np.maximum(np.einsum('ij,ij->i',K,V),1e-300)
        H=(V*(s*F2**((e-2)/2))[:,None]).T @ V
    K=np.linalg.solve(H,V.T).T
    return np.maximum(np.einsum('ij,ij->i',K,V),1e-300)**.5, K @ V.T
def ops(q,s,scalar):
    N=len(s); rows=[[] for _ in range(N)]
    V=np.stack([np.ones(N),q],1)
    for j in range(N-1):
        r=lewis(V[j:],s[j:])
        if r is None or not np.all(np.isfinite(r[0])): return None
        F,k=r
        P=(F[:,None]**(2-e))*(F[None,:]**(2*e-2))/2 if scalar else F[:,None]**(-e)*k**2*F[None,:]**(2*e-4)
        M=np.sqrt(s[j:])[:,None]*P*np.sqrt(s[j:])[None,:]
        for i in range(N-j): 
            row=np.zeros(N); row[j:]=M[i]; rows[j+i].append(row)
    return [np.array(R) if R else np.zeros((1,N)) for R in rows]
def norm(q,s,scalar=False,starts=2,rng=None):
    R=ops(q,s,scalar)
    if R is None: return 0
    N=len(s); best=0
    for st in range(starts):
        u=np.ones(N) if st==0 else np.abs(rng.normal(size=N))
        u/=np.linalg.norm(u)
        for _ in range(25):
            L=np.array([r[np.argmax(r @ u)] for r in R]); v=L @ u; b=np.linalg.norm(v)
            w=L.T @ v; w/=np.linalg.norm(w)+1e-300
            best=max(best,b); u=w
    return best
def climb(N,scalar,steps,rng):
    ls=rng.normal(size=N)*3; q=rng.normal(size=N)*10**rng.uniform(-2,2,N)
    b=norm(q,np.exp(ls),scalar,2,rng); h=1.0
    for t in range(steps):
        i=rng.integers(N); l2=ls.copy(); q2=q.copy()
        if rng.random()<.5: l2[i]+=h*rng.normal()*2
        elif rng.random()<.5: q2[i]*=np.exp(h*rng.normal())*rng.choice([1,1,1,-1])
        else: q2=q-q[i]*rng.choice([1,.5])
        c=norm(q2,np.exp(l2),scalar,1,rng)
        if c>b: b,ls,q=c,l2,q2
    return b
rng=np.random.default_rng(1)
# explicit chain: constants live on the last point, q lives on x_j with |q|^e sigma=2^-j
for N in (6,12,24,40):
    j=np.arange(N); s=4.0**(-j)*1e-3; q=(2.0**(-j)/s)**(1/e); s=np.append(s,1.0); q=np.append(q,0.0)
    print('explicit chain N=%d  directional %.3f   scalar %.3f'%(N,norm(q,s,False,2,rng),norm(q,s,True,2,rng)))
for N in (4,8,12):
    for scalar in (False,True):
        print('climb N=%d'%N,'scalar     ' if scalar else 'directional','%.3f'%max(climb(N,scalar,500,rng) for _ in range(3)),flush=True)
