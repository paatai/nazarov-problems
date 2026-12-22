# Own tests for constructor_A3.md (evidence only): Lemma 2 (multipliers of R and of T_{-m}), Lemma 3 (convexity controls the 2x2 minors), Lemma 4 and Step 1 for rough convex bodies of revolution in R^4.
import numpy as np
from scipy.special import gamma, eval_gegenbauer, gammaln
# (a) lambda_k(s)=c_m prod_{j<k/2}(s/2-j)/Gamma((s+k+m+1)/2), c_m=2 pi^{m/2}; lambda_k(-1)=multiplier of R ; product lambda_k(-1) lambda_k(-m) independent of k
print("(a) Lemma 2:")
for m in range(2,8):
    cm=2*np.pi**(m/2); om=2*np.pi**(m/2)/gamma(m/2); lam=lambda k,s:cm*np.prod([s/2-j for j in range(k//2)])/gamma((s+k+m+1)/2) if (s+k+m+1)/2>0 or ((s+k+m+1)/2)%1 else 0.
    e1=max(abs(lam(k,-1.)-om*(eval_gegenbauer(k,(m-1)/2,0.)/eval_gegenbauer(k,(m-1)/2,1.)))/om for k in range(0,31,2)); pr=np.array([lam(k,-1.)*lam(k,-float(m)) for k in range(0,31,2)]); th=cm**2*gamma(.5)/(np.pi*gamma(m/2))
    print("   m=%d: |lambda_k(-1)-multiplier of R| <= %.1e;  lambda_k(-1)lambda_k(-m)/predicted in [%.12f, %.12f]"%(m,e1,pr.min()/th,pr.max()/th))
# (b) Lemma 3 for smooth norms p=(sum |<x,v_i>|^q)^{1/q} that approach a polytope as q grows
rng=np.random.default_rng(3)
def grid(n,N):
    if n==3: z,w=np.polynomial.legendre.leggauss(N); f=2*np.pi*(np.arange(2*N)+.5)/(2*N); Z,F=np.meshgrid(z,f,indexing='ij'); s=np.sqrt(1-Z**2); return np.stack([s*np.cos(F),s*np.sin(F),Z],-1).reshape(-1,3),(w[:,None]*np.ones(2*N)*np.pi/N).reshape(-1)
    X,W=grid(3,N//2); a,w=np.polynomial.legendre.leggauss(N); a=np.pi/2*(a+1); w=w*np.pi/2*np.sin(a)**2
    return np.concatenate([np.c_[np.sin(s)*X,np.full(len(X),np.cos(s))] for s in a]),np.concatenate([W*c for c in w])
print("(b) Lemma 3: [int X(1+|H|) + int X|H^H|]/int X ; and (4.1): int X rho tr q / int X <= m+5")
for n,Ns,k in ((3,500,18),(4,64,40)):
    V=rng.normal(size=(k,n)); V/=np.linalg.norm(V,axis=1)[:,None]
    for _ in range(300): d=V@V.T; F=(np.sign(d)*np.abs(d)**9)@V-V; V=V-.02*F; V/=np.linalg.norm(V,axis=1)[:,None]          # spread the directions
    X,W=grid(n,Ns)
    for q in (4,8,16,32,64):
        num=np.zeros(4)
        for c in range(0,len(X),20000):
            x=X[c:c+20000]; w=W[c:c+20000]; t=x@V.T; a=np.abs(t); mx=a.max(1)[:,None]; r=(a/mx)**(q-1)*np.sign(t); S=((a/mx)**q).sum(1); p=mx[:,0]*S**(1/q); G=(r@V)*(S**(1/q-1))[:,None]
            A=np.einsum('ij,jk,jl->ikl',(a/mx)**(q-2)/mx,V,V)*(q-1)*(S**(1/q-1))[:,None,None]-(q-1)*G[:,:,None]*G[:,None,:]/p[:,None,None]      # Hessian of the norm in R^n
            P=np.eye(n)-x[:,:,None]*x[:,None,:]; Q=P@A@P; gp=G-(G*x).sum(1)[:,None]*x; v=-gp/p[:,None]; XX=(v**2).sum(1); H=P+v[:,:,None]*v[:,None,:]-Q/p[:,None,None]
            nH=np.sqrt((H**2).sum((1,2))); mn=np.sqrt(np.maximum(((H**2).sum((1,2)))**2-np.einsum('kij,kjl,klm,kmi->k',H,H,H,H),0)/2); num+=[(w*XX).sum(),(w*XX*(1+nH)).sum(),(w*XX*mn).sum(),(w*XX*np.trace(Q,axis1=1,axis2=2)/p).sum()]
        print("   n=%d q=%2d: D=%.4f, first %.3f, minors %.3f, (4.1) %.3f <= %d"%(n,q,num[0]/W.sum(),num[1]/num[0],num[2]/num[0],num[3]/num[0],n+4))
# (c) Lemma 4 for rough bodies of revolution in R^4 (rotated regular polygon with 4J edges): int int e^{2y} theta(v_u) (C^{-1}w)(u), w=p smoothed at scale h/3 ; compare with kappa int X
print("(c) Lemma 4, n=4, rotated polygons: NL/int X against eps log(1/eps), eps=sup|y|")
def lamC(k):                                               # multiplier of the cosine transform on S^3, degree k: lambda_k(1)/2 (without the factor 1/Gamma)
    r=2*np.pi**1.5*gamma(1.)/gamma(2.5)/2
    for j in range(2,k+1,2): r*=(1-j+2)/(1+j+2)
    return r
for J in (6,12,24,48):
    h=np.pi/2/J; xg,wg=np.polynomial.legendre.leggauss(10); ph=np.concatenate([h*j+.5*h*(xg+1) for j in range(J)]); wp=np.tile(.5*h*wg,J); mid=np.repeat(h*(np.arange(J)+.5),10); rho=np.cos(h/2)/np.cos(ph-mid); XX=np.tan(ph-mid)**2; p=1/rho
    K=int(30/h)//2*2; ks=np.arange(0,K+1,2); U=np.sin(np.outer(ks+1,ph))/np.sin(ph); co=(U*(wp*2*np.sin(ph)**2*p)).sum(1)*2/np.pi; sm=np.exp(-(h/3)**2*ks*(ks+2)); 
    mult=np.zeros(len(ks)); r=lamC(0); mult[0]=r
    for i,k in enumerate(ks[1:],1): r*=(3-k)/(3+k); mult[i]=r
    bc=co*sm/mult; al=np.linspace(0,np.pi,1201); al=.5*(al[1:]+al[:-1]); da=np.pi/1200
    tt=np.linspace(0,1,20001); Phi_=np.arccos(tt); bt=np.zeros_like(tt)
    for k,c in zip(ks,bc): bt+=c*np.where(tt<1-1e-12,np.sin((k+1)*Phi_)/np.maximum(np.sin(Phi_),1e-9),k+1)
    s=XX[:,None]*np.sin(al)**2; th=1+s/2-np.sqrt(1+s); B=np.interp(np.abs(np.sin(ph)[:,None]*np.cos(al)),tt,bt); inn=2*np.pi*(th*B*np.sin(al)).sum(1)*da
    NL=2*4*np.pi*(wp*np.sin(ph)**2*rho**2*inn).sum(); IX=2*4*np.pi*(wp*np.sin(ph)**2*XX).sum(); eps=max(abs(np.log(rho)).max(),1e-9)/2
    print("   J=%2d: sup|y|=%.2e, NL/int X = %+.3e, ratio to eps log(1/eps): %+.3f"%(J,2*eps,NL/IX,NL/IX/(2*eps*np.log(1/(2*eps)))))
