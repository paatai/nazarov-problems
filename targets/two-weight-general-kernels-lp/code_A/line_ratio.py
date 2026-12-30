# Curated by Paata Ivanisvili
# Sanity check of Theorem 2 (n=1, p=4, Hilbert kernel, k(x,x)=0) on atomic measures: hill climbing for
# rho = N / (T + T*), N = norm L^4(sigma)->L^4(w), T, T* = quadratic local tests (p=4 and p'=4/3).
# T and T* are computed from below (ascent in the coefficients), N from below (power method): rho is an estimate, not a bound.
import numpy as np, sys
p=4.0; pp=p/(p-1)
def setup(M):
    ii,jj=np.triu_indices(M); return ii,jj
def norm(K,s,w,rng,starts=3,it=60):
    best=0; m=len(s)
    for a in range(starts):
        f=rng.normal(size=m) if a else np.ones(m)
        for _ in range(it):
            f/= (np.sum(s*np.abs(f)**p))**(1/p)
            g=K @ (s*f); n=(np.sum(w*np.abs(g)**p))**(1/p); best=max(best,n)
            h=K.T @ (w*np.abs(g)**(p-2)*g); f=np.sign(h)*np.abs(h)**(1/(p-1))
            if not np.isfinite(f).all() or np.abs(f).max()==0: break
    return best
def quad(K,s,w,e,I,rng,it=60):
    # sup over x>=0 of ||(sum x_i 1_i |K(1_i s)|^2)^(1/2)||_{L^e(w)} / ||(sum x_i 1_i)^(1/2)||_{L^e(s)}
    A=I*np.abs((I*s) @ K.T)**2; q=e/2
    single=[(np.sum(w*A[i]**q)/max(np.sum(s*I[i]),1e-300))**(1/e) if np.sum(s*I[i])>0 else 0 for i in range(len(I))]
    best=max(single); x0=np.array(single)**2
    for a in range(3):
        x=(x0+1e-9)*(np.exp(rng.normal(size=len(I))*a)); step=0.7
        for _ in range(it):
            u=x @ A; d=x @ I; U=np.sum(w*u**q); Dn=np.sum(s*d**q)
            r=(U/Dn)**(1/e); best=max(best,r)
            gu=A @ (w*np.where(u>0,u,1)**(q-1)*(u>0))/U; gd=I @ (s*np.where(d>0,d,1)**(q-1)*(d>0))/Dn
            x=x*np.clip((gu/np.maximum(gd,1e-300)),1e-3,1e3)**step; x/=x.max()
    return best
def rho(z,ls,lw,rng):
    o=np.argsort(z); z=z[o]; s=np.exp(ls[o]); w=np.exp(lw[o]); M=len(z)
    d=z[:,None]-z[None,:]; K=np.where(d!=0,1/np.where(d!=0,d,1),0)
    ii,jj=np.triu_indices(M); I=((np.arange(M)[None,:]>=ii[:,None])&(np.arange(M)[None,:]<=jj[:,None])).astype(float)
    N=norm(K,s,w,rng); T=quad(K,s,w,p,I,rng); Ts=quad(K.T,w,s,pp,I,rng)
    return N/(T+Ts)
rng=np.random.default_rng(int(sys.argv[1])); steps=int(sys.argv[2])
for M in (4,6,8,12):
    top=0
    for r in range(3):
        z=np.sort(np.cumsum(np.exp(rng.normal(size=M)*2))); ls=rng.normal(size=M)*3; lw=rng.normal(size=M)*3; b=rho(z,ls,lw,rng)
        for t in range(steps):
            z2,l2,m2=z.copy(),ls.copy(),lw.copy(); i=rng.integers(M); c=rng.integers(3); h=1.5 if t<steps/2 else .3
            if c==0: g=np.diff(np.sort(z2),prepend=0); g[i]*=np.exp(h*rng.normal()); z2=np.cumsum(np.maximum(g,1e-12))
            elif c==1: l2[i]+=2*h*rng.normal()
            else: m2[i]+=2*h*rng.normal()
            v=rho(z2,l2,m2,rng)
            if v>b: b,z,ls,lw=v,z2,l2,m2
        top=max(top,b)
    print('atoms M=%2d   max rho = N/(T+T*) found: %.3f'%(M,top),flush=True)
