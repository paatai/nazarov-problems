# Curated by Paata Ivanisvili
# n017 B4, B5: exact kernels (no approximation of k) on the blocks of Lemma 2 (B4, B5), all intervals of atoms, polynomials in the coordinate along the line of degree <= D.
# p=2 (B11, B12, B13 with m not an integer): best constants of the tests by eigenvalues, for one interval at a time (this is the full quadratic test for p=2).
# p!=2 (B10): lower bound of the norm by the function f of the text; upper bound of the quadratic tests through the vector constant sup_I |sum_I v|^2/sum_I |v|^2, and direct random search over families (R_i,q_i).
import numpy as np, sys
np.seterr(all='ignore'); rng=np.random.default_rng(4)
def polybasis(z,D,wt):          # orthonormal basis (rows weights sqrt(wt)) of polynomials of degree<=D on the points z
    c=(z.max()+z.min())/2; h=max((z.max()-z.min())/2,1e-300); V=np.vander((z-c)/h,min(D+1,len(z)))*np.sqrt(wt)[:,None]
    q,s,_=np.linalg.svd(V,full_matrices=False); return q[:,s>1e-12*s[0]]
def test2(M,z,wt,D):            # M: matrix from l2(input) to l2(output) (weights included); sup over intervals of |M restricted|^2 on 1_I q
    G=M.T @ M; best=0; K=len(z)
    for a in range(K):
        for b in range(a,K): I=np.arange(a,b+1); q=polybasis(z[I],D,wt[I]); best=max(best,np.linalg.eigvalsh(q.T @ G[np.ix_(I,I)] @ q)[-1])
    return best
def riesz(x,y,n): d=x[:,None]-y[None]; return d[...,0]/(d**2).sum(-1)**((n+1)/2)
print('B11, p=2, n=2: K, |T|^2, tests of T on 1_S q (deg<=0,2,4), tests of T* on 1_R, tests of T* on 1_R(a+b x1)')
for K in (4,8,16,24):
    N=3; j=np.arange(1,K+1.); y=np.stack([0*j,2**j],1); x=np.stack([2**-j,0*j],1); sg=4**(j*N)/K; w=4**j
    M=np.sqrt(w)[:,None]*riesz(x,y,2)*np.sqrt(sg)[None]
    print('  K=%2d  %8.3f   %.2f %.2f %.2f   %.2f   %.2f'%(K,np.linalg.norm(M,2)**2,*[test2(M,y[:,1],sg,D) for D in (0,2,4)],test2(M.T,x[:,0],w,0),test2(M.T,x[:,0],w,1)))
print('B13, p=2, zero of order m on S^1 (Omega = |sin t|^m near theta0): K, |T|^2, tests of T (deg<=0,2,5), tests of T* (deg<=0,2,5)')
def omega_kernel(x,y,m,n=2): d=x[:,None]-y[None]; r=np.sqrt((d**2).sum(-1)); return np.abs(d[...,1]/r)**m*r**-n
for m in (.5,1.5,2.5,1.,2.):
    for K in (6,12,18):
        i=np.arange(1,K+1.); u=2**(-i*m); h=2**(-i*(2+m)); y=np.stack([0*i,-2**-i],1); x=np.stack([2**i,0*i],1); sg=u**-2/K; w=h**-2
        M=np.sqrt(w)[:,None]*omega_kernel(x,y,m)*np.sqrt(sg)[None]
        print('  m=%.1f K=%2d  %8.3f   %.2f %.2f %.2f   %.2f %.2f %.2f'%(m,K,np.linalg.norm(M,2)**2,*[test2(M,y[:,1],sg,D) for D in (0,2,5)],*[test2(M.T,x[:,0],w,D) for D in (0,2,5)]))
print('B12, p=2, flat zero: |Omega| = exp(-1/t) : K, lambda from Lemma 3, |T|^2, tests of T (deg<=0,2,5), tests of T* (deg<=0,2,5)')
for K in (6,12,18):
    kap=2*K; f=lambda z:-1/np.arctan(z); fp=lambda z:1/(np.arctan(z)**2*(1+z*z))
    z0=.5
    while True:
        lam=fp(z0); zz=z0+np.linspace(0,kap/lam,400)
        if zz[-1]<.7 and np.all(f(zz)-f(z0)-lam*(zz-z0)>=-1): break
        z0*=.9
    i=np.arange(1,K+1.); y=np.stack([0*i,-i/lam],1); x=np.stack([1+0*i,z0+i/lam],1)
    d=x[:,None]-y[None]; r=np.sqrt((d**2).sum(-1)); k=np.exp(-1/np.arctan(d[...,1]/d[...,0])-f(z0))/r**2      # factor e^{f(z0)} removed (h_j=e^j)
    u=np.exp(i); h=np.exp(i); sg=u**-2/K; w=h**-2; M=np.sqrt(w)[:,None]*k*np.sqrt(sg)[None]
    print('  K=%2d z0=%.4f 1/lam=%.2e  %8.3f   %.2f %.2f %.2f   %.2f %.2f %.2f'%(K,z0,1/lam,np.linalg.norm(M,2)**2,*[test2(M,y[:,1],sg,D) for D in (0,2,5)],*[test2(M.T,x[:,1],w,D) for D in (0,2,5)]))
print('Saturation for large K (p=2): m=0.5, 1.5 (B13) and exp(-1/t) (B12): tests of T with deg<=2 and deg<=4')
for m in (.5,1.5):
    out=[]
    for K in (20,40,70):
        i=np.arange(1,K+1.); u=2**(-i*m); h=2**(-i*(2+m)); y=np.stack([0*i,-2**-i],1); x=np.stack([2**i,0*i],1); sg=u**-2/K; w=h**-2
        M=np.sqrt(w)[:,None]*omega_kernel(x,y,m)*np.sqrt(sg)[None]; out.append('K=%d: |T|^2=%.1f tests %.2f, %.2f'%(K,np.linalg.norm(M,2)**2,test2(M,y[:,1],sg,2),test2(M,y[:,1],sg,4)))
    print('  m=%.1f  '%m+';  '.join(out))
out=[]
for K in (20,40,70):          # limit case of (3.1): k = h_j u_i exactly
    i=np.arange(1,K+1.); M=np.ones((K,K))/np.sqrt(K); out.append('K=%d: |T|^2=%.1f tests %.2f, %.2f'%(K,np.linalg.norm(M,2)**2,test2(M,-i,np.exp(-2*i),2),test2(M,-i,np.exp(-2*i),4)))
print('  flat zero, limit  '+';  '.join(out))
print('B10, n=2, p=3: quadratic tests; ratio |(sum |T f_i|^2)^(1/2)|_p / |(sum |f_i|^2)^(1/2)|_p maximized over families f_i=1_{I_i} q_i (random starts, coordinate search), against the norm bound with f=2^{-k(p\'-1)}')
def fam_ratio(A,B,wj,sk,F,p): num=(wj*((A @ F)**2).sum(1)**(p/2)).sum()**(1/p); den=(sk*(F**2).sum(1)**(p/2)).sum()**(1/p); return num/den
p=3.; pp=p/(p-1); N=3
for K in (4,9,16):
    MM=int(np.ceil(K**(p/2))); k=np.arange(1,K+1.); j=np.arange(1,MM+1.); y=np.stack([2**-k,0*k],1); x=np.stack([0*j,2**j],1)
    ker=riesz(x,y,2); hj=2**(-j*N); sk=2**(k*pp)/K; A=ker*sk[None]/hj[:,None]; wj=np.ones(MM)       # output divided by h_j, w_j h_j^p = 1
    A2=(ker.T*(hj**-p)[None]*2**k[:,None]); s2=np.ones(K)/K; wjj=hj**-p                                     # T*: output divided by u_k=2^-k, sigma_k u_k^p' = 1/K
    f=2**(-k*(pp-1)); nb=fam_ratio(A,None,wj,sk,f[:,None],p)
    res=[]
    for D in (0,1,3):
        best=0
        for rep in range(40):
            L=rng.integers(1,2*K+1); fam=[]
            def newf():
                a,b=np.sort(rng.integers(0,K,2)); t=y[a:b+1,0]; q=np.polyval(rng.normal(size=D+1),(t-t.mean())/(np.ptp(t)+1e-300)) if D else np.ones(b-a+1); v=np.zeros(K); v[a:b+1]=q; nr=(sk*np.abs(v)**p).sum()**(1/p); return v/max(nr,1e-300)*np.exp(rng.normal())
            F=np.stack([newf() for _ in range(L)],1); r=fam_ratio(A,None,wj,sk,F,p)
            for it in range(400):
                G=F.copy(); c=rng.integers(L)
                if rng.random()<.5: G[:,c]*=np.exp(rng.normal())
                else: G[:,c]=newf()
                r1=fam_ratio(A,None,wj,sk,G,p)
                if r1>r: F,r=G,r1
            best=max(best,r)
        res.append(best)
    print('  K=%2d M=%3d: norm >= %.3f; quadratic tests of T, deg<=0,1,3: found max %.3f %.3f %.3f'%(K,MM,nb,*res))
