# Curated by Paata Ivanisvili
# n017 B7: local tests on finite planar measures without common points.  (b) Corollary B17(b): kernel 1/(z_x-z_y)^2 (Beurling-Ahlfors, non-degenerate): rho = |T|^2/max(local tests on 1_R).
# (c) Theorem B18: one Riesz transform: rho = |T|^2/max(local tests on 1_R(alpha+beta x1), A_P^2).  Finite family of squares (so rho is overestimated); hill climbing over the masses makes rho large.
import numpy as np, sys
rng=np.random.default_rng(3)
def cloud(K,mode):
    P=np.zeros((K,2)); sel=[rng.choice(4,2,replace=False) for _ in range(8)]
    for j in range(8):
        c=rng.choice(sel[j],K) if mode=='cantor' else rng.integers(0,4,K); P[:,0]+=2.**-(j+1)*(c%2); P[:,1]+=2.**-(j+1)*(c//2)
    P+=rng.uniform(0,2.**-8,(K,2))
    if mode=='slab': P[:,0]=.5+1e-2*P[:,0]
    return P
def squares(P,Q,m):
    A=np.concatenate([P,Q]); S=[((.5,.5),1.1)]
    for _ in range(m):
        i,j=rng.integers(0,len(A),2)
        if i==j: continue
        l=np.abs(A[i]-A[j]).max()*(1+1e-9)*rng.choice([1.,1.,1.5]); lo=np.maximum(A[i],A[j])-l; hi=np.minimum(A[i],A[j]); o=lo+(hi-lo)*rng.choice([0,1,rng.random()],2); S.append((o+l/2,l))
    return np.array([s[0] for s in S]),np.array([s[1] for s in S])
def gen(a,b,c,p,q,r):
    m=q/p; var=np.maximum(r-q*m,0); ok=var>1e-12*(abs(r)+1e-300); v=np.where(ok,var,1); A=a/p; C=np.where(ok,(c-2*m*b+m*m*a)/v,0); D=np.where(ok,(b-m*a)/np.sqrt(p*v),0); return (A+C)/2+np.sqrt(((A-C)/2)**2+D*D)
for kind in ('beurling','riesz'):
    for mode in ('uniform','cantor','slab'):
        for K in (20,40):
            best=(0,0)
            for rep in range(2):
                P=cloud(K,mode); Q=cloud(K,mode); c,l=squares(P,Q,900); IP=np.all(abs(P[:,None]-c[None])<=l[None,:,None]/2,-1).astype(float); IQ=np.all(abs(Q[:,None]-c[None])<=l[None,:,None]/2,-1).astype(float); g=(IP.sum(0)>0)&(IQ.sum(0)>0); IP,IQ,c,l=IP[:,g],IQ[:,g],c[g],l[g]
                d=P[:,None]-Q[None]; r=np.sqrt((d**2).sum(-1)); k=(1/(d[...,0]+1j*d[...,1])**2) if kind=='beurling' else d[...,0]/r**3
                x1,y1=P[:,0]-.5,Q[:,0]-.5
                def rho(w,s):
                    N2=np.linalg.norm(np.sqrt(w)[:,None]*k*np.sqrt(s)[None],2)**2
                    def T(k,w,s,IP,IQ,y):
                        u0=(k @ (s[:,None]*IQ))*IP; p=s @ IQ; a=w @ (abs(u0)**2)
                        if kind=='beurling': return (a/p).max()
                        u1=(k @ ((s*y)[:,None]*IQ))*IP; return gen(a,w @ (u0*u1),w @ (u1*u1),p,(s*y) @ IQ,(s*y*y) @ IQ).max()
                    t=max(T(k,w,s,IP,IQ,y1),T(k.T,s,w,IQ,IP,x1))
                    if kind=='riesz':
                        d2=d[...,0]**2; eQ=(l[None]+np.sqrt(((Q[:,None]-c[None])**2).sum(-1)))**-6.; eP=(l[None]+np.sqrt(((P[:,None]-c[None])**2).sum(-1)))**-6.; t=max(t,((w[:,None]*IP)*(d2 @ (s[:,None]*eQ))).sum(0).max(),((s[:,None]*IQ)*(d2.T @ (w[:,None]*eP))).sum(0).max())
                    return N2/t
                w=np.sort(r,1)[:,0]**2; s=np.sort(r,0)[0]**2; r0=v=rho(w,s)
                for it in range(700 if K==20 else 400):
                    h=1.2 if it%2 else .4; w1=w*np.exp(h*rng.normal(size=K)*(rng.random(K)<.3)); s1=s*np.exp(h*rng.normal(size=K)*(rng.random(K)<.3)); v1=rho(w1,s1)
                    if v1>v: w,s,v=w1,s1,v1
                if v>best[1]: best=(r0,v)
            print('%-9s %-8s K=%2d: rho %.2f -> %.2f'%(kind,mode,K,*best),flush=True)
