# Own test of Lemma 1 of constructor_A3.md: Laplacian in u of I[Psi](u)=int_{S_u} Psi(y,v_u) dtheta on S^{n-1}, n=3,4,5, for a random polynomial y and Psi(t,xi)=e^{Mt} f(|xi|^2),
# f(s)=sqrt(1+s) and f(s)=1+s/2-sqrt(1+s); left side by finite differences along n-1 orthogonal great circles, right side by the formula (all terms).
import numpy as np, itertools
rng=np.random.default_rng(7)
def sphere_rule(d,N):                                       # quadrature on S^d in R^{d+1}
    if d==1: t=2*np.pi*np.arange(2*N)/(2*N); return np.c_[np.cos(t),np.sin(t)],np.full(2*N,np.pi/N)
    X,W=sphere_rule(d-1,N); a,w=np.polynomial.legendre.leggauss(N); a=np.pi/2*(a+1); w=w*np.pi/2*np.sin(a)**(d-1)
    return np.concatenate([np.c_[np.full(len(X),np.cos(s)),np.sin(s)*X] for s in a]),np.concatenate([W*c for c in w])
def perp(u):                                                # orthonormal basis of u^perp
    Q,_=np.linalg.qr(np.c_[u,rng.normal(size=(len(u),len(u)-1))]); return Q[:,1:]
class Pol:
    def __init__(s,n,deg=3,scale=.12): s.m=[a for a in itertools.product(range(deg+1),repeat=n) if 0<sum(a)<=deg]; s.c=scale*rng.normal(size=len(s.m)); s.n=n
    def mono(s,a,X): r=np.ones(len(X)); 
    def ev(s,X):
        n=s.n; pw=[np.stack([X[:,i]**k for k in range(5)]) for i in range(n)]
        def mon(a,co): return co*np.prod([pw[i][a[i]] for i in range(n)],axis=0)
        f=0; g=np.zeros((len(X),n)); H=np.zeros((len(X),n,n))
        for a,c in zip(s.m,s.c):
            f=f+mon(a,c)
            for i in range(n):
                if a[i]:
                    b=list(a); b[i]-=1; g[:,i]+=mon(b,c*a[i])
                    for j in range(n):
                        if b[j]: d=list(b); d[j]-=1; H[:,i,j]+=mon(d,c*a[i]*b[j])
        xg=(X*g).sum(1); P=np.eye(n)-X[:,:,None]*X[:,None,:]; return f,g-xg[:,None]*X,P@H@P-xg[:,None,None]*P
fs={'sqrt(1+s)':(lambda s:np.sqrt(1+s),lambda s:.5/np.sqrt(1+s),lambda s:-.25/(1+s)**1.5),'1+s/2-sqrt(1+s)':(lambda s:1+s/2-np.sqrt(1+s),lambda s:.5-.5/np.sqrt(1+s),lambda s:.25/(1+s)**1.5)}
for n,N in ((3,80),(4,40),(5,22)):
    M=n-2; Y,WY=sphere_rule(n-2,N); y=Pol(n); u=rng.normal(size=n); u/=np.linalg.norm(u); B=perp(u)
    for name,(f,f1,f2) in fs.items():
        def I(w,Bw): X=Y@Bw.T; t,v,_=y.ev(X); vu=v-np.outer(v@w,w); return (WY*np.exp(M*t)*f((vu**2).sum(1))).sum()
        h=2e-3; lap=0
        for i in range(n-1):
            vals=[]
            for k in (-2,-1,0,1,2):
                a=k*h; w=np.cos(a)*u+np.sin(a)*B[:,i]; Bw=B.copy(); Bw[:,i]=-np.sin(a)*u+np.cos(a)*B[:,i]; vals.append(I(w,Bw))
            lap+=(-vals[0]+16*vals[1]-30*vals[2]+16*vals[3]-vals[4])/(12*h*h)
        X=Y@B.T; t,v,H=y.ev(X); yn=v@u; vu=v-np.outer(yn,u); s=(vu**2).sum(1); e=np.exp(M*t); Hn=np.einsum('kij,j->ki',H,u); Hnn=Hn@u; Hn=Hn-np.outer(Hnn,u); P=np.eye(n)-X[:,:,None]*X[:,None,:]-np.outer(u,u)
        Psi_t=M*e*f(s); Psi_tt=M*M*e*f(s); txi=(2*M*e*f1(s))[:,None]*vu; xixi=2*(e*f1(s))[:,None,None]*P+4*(e*f2(s))[:,None,None]*vu[:,:,None]*vu[:,None,:]
        rhs=Psi_tt*yn**2+2*yn*(txi*Hn).sum(1)+np.einsum('ki,kij,kj->k',Hn,xixi,Hn)+yn**2*np.trace(xixi,axis1=1,axis2=2)+(Psi_t-(txi*vu).sum(1)-np.einsum('kij,kij->k',xixi,H))*Hnn
        r=(WY*rhs).sum(); print("n=%d f=%-16s Laplacian by differences %.9f, formula %.9f, difference %.1e"%(n,name,lap,r,lap-r))
