# Curated by Paata Ivanisvili
# n017 B6, Theorem B15: sanity check of exponents and of the roles of u, 1/u on finite atomic pairs (positive kernels, one operator; then everything is explicit).
# For v>=0, |v|_{L^r(w)}=1, let f be the extremal of T: L^p(sigma)->L^2(vw); then u=f^{p-2}/|..|_r satisfies  int|Tg|^2 v dw <= lam int|g|^2 u dsigma for ALL g with the best possible lam,
# and max over v of lam = |T|^2_{L^p->L^p}. Checked: lam_max(u^{-1/2} T^* v T u^{-1/2}) = lam, and the maximum over v (fixed point v=|Tf|^{p-2}).
# Second part: block of Theorem B10 (k=h_j u_i): for every v,u admissible the affine test q=y1 alone gives C_2^2 >= K_2^{2/p} (here for v = optimal, u random and u optimal).
import numpy as np
rng=np.random.default_rng(1)
def ext(k,s,W,p,it=4000):       # maximize sum_j W_j (sum_i k_ji s_i f_i)^2 with sum s f^p = 1
    f=np.ones(k.shape[1])
    for _ in range(it):
        g=(k.T @ (W*(k @ (s*f)))); f=(f*g**(1/(p-1)))**.5; f/=(s @ f**p)**(1/p)
    return f,W @ (k @ (s*f))**2
for p in (2.5,3.,5.):
    r=p/(p-2); worst=0; wN=0
    for _ in range(6):
        n=6; x=rng.uniform(0,1,(n,2)); y=rng.uniform(0,1,(n,2))+[1.5,0]; k=np.abs(y[None,:,0]-x[:,None,0])/np.linalg.norm(x[:,None]-y[None],axis=2)**3; s=10**rng.uniform(-2,2,n); w=10**rng.uniform(-2,2,n)
        v=rng.uniform(0,1,n); v/=(w @ v**r)**(1/r); f,lam=ext(k,s,v*w,p); u=f**(p-2); u/=(s @ u**r)**(1/r)
        M=np.sqrt(v*w)[:,None]*k*np.sqrt(s)[None]/np.sqrt(u)[None]; worst=max(worst,abs(np.linalg.norm(M,2)**2/lam-1))
        for _ in range(300): v=(k @ (s*f))**(p-2); v/=(w @ v**r)**(1/r); f,lam=ext(k,s,v*w,p,60)
        N=(w @ (k @ (s*f))**p)**(1/p); best=0
        for _ in range(4000): g=np.abs(rng.normal(size=n))*10**rng.normal(size=n); g/=(s @ g**p)**(1/p); best=max(best,(w @ (k @ (s*g))**p)**(1/p))
        wN=max(wN,abs(lam/N**2-1)); assert best<=N*(1+1e-9)
    print('p=%.1f: max relative error of  lam_max = best L^2 constant for (sigma/u, v w): %.1e;  of  max_v lam = |T|^2: %.1e'%(p,worst,wN))
p=3.; r=p/(p-2); pp=p/(p-1)
for K in (4,16,64):
    K2=int(np.ceil(K**(p/2))); ui=2.**-np.arange(1,min(K,40)+1); K_=len(ui); hj=np.ones(K2); s=ui**-pp/K_; w=hj**-p; K2p=K2**(2/p)
    v=np.ones(K2)/(w.sum())**(1/r)
    def t2(u): return (hj**2*v*w).sum()*(s*ui**2/u).sum()     # test with q=y1 (q=u_i): |T^{sigma/u}q|^2_{L2(vw)} / |q|^2_{L2(sigma/u)}
    uo=ui**(2-pp); uo/=(s @ uo**r)**(1/r); rnd=[]
    for _ in range(3000): u=np.exp(rng.normal(size=K_)*rng.uniform(0,6)); u/=(s @ u**r)**(1/r); rnd.append(t2(u))
    print('B10 block, p=3, K=%d: affine test: with the optimal u %.3f, minimum over 3000 random u %.3f, K_2^{2/p}=%.3f'%(K_,t2(uo),min(rnd),K2p))
