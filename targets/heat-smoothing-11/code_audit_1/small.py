# Curated by Paata Ivanisvili
import numpy as np, time
from scipy.optimize import minimize
from scipy.linalg import eigh, expm
from numpy.polynomial.hermite_e import hermegauss
rng=np.random.default_rng(1)
def chain(q,M,down=lambda j:1.):
    R=np.zeros((M+1,M+1))
    for j in range(M): R[j,j+1]=q; R[j+1,j]=down(j+1)
    N=np.diag(R.sum(1))-R; lp=np.zeros(M+1)
    for j in range(M): lp[j+1]=lp[j]+np.log(q/down(j+1))
    return R,N,np.exp(lp)
# (1) T6 Section 2: triangle rule in the top band
for q,M in ((1.3,60),(4.,14),(20.,10),(32.,9)):
    R,N,pi=chain(q,M); d=np.sqrt(pi); B=d[:,None]*N/d[None,:]; w,U=np.linalg.eigh((B+B.T)/2); F=U/d[:,None]; D=4*np.sqrt(q); T=[i for i in range(M+1) if w[i]>D]; bad=0; low=9e9
    for a in T:
        for b in T:
            c=F.T @ (pi*F[:,a]*F[:,b]); c/=np.abs(c).max()
            for j in range(M+1):
                if abs(c[j])>1e-9 and not (abs(w[a]-w[b])-1e-9<=w[j]<=w[a]+w[b]+1e-9): bad+=1
            if a!=b and abs(c[0])>1e-9: bad+=1
    print("triangle rule q=%g M=%d: %d levels in the band, violations %d, gap-gamma %.3g, tau-top %.3g, spread %.3g < gap %.3g"%(q,M,len(T),bad,w[1]-(q**.5-1)**2,(q**.5+1)**2-w[-1],w[-1]-w[T[0]],w[1]))
# (2) Gamma_2 >= kappa Gamma
def curv(R,N):
    n=len(N); L=-N; out=[]
    G=[np.zeros((n,n)) for _ in range(n)]
    for x in range(n):
        for y in range(n):
            v=np.zeros(n); v[y]+=1; v[x]-=1; G[x]+=.5*R[x,y]*np.outer(v,v)
    for x in range(n):
        g2=.5*sum(L[x,y]*G[y] for y in range(n))-.5*(G[x] @ L+L.T @ G[x]); w,V=np.linalg.eigh(G[x]); k=w>1e-12; Z=V[:,~k]; P=V[:,k]/np.sqrt(w[k])
        e=np.linalg.eigvalsh(g2)[0]; a=Z.T @ g2 @ Z; b=P.T @ g2 @ Z; S=P.T @ g2 @ P-b @ np.linalg.pinv(a,rcond=1e-10) @ b.T; out.append((e,np.linalg.eigvalsh(S)[0]))
    return min(o[0] for o in out),min(o[1] for o in out)
for q in (1.2,2.,9.): print("curvature, constant drift q=%g: min eigenvalue of Gamma_2 %.2e, best kappa %.2e"%((q,)+curv(*chain(q,9)[:2])))
for dl in (.02,.1): print("down-rates 1+%.2f(j-1), q=2: min eig %.2e, best kappa %.3f"%((dl,)+curv(*chain(2.,9,lambda j:1+dl*(j-1))[:2])))
# (3) Theorem 6, n=1, complex f of degree <= 8; (4) (S_C) on the cube
x,wt=hermegauss(120); wt=wt/wt.sum(); H=[np.ones_like(x),x]
for k in range(1,10): H.append((x*H[k]-np.sqrt(k)*H[k-1])/np.sqrt(k+1))
def sup(Bas,mu,lev,p,cx,ts,st=12):
    m=len(lev); best=(0,)
    def val(z,t):
        c=z[:m]+(1j*z[m:] if cx else 0); f=c @ Bas; g=(c*np.exp(-t*lev)) @ Bas; Nf=(c*lev) @ Bas; s=(mu*np.abs(f)**p).sum(); I=(mu*np.abs(f)**(p-2)*(np.conj(f)*Nf).real).sum()/s
        return -np.log(s/(mu*np.abs(g)**p).sum())/p/(t*I+1e-9)
    for t in ts:
        for _ in range(st):
            o=minimize(val,rng.normal(size=m*(1+cx))*np.exp(-rng.uniform(0,.6)*np.tile(lev,1+cx)),args=(t,),method='L-BFGS-B',options=dict(maxiter=150)); best=max(best,(-o.fun,t))
    return best
B=np.array(H[:9]); lev=np.arange(9.)
for p in (3.,4.,6.):
    print("Theorem 6, p=%g: max of log(||f||/||P_t f||)/(t I_p): real %.3f (t=%g), complex %.3f (t=%g); bound %g"%((p,)+sup(B,wt,lev,p,0,(.02,.2,1.,4.))+sup(B,wt,lev,p,1,(.02,.2,1.,4.),6)+(p,)),flush=True)
for n in (1,2,3,4,5):
    W=np.ones((1,1)); 
    for _ in range(n): W=np.kron(W,[[1,1],[1,-1]])
    l=np.array([bin(i).count('1') for i in range(2**n)],float); r=sup(W,np.full(2**n,2.**-n),l,4.,0,(.05,.5,2.,5.),14 if n<5 else 8); print("(S_C) cube n=%d, p=4: max %.3f at t=%g   (text 1.000 1.000 1.133 1.133 1.178)"%((n,)+r),flush=True)
# (5) 8.2 for positive functions on random reversible chains
w=9
for _ in range(3000):
    n=rng.integers(2,7); pi=np.exp(rng.normal(size=n)*2); S=np.exp(rng.normal(size=(n,n))*2)*(rng.random((n,n))<.7); S=S+S.T; np.fill_diagonal(S,0); R=S/pi[:,None]; N=np.diag(R.sum(1))-R; p=rng.uniform(2,9); F=np.exp(rng.normal(size=n)*rng.uniform(.1,3)); t=10.**rng.uniform(-3,1)
    Ph=F**(p/2); E=(pi*Ph*(N @ Ph)).sum()/(pi*F**p).sum(); I=(pi*F**(p-1)*(N @ F)).sum()/(pi*F**p).sum(); PF=np.maximum(expm(-t*N) @ F,1e-300)
    w=min(w,np.log((pi*PF**p).sum()/(pi*F**p).sum())/p+t*E,(p*p/4/(p-1)*I-E)/(E+1e-12))
print("8.2: smallest slack over 3000 random chains %.2e (>= 0 claimed)"%w)
