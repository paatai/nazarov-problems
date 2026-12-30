# Curated by Paata Ivanisvili
# independent check of Propositions 1 and 2 (own tree quadrature), Gauss space, n = 1 or 2
import numpy as np, itertools, sys
from numpy.polynomial.hermite_e import hermegauss
from math import factorial, sqrt, exp, log
rng=np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 1)

def grid(N,n):
    x,w=hermegauss(N); w=w/w.sum()
    pts=np.array(list(itertools.product(x,repeat=n))); ww=np.array([np.prod(c) for c in itertools.product(w,repeat=n)])
    return pts,ww
def He(k,x):
    if k<0: return np.zeros_like(x)
    a=np.ones_like(x); 
    if k==0: return a
    b=x.copy()
    for j in range(1,k): a,b=b,x*b-j*a
    return b
class Poly:   # vector valued Hermite sum: dict multiindex -> vector (d,)
    def __init__(s,c,n): s.c=c; s.n=n
    def ev(s,X,der=()):   # X shape (...,n); der = list of indices of derivatives
        out=0
        for k,v in s.c.items():
            k=list(k); f=1.0
            for i in der:
                f*=k[i]; k[i]-=1
                if f==0: break
            if f==0: continue
            t=np.ones(X.shape[:-1])
            for i in range(s.n): t=t*He(k[i],X[...,i])
            out=out+f*t[...,None]*np.asarray(v)
        if np.isscalar(out): out=np.zeros(X.shape[:-1]+(len(next(iter(s.c.values()))),))
        return out
    def heat(s,t): return Poly({k:np.asarray(v)*exp(-t*sum(k)) for k,v in s.c.items()},s.n)
def project(fun,D,n,N):   # Hermite expansion of a polynomial of degree <= D
    X,w=grid(N,n); val=fun(X); c={}
    for k in itertools.product(range(D+1),repeat=n):
        if sum(k)>D: continue
        h=np.ones(len(X)); nn=1
        for i in range(n): h=h*He(k[i],X[:,i]); nn*=factorial(k[i])
        c[k]=np.array([np.sum(w*h*val)/nn])
    return Poly(c,n)

def setup(f,n,D,t,T,Nq=16):
    u=f.heat(t)
    sq=project(lambda X:(u.ev(X)**2).sum(-1),2*D,n,Nq).heat(T)
    gr=project(lambda X:sum((u.ev(X,(i,))**2).sum(-1) for i in range(n)),2*D,n,Nq).heat(T)
    he=project(lambda X:sum((u.ev(X,(i,j))**2).sum(-1) for i in range(n) for j in range(n))+sum((u.ev(X,(i,))**2).sum(-1) for i in range(n)),2*D,n,Nq).heat(T)
    return sq,gr,he

def run(f,n,D,m,r,rho,L,t1,T1,s,N,full=True):
    Z,w=grid(N,n); Q=len(w); a=r-1
    R=[rho[j]*s for j in range(m+1)]
    e=[exp(-R[j]) for j in range(m+1)]; 
    E=[1.0]*(m+1)
    for j in range(1,m+1): E[j]=exp(-R[j])
    sig=[sqrt(1-x*x) if x<1 else 0. for x in E]
    # K_0 = P_{T}|u|^2 with T = T1+L s ; R_0-move is inside: g'=(1+L)Lg-2G
    g,G,N2=setup(f,n,D,t1+s,T1+L*s)
    # tree of points: X[m] shape (Q,n), X[j-1]=e_j X_j + sig_j Z
    X=[None]*(m+1); X[m]=Z.copy()
    for j in range(m,0,-1): X[j-1]=E[j]*X[j][...,None,:]+sig[j]*Z
    def cavg(A,wgt,tail=0):  # average over the last tree axis (tail extra axes)
        ax=A.ndim-1-tail; W=wgt.reshape(wgt.shape+(1,)*tail); return (A*W).sum(axis=ax)
    K=[None]*(m+1); dK=[None]*(m+1); hK=[None]*(m+1)
    K[0]=g.ev(X[0])[...,0]
    if full:
        dK[0]=np.stack([g.ev(X[0],(i,))[...,0] for i in range(n)],-1)
        hK[0]=np.stack([np.stack([g.ev(X[0],(i,j))[...,0] for i in range(n)],-1) for j in range(n)],-1)
    for j in range(1,m+1):
        K[j]=(K[j-1]**r*w).sum(-1)
        if full:
            b=dK[j-1]/K[j-1][...,None]; Lam=hK[j-1]/K[j-1][...,None,None]-b[...,:,None]*b[...,None,:]
            Kr=K[j-1]**r
            dK[j]=E[j]*((Kr*w)[...,None]*r*b).sum(-2)
            hK[j]=E[j]**2*((Kr*w)[...,None,None]*(r*Lam+r*r*b[...,:,None]*b[...,None,:])).sum(-3)
    F=(K[m]**r*w).sum()
    if not full: return log(F)
    b=[dK[j]/K[j][...,None] for j in range(m+1)]
    Lam=[hK[j]/K[j][...,None,None]-b[j][...,:,None]*b[j][...,None,:] for j in range(m+1)]
    lap=[np.trace(Lam[j],axis1=-2,axis2=-1)-(X[j]*b[j]).sum(-1) for j in range(m+1)]
    nu=[lap[j]+(b[j]**2).sum(-1) for j in range(m+1)]
    eil=lambda i,l: np.prod([E[k] for k in range(min(i,l)+1,max(i,l)+1)]) if i!=l else 1.0
    # helper: lift function of (X_l..X_m) to the tree of level j<=l
    def lift(A,l,j,tail=0):
        for _ in range(l-j): A=np.expand_dims(A,A.ndim-tail)
        return A
    # conditional probabilities: X_{j-1} given G_j
    cond=[None]*(m+1)
    for j in range(1,m+1): cond[j]=K[j-1]**r*w/K[j][...,None]
    top=K[m]**r*w/F
    def mean(A,j):
        for l in range(j+1,m+1): A=(A*cond[l]).sum(-1)
        return (A*top).sum()
    # note for level j average: successive conditional expectations
    def cexp(A,j): return (A*cond[j]).sum(-1)     # E[A|G_j], A on level j-1 tree
    th=G.ev(X[0])[...,0]/K[0]; N2g=N2.ev(X[0])[...,0]/K[0]
    kap=[None]*(m+1); kap[0]=rho[0]*nu[0]-2*th
    for j in range(1,m+1): kap[j]=rho[j]*nu[j]+r*cexp(kap[j-1],j)
    chi=[None]*(m+1)
    for j in range(m+1):
        S=0
        for i in range(j,m+1): S=S+a*lift(lap[i],i,j)
        for i in range(j,m+1):
            for l in range(j,m+1):
                S=S+a*a*eil(i,l)*(lift(b[i],i,j,1)*lift(b[l],l,j,1)).sum(-1)
        chi[j]=S*np.ones(K[j].shape)
    q=[r**(m+1-j) for j in range(m+2)]
    eta=[nu[j]-chi[j] for j in range(m+1)]; Y=[r*nu[j]-eta[j] for j in range(m+1)]
    Gj=[None]*(m+1); dl=[0]*(m+1); Gj[0]=rho[0]*eta[0]
    for j in range(1,m+1): dl[j]=cexp(Gj[j-1],j); Gj[j]=rho[j]*eta[j]+dl[j]
    Yt=[r*kap[j]-Gj[j] for j in range(m+1)]
    Rj=[rho[j]**2*eta[j]*Y[j]+2*rho[j]*dl[j]*Y[j]+a*dl[j]**2 for j in range(m+1)]
    val=mean(Yt[m]**2,m)-mean(Yt[m],m)**2
    for j in range(m):
        v=cexp(Yt[j]**2,j+1)-cexp(Yt[j],j+1)**2; val+=q[j+1]*mean(v,j+1)
    SR=sum(q[j+1]*mean(Rj[j]*np.ones(K[j].shape),j) for j in range(m+1))
    last=4*q[0]*mean(N2g-th**2,0)
    # Proposition 2: right side
    s_=[sum(rho[:j+1]) for j in range(m+1)]; omh=[0.0]*(m+2); om=[0.0]*(m+1)
    for j in range(m+1):
        om[j]=(1-a)*rho[j]+omh[j]; omh[j+1]=om[j]/r-a*s_[j]
    # linear forms in (w_0..w_m): vectors of coefficients
    def vec(cw,cphi,j):
        v=np.zeros(m+1); v[j]=cw; v[j+1:]=cphi*a; return v
    ip={}
    for i in range(m+1):
        for l in range(i,m+1):
            B1=eil(i,l)*mean((b[i]*lift(b[l],l,i,1)).sum(-1),i)
            B2=eil(i,l)**2*mean((Lam[i]*lift(Lam[l],l,i,2)).sum((-1,-2)),i)
            ip[(i,l)]=ip[(l,i)]=(B1,B2)
    def bil(v1,v2,k): return sum(v1[i]*v2[l]*ip[(i,l)][k] for i in range(m+1) for l in range(m+1) if v1[i]!=0 and v2[l]!=0)
    P2=0
    for j in range(m+1):
        sm=s_[j-1] if j>0 else 0.0
        psi=vec(1-a,-1,j); Ph=vec(omh[j],-sm,j); tw=vec(2*a,1,j)
        for k in (0,1):
            P2+=q[j+1]*(bil(rho[j]**2*psi+2*rho[j]*Ph,tw,k)+a*bil(Ph,Ph,k))
    for i in range(m+1):
        for l in range(i+1,m+1):
            M=lift(Lam[i+1],i+1,i+1,2)-r*E[i+1]**2*(Lam[i]*cond[i+1][...,None,None]).sum(-3)
            P2+=q[i+1]*a*(om[i]/r)**2*eil(i+1,l)**2*mean((lift(Lam[l],l,i+1,2)*M).sum((-1,-2)),i+1)
    xx=[(ip[(i,i)][0],ip[(i,i)][1]) for i in range(m+1)]
    d1=r*mean(kap[m],m); d1b=sum(q[j]*rho[j]*mean(nu[j],j) for j in range(m+1))-2*q[0]*mean(th,0)
    return dict(logF=log(F),second=val+SR+last,SR=SR,P2=P2,last=last,first=d1,first2=d1b,theta=mean(th,0),
                xx=xx,x01=ip[(0,1)] if m>=1 else None,l3=float(np.min(N2g+th/(exp(2*(T1+L*s))-1)-th**2)))
def fd(fun,s,h=0.012):
    c2=np.array([1/90,-3/20,3/2,-49/18,3/2,-3/20,1/90]); c1=np.array([-1/60,3/20,-3/4,0,3/4,-3/20,1/60])
    v=np.array([fun(s+k*h) for k in range(-3,4)]); return (c1 @ v)/h,(c2 @ v)/h**2
if __name__=="__main__":
    tests=[(1,1,1.7,60,0.3),(1,2,1.6,48,0.25),(1,2,1.9,48,0.4),(2,1,1.75,22,0.3)]
    for (n,m,r,N,s) in tests:
        D=4 if n==1 else 3; dmin=1
        c={k:rng.normal(size=2)/sqrt(np.prod([factorial(i) for i in k])) for k in itertools.product(range(D+1),repeat=n) if dmin<=sum(k)<=D}
        f=Poly(c,n); L=0.7; lam=1.3; rho=[(1+L)*lam**j for j in range(m+1)]
        a=run(f,n,D,m,r,rho,L,0.1,0.5,s,N)
        d1,d2=fd(lambda x:run(f,n,D,m,r,rho,L,0.1,0.5,x,N,False),s)
        print(f"n={n} m={m} r={r}: (logF)'' fd {d2:.9f} formula {a['second']:.9f} | (logF)' fd {d1:.9f} {a['first']:.9f} {a['first2']:.9f} | sum q R_j {a['SR']:.9f} Prop2 {a['P2']:.9f} | min Lemma3 {a['l3']:.3e}")
