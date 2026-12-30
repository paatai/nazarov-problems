# Curated by Paata Ivanisvili
# Library: interpolatory quotients R_k for q in H_Lambda with m real zeros T; h_k(x) = (x-t_k)R_k(x); (UB) and the pointwise sum.
import numpy as np, flint
from flint import acb, acb_mat, arb, fmpq
I_=acb(0,1)
def setprec(b): flint.ctx.prec=b
def hk(lam,T,X,top=True,full=False):
    """lam: m+1 floats, T: m floats, X: floats (not in T). Returns array h[len(X),m] complex, and q'/q at X (complex)."""
    lam=[arb(repr(float(a))) for a in sorted(lam)]; T=[arb(repr(float(t))) for t in T]; X=[arb(repr(float(x))) for x in X]
    m=len(T); J=m if top else 0; idx=[j for j in range(m+1) if j!=J]
    def ex(l,x): return (I_*acb(l*x)).exp()
    ET=acb_mat([[ex(lam[j],t) for j in idx] for t in T]); B=ET.inv()             # B[j,k]: coefficients of ell_k in H_{Lambda-lambda}
    vJ=acb_mat([[ex(lam[J],t)] for t in T]); cc=B*vJ                               # q = e^{i lam_J x} - sum cc_j e^{i lam_j x}
    qpT=[I_*lam[J]*ex(lam[J],t) - sum((cc[a,0]*I_*lam[idx[a]]*ET[i,a] for a in range(m)),acb(0)) for i,t in enumerate(T)]
    EX=acb_mat([[ex(lam[j],x) for j in idx] for x in X]); L=EX*B
    out=np.zeros((len(X),m),complex); lq=np.zeros(len(X),complex); lab=np.zeros(len(X))
    for a,x in enumerate(X):
        q=ex(lam[J],x)-sum((EX[a,b]*cc[b,0] for b in range(m)),acb(0)); qp=I_*lam[J]*ex(lam[J],x)-sum((EX[a,b]*cc[b,0]*I_*lam[idx[b]] for b in range(m)),acb(0))
        qi=1/q; lq[a]=complex(qp*qi); lab[a]=float(abs(q).log())
        for k in range(m): out[a,k]=complex(L[a,k]*qpT[k]*qi*(x-T[k]))
    return (out,lq,lab) if full else (out,lq)
def eq(E,N=48):
    """equilibrium measure of a finite union of intervals: nodes, weights, capacity"""
    E=[(float(a),float(b)) for a,b in E]; K=len(E); mid=[(E[i][1],E[i+1][0]) for i in range(K-1)]
    th=(np.arange(N)+.5)*np.pi/N; g=np.cos(th)
    def prod_other(x,skip):
        p=np.ones_like(x)
        for i,(a,b) in enumerate(E):
            if i in skip: continue
            p*=np.abs((x-a)*(x-b))
        return np.sqrt(p)
    # monic polynomial P of degree K-1 : gap integrals vanish
    if K>1:
        A=np.zeros((K-1,K-1)); r=np.zeros(K-1)
        for i,(a,b) in enumerate(mid):
            x=(a+b)/2+(b-a)/2*g; # in the gap sqrt|(x-b_i)(x-a_{i+1})| is removed by the substitution
            w=np.ones_like(x)
            for j,(c,d) in enumerate(E):
                f1=np.abs(x-c) if j!=i+1 else 1.; f2=np.abs(x-d) if j!=i else 1.
                w*=1/np.sqrt(f1*f2)
            for k in range(K-1): A[i,k]=np.mean(w*x**k)
            r[i]=-np.mean(w*x**(K-1))
        c=np.linalg.solve(A,r); P=lambda x: x**(K-1)+sum(c[k]*x**k for k in range(K-1))
    else: P=lambda x: np.ones_like(x)
    X=[];W=[]
    for i,(a,b) in enumerate(E):
        x=(a+b)/2+(b-a)/2*g; W.append(np.abs(P(x))/prod_other(x,{i})/N); X.append(x)
    X=np.concatenate(X); W=np.concatenate(W); W/=W.sum()
    # capacity: potential at the point: int log|x0-t|dw for x0 = left end (exact up to quadrature): use far point expansion instead: g(z)=log|z|-log cap+o(1): cap from potential at an interior node with singularity subtraction
    (a,b)=E[0]; x0=a
    U=0.
    for i,(a,b) in enumerate(E):
        sel=slice(i*N,(i+1)*N); 
        if i==0:
            # near x0: subtract arcsine law of the component
            m0=W[sel].sum(); dens=W[sel]; U+=np.sum((dens-dens[-1])*np.log(np.abs(X[sel]-x0)))+dens[-1]*N*np.log((b-a)/4)
        else: U+=np.sum(W[sel]*np.log(np.abs(X[sel]-x0)))
    return X,W,np.exp(U)
def ub(lam,T,E,top=True,N=48,jig=0.):
    X,W,cap=eq(E,N); h,lq=hk(lam,T,X,top); m=len(T); S=max(lam)-min(lam); leb=sum(b-a for a,b in E)
    G=np.exp(W @ np.log(np.abs(h))); R=np.sqrt(m*m+S*S/4)
    return G.sum()/(4*cap/leb)/R, np.abs(h).sum(1).max()/R, cap
if __name__=="__main__":
    X,W,c=eq([(0,1)]); print("cap [0,1]:",c, "mean",W @ X)
    X,W,c=eq([(-1,-.5),(.5,1)],80); print("cap two symmetric:",c,"exact",np.sqrt((1-.25)/4))
    setprec(1200)
    m=10; s=2.; lam=[s*j-s*m/2 for j in range(m+1)]; T=np.linspace(.05,.95,m)
    h,lq=hk(lam,T,[.013,.77],True); y=np.array([[.013-t for t in T],[.77-t for t in T]]); print("progression check:",np.max(np.abs(np.abs(h)-np.abs(s*y/2/np.sin(s*y/2)))))
    print("ub",ub(lam,T,[(0,1)]))
