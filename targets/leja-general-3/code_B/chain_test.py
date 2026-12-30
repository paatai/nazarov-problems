# Curated by Paata Ivanisvili
# Test of Lemma 1 and of the chain inequality (Theorem 2) of constructor_B6.md: maximal isolated clusters, stopped planar Brownian motion (walk on spheres; far away: exact exterior Poisson kernel).
import numpy as np
rng=np.random.default_rng(11)
def clusters(E,X):
    n=len(E); D=np.abs(E[:,None]-E[None,:]); dX=np.abs(E-X); lab=np.arange(n); comps={i:[i] for i in range(n)}; best={i:None for i in range(n)}
    def info(S):
        S=np.array(S); o=np.ones(n,bool); o[S]=False; dist=dX[S].min(); 
        if o.any(): dist=min(dist,D[np.ix_(S,np.where(o)[0])].min())
        return D[np.ix_(S,S)].max(),dist
    for i in range(n): best[i]=([i],info([i])[1]/20)
    iu=np.triu_indices(n,1); 
    for k in np.argsort(D[iu]):
        a,b=lab[iu[0][k]],lab[iu[1][k]]
        if a==b: continue
        S=comps[a]+comps[b]; lab[lab==b]=a; comps[a]=S; del comps[b]; dm,ds=info(S)
        if dm<=ds/400:
            for i in S: best[i]=(S,ds/20)
    out=[];seen=set()
    for i in range(n):
        if i not in seen: S,d=best[i]; out.append((max(S),d)); seen.update(S)
    return np.array([o[0] for o in out]),np.array([o[1] for o in out])
def ext_poisson(w,c,rho):   # hitting point of |z-c|=rho from outside
    r=abs(w-c)/rho; u=rng.random(); th=2*np.arctan((r-1)/(r+1)*np.tan(np.pi*(u-0.5))); return c+rho*(w-c)/abs(w-c)*np.exp(1j*th)
def int_poisson(w,c,rho):
    r=abs(w-c)/rho
    if r<1e-14: return c+rho*np.exp(2j*np.pi*rng.random())
    u=rng.random(); th=2*np.arctan((1-r)/(1+r)*np.tan(np.pi*(u-0.5))); return c+rho*(w-c)/abs(w-c)*np.exp(1j*th)
def land(Y,d,X,R0):
    w=X
    while True:
        while True:
            q=np.abs(w-Y)-d; k=int(np.argmin(q))
            if q[k]<1e-6*d[k]: break
            if abs(w-X)>4*R0: w=ext_poisson(w,X,2*R0); continue
            w=w+q[k]*np.exp(2j*np.pi*rng.random())
        w=Y[k]+d[k]*(w-Y[k])/abs(w-Y[k]); v=int_poisson(w,Y[k],4*d[k]); p=(1-1/16)/abs(1-np.conj((w-Y[k])/(4*d[k]))*((v-Y[k])/(4*d[k])))**2
        if rng.random()<0.6/p: return k
        w=v
def lemma_test(n,rep):
    E=np.concatenate([rng.normal(size=n//2)+1j*rng.normal(size=n//2),0.3+0.01*(rng.normal(size=n-n//2)+1j*rng.normal(size=n-n//2))]); X=0.1+0.2j; idx,d=clusters(E,X); Y=E[idx]; cnt=np.zeros(len(Y))
    for _ in range(rep): cnt[land(Y,d,X,np.abs(E-X).max()+1)]+=1
    P=cnt/rep; A=np.log(np.abs(Y[:,None]-E[None,:])+1e-300); 
    lhs=np.array([sum(P[k]*A[k,x] for k in range(len(Y)) if idx[k]!=x) for x in range(n)]); rhs=np.log(np.abs(X-E))
    for k in range(len(Y)): rhs[idx[k]]+=P[k]*(2.42-np.log(4*d[k]))
    return len(Y),(lhs-rhs).max(),(lhs-rhs).min()
if __name__=="__main__":
    print('Lemma 1(i): max over x of (left - right), statistical error about 0.02:',[tuple(np.round(lemma_test(n,4000),3)) for n in (10,20,40)],flush=True)
    from tails import koch,fill,leja
    for nm,z in (('circle',np.exp(2j*np.pi*(np.arange(20000)+.3)/20000)/2),('Koch',fill(koch(5),1e-3)/1.2)):
        z=np.unique(z)
        for tau in (1.0,0.3):
            N=160; idx=leja(z,N+1,tau,rng); x=z[idx]; L=np.log(np.abs(x[:N,None]-x[None,:N])+np.eye(N)); M=np.array([0.0]+[0]*N); acc=np.zeros(len(z))
            for k in range(1,N+1): acc=acc+np.log(np.maximum(np.abs(z-x[k-1]),1e-300)); M[k]=acc.max()
            res=[]
            for j in (0,40,80,120):
                Phi=M[N]-M[j]-L[j,j+1:].sum(); tot=[]; jumps=[]
                for _ in range(60):
                    b=j; s=0; c=0
                    while b<N:
                        E=x[b+1:N+1]; ci,d=clusters(E,x[b]); k=land(E[ci],d,x[b],1.5); a=b+1+ci[k]; s+=-np.log(tau)+2.5+(max(0,np.log(abs(x[a]-x[b])/(4*d[k]))) if a<N else 0); b=a; c+=1
                    tot.append(s); jumps.append(c)
                res.append('j=%d: Phi=%.2f <= %.1f (mean number of jumps %.1f)'%(j,Phi,np.mean(tot),np.mean(jumps)))
            print(nm,'tau=%.1f N=%d: '%(tau,N),'; '.join(res),flush=True)
