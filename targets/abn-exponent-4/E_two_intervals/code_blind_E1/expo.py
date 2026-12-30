# Curated by Paata Ivanisvili
# numerics: exponent A(S,Sigma) from high precision eigenvalues; Martin function data
import numpy as np, flint, sys, time
from flint import arb, arb_mat, ctx, acb, acb_mat
from numpy.polynomial.legendre import leggauss
def gl(n,prec):
    ctx.prec=prec
    X=[];W=[]
    for k in range(n):
        x,w=arb.legendre_p_root(n,k,weight=True)
        X.append(x.mid());W.append(w.mid())
    return X,W
_cache={}
def nodes(n,prec):
    if (n,prec) not in _cache: _cache[(n,prec)]=gl(n,prec)
    return _cache[(n,prec)]
def delta(S,Sig,t,n,prec):
    """smallest eigenvalue of I-K on L^2(S), K kernel of indicator of t*Sig. S,Sig list of (a,b). Symmetrised real form if Sig symmetric else complex"""
    ctx.prec=prec
    X,W=nodes(n,prec)
    pts=[];wts=[]
    for a,b in S:
        a=arb(a);b=arb(b)
        for x,w in zip(X,W):
            pts.append((a+b)/2+(b-a)/2*x); wts.append((w*(b-a)/2).sqrt())
    m=len(pts); pi=arb.pi()
    M=acb_mat(m,m)
    # phases
    ends=[]
    for al,be in Sig: ends.append((arb(al)*t,arb(be)*t))
    ex=[]
    for (al,be) in ends:
        ex.append(([ (acb(0,2*pi*al*x)).exp() for x in pts],[ (acb(0,2*pi*be*x)).exp() for x in pts]))
    tot=sum([(be-al) for al,be in ends],arb(0))
    for i in range(m):
        for j in range(m):
            if i==j: M[i,j]=1-wts[i]*wts[i]*tot
            else:
                s=acb(0)
                for ea,eb in ex:
                    s+= eb[i]*eb[j].conjugate()-ea[i]*ea[j].conjugate()
                M[i,j]=-(wts[i]*wts[j]*s/(acb(0,2*pi)*(pts[i]-pts[j])))
    # inverse iteration
    M=M.mid() if hasattr(M,'mid') else M
    v=acb_mat(m,1,[acb(1+0.3*np.sin(3*i),0.1*np.cos(5*i)) for i in range(m)])
    inv=M.inv()
    try: inv=inv.mid()
    except Exception: pass
    lam=None
    for it in range(12):
        u=inv*v
        nu=sum((u[i,0].real*u[i,0].real+u[i,0].imag*u[i,0].imag for i in range(m)),arb(0)).sqrt().mid()
        nv=sum((v[i,0].real*v[i,0].real+v[i,0].imag*v[i,0].imag for i in range(m)),arb(0)).sqrt().mid()
        lam=nv/nu
        v=acb_mat(m,1,[acb((u[i,0].real/nu).mid(),(u[i,0].imag/nu).mid()) for i in range(m)])
    return lam, v, pts, wts
def martin(G):
    """u_G: returns heights (max on each component), and function u on G (numpy)"""
    G=sorted(G); n=len(G); e=np.array([x for ab in G for x in ab],float)
    N=400; th=(np.arange(N)+.5)*np.pi/N
    A=np.zeros((n,n));rhs=np.zeros(n)
    def R(x,i): # sqrt of |prod| without the factors of component i
        p=np.ones_like(x)
        for k,(a,b) in enumerate(G):
            if k!=i: p=p*np.sqrt(np.abs((x-a)*(x-b)))*(1)
        return p
    for i,(a,b) in enumerate(G):
        x=(a+b)/2+(b-a)/2*np.cos(th)
        sg=1
        for k in range(n):
            A[i,k]=np.mean(x**k/R(x,i))
        rhs[i]=-np.mean(x**n/R(x,i))
    c=np.linalg.solve(A,rhs); P=np.r_[c,1.0]
    heights=[];xs=[]
    for i,(a,b) in enumerate(G):
        # u(x)=| int_a^x P/sqrt |
        M=4000; ph=(np.arange(M)+.5)*np.pi/M; x=(a+b)/2-(b-a)/2*np.cos(ph)
        val=np.polyval(P[::-1],x)/R(x,i)*(np.pi/M)
        u=np.abs(np.cumsum(val)); k=np.argmax(u); heights.append(u[k]); xs.append(x[k])
    return heights,xs,P
if __name__=="__main__":
    print(martin([(-1,1)]),martin([(-1,-.1),(.1,1)]))
    t0=time.time()
    for t in (4,8,12):
        d,_,_,_=delta([(-.5,.5)],[(-.5,.5)],t,40+4*t,400+40*t); d=float(d.log().mid()) if hasattr(d.log(),'mid') else float(d.log())
        print(t,-d/(2*np.pi*t),time.time()-t0)
