# Curated by Paata Ivanisvili
# Own floating-point check, written from the text of the paper only (no code of the verifying programs).  The primal linear programs are solved
# directly (maximum of E f over all probability measures on a grid with E y=0, E H<=0); the stored multipliers are NOT used.
import numpy as np, math
from math import gamma, pi, sqrt, log, factorial
from scipy.optimize import linprog
class Dim:
    def __init__(s,n):
        s.n=n; k=lambda m: pi**(m/2)/gamma(m/2+1); s.phi=k(n-1)/(k(n)*sqrt(n+2)); s.Y=1/(sqrt(12)*s.phi); s.M=n/sqrt(2*(n+1)*(n+2))/s.phi
        s.nu2=1/(n-1); s.nu4=3/((n-1)*(n+1)); s.d2=(n-1)*(n+2)/2; s.e=lambda p: gamma((p+1)/2)*gamma(n/2)/(sqrt(pi)*gamma((n+p)/2))
        s.c=lambda p: (n+p)/(n*s.e(p))*factorial(p)*factorial(n)/factorial(n+p)*((n+1)/2)**(p/2)
        xg,wg=np.polynomial.legendre.leggauss(40); x01=(xg+1)/2; w01=wg/2
        # Lemma 3.1(e): phi(theta), chi(theta)
        s.th=np.linspace(0,1,20001); I=lambda j: (w01*x01**j*(1-np.outer(s.th,x01))**(n-1)).sum(1); I0,I2=I(0),I(2); s.phith=np.sqrt(I2/I0)/(2*I0); s.chith=np.sqrt(I0/I2)
        s.phimax=np.maximum.accumulate(s.phith)
        # Lemma 3.2(b): curves Phi(beta), C_p(beta)
        be=np.linspace(0,1,6001); s.be=be
        def Ib(p):
            a=be**(p+1)/(p+1); X=be[:,None]+(1-be)[:,None]*x01; return a+(1-be)*(w01*X**p*(1-x01)**(n-1)).sum(1)
        J0,J2=Ib(0),Ib(2); s.Phi=np.sqrt(J2/J0)/(2*J0)/s.phi; s.C={p:(n+p)/(n*s.e(p)*(n+2)**(p/2))*Ib(p)/J0*(J0/J2)**(p/2) for p in (1,3,4,6,8,12,20)}; s.cache={}
    def joint(s,p,smax):
        """best A_p+l_p smax (p>2), A_1-l_1 smax (p=1), l_p>=0: concave/convex envelope"""
        key=(p,round(smax,9))
        if key in s.cache: return s.cache[key]
        f=(lambda l: (s.C[p]-l*s.Phi).max()+l*smax) if p>2 else (lambda l: -((s.C[1]+l*s.Phi).min()-l*smax))
        a,b=0.,4*max(1,np.max(np.abs(np.gradient(s.C[p],s.Phi)[5:-5]))); g=(sqrt(5)-1)/2; c,d=b-g*(b-a),a+g*(b-a); fc,fd=f(c),f(d)
        for _ in range(60):
            if fc<fd: b,d,fd=d,c,fc; c=b-g*(b-a); fc=f(c)
            else: a,c,fc=c,d,fd; d=a+g*(b-a); fd=f(d)
        v=min(fc,fd,f(0.)); s.cache[key]=v if p>2 else -v; return s.cache[key]
    def chistar(s,v):
        """sup of chi(theta) with phi(theta)<=phi_n v (all theta), and sqrt 3"""
        o=np.searchsorted(s.phith,np.asarray(v)*s.phi*(1+1e-13),side='right')-1; ch=np.maximum.accumulate(s.chith); return np.where(o>=0,np.maximum(ch[np.maximum(o,0)],sqrt(3)),sqrt(3))
    def cap(s,b):
        b=np.minimum(b,pi); return (2-3*np.cos(b)+np.cos(b)**3)/4 if s.n==5 else (12*b-8*np.sin(2*b)+np.sin(4*b))/(12*pi)
    def capr(s,mu):
        a,b=0.,pi
        for _ in range(70):
            c=(a+b)/2
            if s.cap(c)<mu: a=c
            else: b=c
        return a
class CellLP:
    def __init__(s,D,la,lb,Na,Nb,ps2=(3,4,6,8,12,20,40),ps3=(1,3,4,6,8,12),one=True,breaks=(),G=1601):
        n=D.n; s.D=D; s.la,s.lb,s.Na,s.Nb=la,lb,Na,Nb; s.sa,s.sb=Na**(1/n),Nb**(1/n); s.r0=sqrt(3*la/(n+2)); s.R0=sqrt((n+1)*lb/2); s.smin=max(1,sqrt(la)/Nb); s.smax=sqrt(lb)/Na
        b=[t for t in breaks if s.r0<t<s.R0]; b=np.array(b); x=np.concatenate([np.linspace(s.r0,s.R0,G),np.linspace(max(s.r0,.93),1.12,400),b,b*(1+1e-12)]); s.x=x=np.unique(x); R=s.R0; xn=x**n; s.y=x**(n-1)-1; s.Q=x**(n+2)-1
        H=[(x**(n+2)-lb*xn),(la*xn-x**(n+2)),xn-Nb,Na-xn]
        if ps2: H+=[(x**(n+p)-D.c(p)*lb**(p/2)*xn)/R**p for p in ps2]
        if one: H+=[D.c(1)*sqrt(la)*xn-x**(n+1)]
        for p in ps3: H.append((x**(n+p)-D.joint(p,s.smax)*lb**(p/2)*xn)/R**p if p>2 else D.joint(1,s.smax)*sqrt(la)*xn-x**(n+1))
        s.H=np.array(H); s.Aeq=np.vstack([np.ones_like(x),s.y]); s.scale=np.maximum(1,1/ (1e-9+np.abs(s.H).max(1)))
    def maxE(s,f):
        """max of E f; None if infeasible (cell empty)"""
        k=max(1e-300,np.abs(f).max()); r=linprog(-f/k,A_ub=s.H,b_ub=np.zeros(len(s.H)),A_eq=s.Aeq,b_eq=[1,0],bounds=(0,None),method='highs')
        if r.status==2: return None
        if r.status!=0:
            r=linprog(-f/k,A_ub=s.H,b_ub=np.zeros(len(s.H)),A_eq=s.Aeq,b_eq=[1,0],bounds=(0,None),method='highs-ipm')
            if r.status==2: return None
            assert r.status==0,r.message
        return -r.fun*k
    def minE(s,f):
        v=s.maxE(-f); return None if v is None else -v
LS=lambda z,F: np.where(np.abs(z)<=F,z*z,2*F*np.abs(z)-F*F) if np.isfinite(F) else z*z
