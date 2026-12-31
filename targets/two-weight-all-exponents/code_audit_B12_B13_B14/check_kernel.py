# Curated by Paata Ivanisvili
# n017 B13, Theorem B24, n=2, search for a counterexample with the true kernels: "abs" |x1-y1||x-y|^-3 (zeros of order 1 at +-e2), "one" Omega=1-cos(angle to e1) (one-sided zero of order 2 at e1; at -e1 no zero),
# "dif" order 1 at e2 and order 3 at -e2: Omega=|cos t| for sin t>0, |cos t|^3 for sin t<0. N+N point masses, positions and masses by hill climbing (positions on all scales: multiplicative steps).
# Tests of (0.1),(0.2) over the squares spanned by pairs of points (3 positions each), c in {values in R, midpoints, infinity}. Printed: largest ratio norm/(best test constant over THESE squares) = upper bound for the true ratio.
import numpy as np, sys, time
rng=np.random.default_rng(5)
def om(c,s,typ):
    if typ=='abs': return abs(c)
    if typ=='one': return 1-c
    return np.where(s>0,abs(c),abs(c)**3)
def kern(x,y,typ):
    z=x[:,None]-y[None]; r=np.sqrt((z**2).sum(2)); g=r>0; r1=np.where(g,r,1); return np.where(g,om(z[:,:,0]/r1,z[:,:,1]/r1,typ)/r1**2,0)
data={'abs':[(0,1.)],'one':[(1,2.)],'dif':[(0,1.),(0,3.)]}          # coordinate of pi_i, order m_i
def norm(B,p,it=80):
    q=p/(p-1); f=np.ones(B.shape[1])
    for _ in range(it):
        g=B @ f; h=B.T @ g**(p-1); s=h.max()
        if s<=0: return 0.
        f=(h/s)**(q-1)
    return ((B @ f)**p).sum()**(1/p)/(f**p).sum()**(1/p)
def squares(P,y):
    i,j=np.triu_indices(len(P),1); d=P[j]-P[i]; s=abs(d).max(1); k=abs(d).argmax(1); lo=np.minimum(P[i],P[j]); hi=np.maximum(P[i],P[j]); out=[np.ones((1,len(y)),bool)]
    for t in (0,.5,1):
        a=lo.copy(); o=1-k; r=np.arange(len(i)); a[r,o]=hi[r,o]-s+t*(lo[r,o]-hi[r,o]+s); e=1e-12*s[:,None,None]
        out.append(((y[None]>=a[:,None]-e)&(y[None]<=a[:,None]+s[:,None,None]+e)).all(2))
    S=np.unique(np.concatenate(out),axis=0); return S[S.any(1)]
def test(K,S,Y,s,w,p,ms):
    q=p/(p-1); F=[S.astype(float)]
    for co,m in ms:
        v=np.unique(Y[:,co]); c=np.concatenate([v,(v[1:]+v[:-1])/2]); G=(S[:,None,:]*abs(Y[None,None,:,co]-c[None,:,None])**(m*(q-1))).reshape(-1,len(Y)); F.append(G)
    F=np.concatenate(F); d=(F**p) @ s; g=d>1e-280; F=F[g]; return ((((F*s[None]) @ K.T)**p @ w)/d[g]).max()**(1/p)
def ratio(u,N,p,typ):
    q=p/(p-1); x=u[:2*N].reshape(N,2); y=u[2*N:4*N].reshape(N,2); w=np.exp(u[4*N:5*N]); s=np.exp(u[5*N:]); K=kern(x,y,typ); P=np.concatenate([x,y])
    n=norm(w[:,None]**(1/p)*K*s[None]**(1/q),p); t=max(test(K,squares(P,y),y,s,w,p,data[typ]),test(K.T,squares(P,x),x,w,s,q,data[typ])); return n/t if t>0 and np.isfinite(n/t) else 0
if __name__=='__main__':
    lim=float(sys.argv[1]) if len(sys.argv)>1 else 200.
    for N,sh in ((3,.12),(6,.3),(10,.58)):
        for typ,p in (('abs',2.),('abs',1.5),('one',1.5),('dif',3.)):
            t0=time.time(); best=0; ev=0; T=lim*sh/4
            while time.time()-t0<T:
                u=np.concatenate([rng.normal(size=4*N)*np.exp(rng.normal(size=4*N)*rng.choice([.5,2.])),rng.normal(size=2*N)*2]); r=ratio(u,N,p,typ); st=1.; t1=time.time(); fail=0
                while time.time()-t0<T and time.time()-t1<T/2 and fail<300:
                    v=u.copy(); j=rng.integers(0,6*N,rng.integers(1,N+1))
                    for a in j: v[a]=v[a]+rng.normal()*st if a>=4*N else (v[a]*np.exp(rng.normal()*st) if rng.random()<.5 else (v[2*rng.integers(0,2*N)+a%2]+rng.normal()*np.exp(-6*rng.random())*(rng.random()<.7)))
                    rr=ratio(v,N,p,typ); ev+=1
                    if rr>r: u,r=v,rr; st=min(st*1.3,3); fail=0
                    else: st=max(st*.97,.03); fail+=1
                best=max(best,r)
            print('kernel %s p=%.1f: %2d+%2d points, largest norm/tests %.3f (%d evaluations)'%(typ,p,N,N,best,ev),flush=True)
