# Curated by Paata Ivanisvili
# sheet, remark (b): R_1, R_2 with 40 digits (Nystroem, Gauss-Legendre on every component)
from mpmath import mp,mpf,matrix,cos,sin,pi,sqrt,polyroots
import mpmath as m, time
mp.dps=40
def glm(n):
    import numpy as np
    x0,_=np.polynomial.legendre.leggauss(n); X=[];W=[]
    for a in x0:
        x=mpf(a)
        for _ in range(4):
            p0,p1=mpf(1),x
            for k in range(2,n+1): p0,p1=p1,((2*k-1)*x*p1-(k-1)*p0)/k
            d=n*(x*p1-p0)/(x*x-1); x-=p1/d
        p0,p1=mpf(1),x
        for k in range(2,n+1): p0,p1=p1,((2*k-1)*x*p1-(k-1)*p0)/k
        d=n*(x*p1-p0)/(x*x-1); X.append(x); W.append(2/((1-x*x)*d*d))
    return X,W
def nodes(S,n):
    X,W=glm(n); t=[];w=[]
    for a,b in S:
        t+=[(a+b)/2+(b-a)/2*x for x in X]; w+=[(b-a)/2*y for y in W]
    return t,w
def boole_dm(S,p):
    be=sum(b-a for a,b in S)/2   # m = be (A+B)/(A-B); derivative at an end point
    A=m.mpf(1);B=m.mpf(1)
    L=[a for a,b in S];Rr=[b for a,b in S]
    def val(x):
        A=B=mpf(1)
        for l in L:A*=x-l
        for r in Rr:B*=x-r
        return be*(A+B)/(A-B)
    return m.diff(val,p)
def R(E,S,n):
    t,w=nodes(E,n); y,v=nodes(S,n); Nn=len(t); Ny=len(y)
    # A_{jk}=sqrt(v_j w_k) e(-y_j t_k); work with real 2x form through K=A* A (hermitian, complex)
    A=matrix(Ny,Nn)
    for j in range(Ny):
        for k in range(Nn): A[j,k]=m.expjpi(-2*y[j]*t[k])*sqrt(v[j]*w[k])
    K=A.H*A
    # power iteration with shift: top eigenvalue 1-delta, second one much smaller
    x=matrix([mpf(1)+mpf(k)/1000 for k in range(Nn)])
    # inverse iteration for (1-K)
    M=m.eye(Nn)-K; 
    for it in range(6):
        x=m.lu_solve(M,x); x=x/m.norm(x)
    d=(x.H*(M*x))[0]; d=m.re(d)
    F=lambda xi:sum(x[k]*sqrt(w[k])*m.expjpi(-2*xi*t[k]) for k in range(Nn))
    s=sum(abs(F(p))**2/(2*boole_dm(S,p)) for ab in S for p in ab); Em=sum(b-a for a,b in E); return s/(pi*Em*d),d
M_=mpf
E=[(M_('-1.4578'),M_('0.0005')),(M_('0.0006'),M_('1.4578'))]; S=[(M_('-1.4583'),M_('-0.2362')),(M_('-0.2358'),M_('0.7634')),(M_('0.7641'),M_('1.4583'))]
a=sum(q-p for p,q in E); b=sum(q-p for p,q in S); print('|E|=',m.nstr(a,8),'|Sigma|=',m.nstr(b,8),'product',m.nstr(a*b,10))
t0=time.time()
for n in (22,28):
    r1,d=R(E,S,n); r2,d2=R(S,E,n); print('n=%d R1=%s R2=%s delta=%s %s  %.0fs'%(n,m.nstr(r1,10),m.nstr(r2,10),m.nstr(d,10),m.nstr(d2,10),time.time()-t0),flush=True)
s=sqrt(a*b)/2; r1,d=R([(-s,s)],[(-s,s)],44); print('two intervals, same product: R1=R2=%s delta=%s  e^(-pi T)=%s'%(m.nstr(r1,10),m.nstr(d,10),m.nstr(m.exp(-pi*a*b),10)))
