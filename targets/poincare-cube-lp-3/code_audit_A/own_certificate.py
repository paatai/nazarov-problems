# Curated by Paata Ivanisvili
# Independent certificate for Theorems 2 and 2' (audit). No complex integrator, no FLINT: real interval arithmetic (mpmath.iv, every exp/log
# inflated by 2^-70), midpoint rule with enclosed second derivative on adaptive cells:
#   int_{c-h}^{c+h} f  in  2h f(c) + (h^3/3) f''([c-h,c+h]).
# phi'(x) = (1+ax)^(-k)(1+bx) on [0,inf), phi(0)=0 (b=0: Theorem 2).  N(p)=int phi'^p e^{-x^2/2}, D(p)=int phi^p e^{-x^2/2} over (0,inf).
import sys
from fractions import Fraction as Fr
from multiprocessing import Pool
from mpmath import iv, mp
iv.prec=90; mp.prec=90
EPS=iv.mpf([1-2**-70,1+2**-70]); one=iv.mpf(1)
def q(fr): return iv.mpf(fr.numerator)/iv.mpf(fr.denominator)
def ex(x): return iv.exp(x)*EPS
def lg(x): return iv.log(x)+iv.mpf([-2**-70,2**-70])
class Phi:
    def __init__(s,a,k,b):
        s.a,s.k,s.b=q(a),q(k),q(b); assert b<k*a and k>2 and b>=0          # phi' in (0,1] (Bernoulli) and phi' decreasing
        r=b/a; s.c2=q(r/(a*(k-2))); s.c1=q((1-r)/(a*(k-1))); s.sup=q(r/(a*(k-2))+(1-r)/(a*(k-1))); assert s.sup.b<1
        s.k2=q(k-2); s.k1=q(k-1)
    def pt(s,x):                                                           # phi at a point (degenerate interval)
        l=lg(1+s.a*x); return s.c2*(1-ex(-s.k2*l))+s.c1*(1-ex(-s.k1*l))
    def phi(s,X): return iv.mpf([s.pt(iv.mpf(X.a)).a,s.pt(iv.mpf(X.b)).b])    # phi increasing
    def dp(s,x): return ex(-s.k*lg(1+s.a*x))*(1+s.b*x)
    def d(s,X): return iv.mpf([s.dp(iv.mpf(X.b)).a,s.dp(iv.mpf(X.a)).b])      # phi' decreasing
def fN(P,p,X):
    w=1+P.a*X; v=1+P.b*X; L1=-P.k*p*P.a/w+p*P.b/v-X; L2=P.k*p*(P.a/w)**2-p*(P.b/v)**2-1
    f=iv.mpf([1,1]); g=lambda x: ex(p*(lg(1+P.b*x)-P.k*lg(1+P.a*x))-x*x/2)
    f=iv.mpf([g(iv.mpf(X.b)).a,g(iv.mpf(X.a)).b])                            # integrand decreasing
    return f,f*(L1**2+L2)
def fD(P,p,X):
    ph=P.phi(X); d=P.d(X); t=d/ph; w=1+P.a*X; v=1+P.b*X; dd=t*(-P.k*P.a/w+P.b/v)
    f=ex(p*lg(ph)-X*X/2)
    return f,f*(p*(p-1)*t**2-2*p*X*t+X**2+p*dd-1)
def integral(fun,P,p,cells,tol):
    tot=iv.mpf(0); st=list(cells); n=0
    while st:
        lo,hi=st.pop(); h=(hi-lo)/2; c=(lo+hi)/2; H=q(h)
        r=H**3/3*fun(P,p,iv.mpf([q(lo).a,q(hi).b]))[1]
        if r.delta.b>tol*float(h) and h>Fr(1,10**7): st+=[(lo,c),(c,hi)]; continue
        tot+=2*H*fun(P,p,q(c))[0]+r; n+=1
    return tot,n
def grid(g,X=10): return list(zip(g[:-1],g[1:]))
XM=Fr(10)
def tail(): return ex(-q(XM)**2/2)/q(XM)
def N(P,p,tol):
    I,n=integral(fN,P,p,grid([Fr(0),Fr(1,2),Fr(1),Fr(2),Fr(5),XM]),tol); return I+iv.mpf([0,1])*tail(),n
DEL=Fr(1,10**5)
def D(P,p,tol):
    g=[DEL]
    while g[-1]*2<1: g.append(g[-1]*2)
    g+=[Fr(1),Fr(2),Fr(5),XM]; I,n=integral(fD,P,p,grid(g),tol)
    return I+iv.mpf([0,1])*(ex((p+1)*lg(q(DEL)))/(p+1)+tail()),n             # 0<=phi<=min(x,1)
P2=(Fr(2686,10000),Fr(2326,100),Fr(0)); P2p=(Fr(8384,10000),Fr(11642,1000),Fr(43845,10000))
def cell(a):
    par,lo,hi,tol=a; P=Phi(*par); n=N(P,q(lo),tol); d=D(P,q(hi),tol); return lo,hi,n[0]/d[0],n[1]+d[1]
def job(a):
    lo,hi,r,n=cell(a); return lo,hi,bool(r.b<1),float(mp.mpf(r.b))              # the decision r.b<1 is made in interval arithmetic
def uniform(par,P1,tol,h0=Fr(1,100)):
    todo=[(par,1+i*h0,min(1+(i+1)*h0,P1),tol) for i in range(int((P1-1)/h0)+1) if 1+i*h0<P1]; done=[]
    with Pool(8) as pool:
        while todo:
            res=pool.map(job,todo); todo=[]
            for lo,hi,ok,r in res:
                if ok: done.append((lo,hi,r))
                elif hi-lo<Fr(1,10**9): raise SystemExit("FAILED at %s"%float(lo))
                else: m=(lo+hi)/2; todo+=[(par,lo,m,tol),(par,m,hi,tol)]
    done.sort(key=lambda t:t[0]); assert done[0][0]==1 and done[-1][1]==P1 and all(x[1]==y[0] for x,y in zip(done,done[1:]))
    return done
if __name__=="__main__":
    for name,par,p0 in (("Theorem 2 ",P2,Fr(11155,10000)),("Theorem 2'",P2p,Fr(1115575,10**6))):
        lo,hi,r,n=cell((par,p0,p0,1e-9)); print(f"{name}: one point p={p0} ({float(p0)}): N/D in [{mp.nstr(mp.mpf(r.a),12)}, {mp.nstr(mp.mpf(r.b),12)}], cells {n}: {'RATIO < 1 PROVED' if r.b<1 else 'NOT PROVED'}",flush=True)
    lo,hi,r,n=cell((P2p,Fr(111558,10**5),Fr(111558,10**5),1e-9)); print("negative control p=1.11558: N/D in [%s, %s]"%(mp.nstr(mp.mpf(r.a),12),mp.nstr(mp.mpf(r.b),12)),flush=True)
    if len(sys.argv)>1:
        for name,par,p1 in (("Theorem 2 ",P2,Fr(11155,10000)),("Theorem 2'",P2p,Fr(1115575,10**6))):
            d=uniform(par,p1,1e-8); w=max(x[2] for x in d); print(f"{name}: N(p_j)/D(p_(j+1)) < 1 on {len(d)} intervals covering [1,{float(p1)}]; largest upper bound {w:.10f}",flush=True)
