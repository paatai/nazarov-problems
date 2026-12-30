# Curated by Paata Ivanisvili
# rank >= 2 optimum (lambda = 1): decomposition of Mt'' = max over H of [ 2 Var-term + slack + bound(H) ]; solve for the optimal H exactly
import numpy as np, sys
from mt import cube, Sem, Mt
def analyze(f,s,al,n,lam=1.,r=4,rng=np.random.default_rng(0),verbose=True):
    K=2**n; X,lev=cube(n); N=X @ np.diag(lev) @ X/K; mu=np.ones(K)/K; sem=Sem(N,mu); q=2/al
    m,G,e=Mt(f,s,al,sem,rng=rng,r=r); g=G*np.sqrt(K); U,sv,Vt=np.linalg.svd(g,full_matrices=False); rk=int((sv>1e-5*sv[0]).sum()); g=(U*sv)[:,:rk]; rho=(g*g).sum(1); y=(rho**(q/2)).mean(); g/=y**(1/q); rho=(g*g).sum(1); w=rho**(q/2-1); GG=w[:,None]*g; eh=g/np.sqrt(rho)[:,None]
    P=(X*np.exp(-s*lev)) @ X.T/K; T=P @ (f[:,None]*P); L=np.exp(m); v=T @ g/L; Ng=lam*N @ g; NG=lam*N @ GG; Nv=N @ v
    # unknown H (K x rk) : psi''(H) = 2|Nv+T(Ng-H)/L|^2 - 2<v,..>^2 - |T(Ng-H)/L|^2 + <Ng,NG> - 2<H,NG> - E w(|H|^2+(q-2)<eh,H>^2) + q (E w<g,H>)^2
    ip=lambda a,b:(a*b).sum()/K
    def psi(H):
        yz=T @ (Ng-H)/L; A=Nv+yz; return 2*ip(A,A)-2*ip(v,A)**2-ip(yz,yz)+ip(Ng,NG)-2*ip(H,NG)-(w*((H*H).sum(1)+(q-2)*((eh*H).sum(1))**2)).mean()+q*ip(GG,H)**2
    d=K*rk; B=np.eye(d).reshape(d,K,rk); c0=psi(np.zeros((K,rk))); lin=np.array([(psi(1e-3*b)-psi(-1e-3*b))/2e-3 for b in B]); Q=np.zeros((d,d)); di=np.array([psi(b)+psi(-b)-2*c0 for b in B])
    for i in range(d):
        for j in range(i): Q[i,j]=Q[j,i]=psi(B[i]+B[j])-psi(B[i])-psi(B[j])+c0
        Q[i,i]=di[i]
    ev,V=np.linalg.eigh(-Q); ok=ev>1e-9*ev.max(); co=V.T @ lin; H=(V[:,ok] @ (co[ok]/ev[ok])).reshape(K,rk); best=psi(H)
    up=(Ng*eh).sum(1); k=NG/w[:,None]; kp=(k*eh).sum(1); H0=((up-kp)/q)[:,None]*eh+.5*((Ng-k)-((up-kp)[:,None]*eh))
    def terms(H):
        yz=T @ (Ng-H)/L; A=Nv+yz; Z=Ng-H; return 2*ip(A,A)-2*ip(v,A)**2, (w*(Z*Z).sum(1)).mean()-ip(yz,yz), psi(H)
    t0=terms(H0); t1=terms(H)
    if verbose: print("rank",rk,"M %.4f cert %.1e | exact M'' %.6f | with H0: Var-term %.6f slack %.6f star %.6f sum %.6f | with optimal H: Var-term %.6f slack %.6f rest %.6f"%(m,e,best,t0[0],t0[1],t0[2]-t0[0]-t0[1],t0[2],t1[0],t1[1],t1[2]-t1[0]-t1[1]),"| unbounded lin part %.1e"%np.abs(co[~ok]).max() if (~ok).any() else "",flush=True)
    return best,t0
if __name__=="__main__":
    f=np.array([0.7895,-0.6465,0.8114,-1.0,-0.9207,0.7722,-0.6774,0.8653]); analyze(f,1.095,.144,3)
    rng=np.random.default_rng(3); X,_=cube(3); cnt=0
    while cnt<8:
        al=rng.choice([.1,.3,.5,.7]); s=np.exp(rng.uniform(-2,.7)); f=X[:,rng.integers(1,8)]*(1+rng.choice([.05,.2,.4])*rng.normal(size=8)); m,G,e=Mt(f,s,al,Sem(X @ np.diag([bin(a).count("1") for a in range(8)]) @ X/8,np.ones(8)/8),rng=rng); sv=np.linalg.svd(G)[1]
        if sv[1]>1e-2*sv[0] and e<1e-8: cnt+=1; print("al %.1f s %.3f"%(al,s),end=" "); analyze(f,s,al,3,rng=rng)
