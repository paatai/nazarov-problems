# Curated by Paata Ivanisvili
# Independent check of the step sum rule (2.9): Lambda_A(J)=T(s,u)+Lambda_A(J^(1)), J a finite perturbation of J_0; Lambda_A from the Jost function (quadrature) and eigenvalues.
from core import *
import random
mp.dps=20
def jost(q,p,z):                               # u_n=z^n for large n; returns L(z)=p0 u_{-1} normalised so that L=1 for J_0
    N=len(q); u=[None]*(N+3); u[N+1]=z**(N+1); u[N+2]=z**(N+2)
    pp=lambda n: p[n] if n<len(p) else mpf(1); qq=lambda n: q[n] if n<N else mpf(0)
    x=z+1/z
    um=[0]*(N+3); um[N+2]=z**(N+2); um[N+1]=z**(N+1)
    for n in range(N+1,-1,-1):                 # p_n u_{n-1} = (x-q_n) u_n - p_{n+1} u_{n+1}; p_0:=1
        a=pp(n) if n>0 else mpf(1); val=((x-qq(n))*um[n]-pp(n+1)*um[n+1])/a
        if n>0: um[n-1]=val
        else: return val*z                     # z*u_{-1} = 1 for J_0
def Lam(W,q,p):                                # Lambda_A(J): sigma'=sin(phi)/(pi |L|^2)*prod p^2 ...
    P=mpf(1)
    for n in range(1,len(p)): P*=p[n]
    # |m|: Im m = sin(phi)/(|F(z)|^2), F = P * L with u_n=z^n/P..: w = 1/|P' L|^2 with u normalised at infinity
    f=lambda t: log(abs(jost(q,p,M.expj(t)))**2)*peval(W.A,2*M.cos(t))*(2/M.pi)*M.sin(t)**2
    I=quad(f,[0,M.pi/4,M.pi/2,3*M.pi/4,M.pi])
    # eigenvalues: zeros of L in (-1,1)
    tot=mpf(0); g=lambda z: jost(q,p,z).real if hasattr(jost(q,p,z),'real') else jost(q,p,z)
    zs=[mpf(i)/400 for i in range(1,400)]+[1-mpf(10)**(-j) for j in range(3,9)]
    for sg in (1,-1):
        last=None
        for z in zs:
            v=g(sg*z)
            if last is not None and v*last[1]<0:
                r=findroot(lambda y: g(sg*y),(last[0],z),solver='anderson',tol=mpf('1e-30')); y=sg*(r+1/r); tot+=W.F(y)
            last=(z,v)
    return I+tot,tot
random.seed(3)
for name,zeros in (('x^2',[0]),('(2-x)^2',[2]),('(4-x^2)^2',[2,-2]),('(x-1)^4',[1,1]),('(2-x)^4',[2,2])):
    W=Weight(zeros);k=W.k;worst=0;neig=0
    for tr in range(4):
        N=k+3; q=[mpf(random.uniform(-.6,.6)) for _ in range(N)]; p=[mpf(1)]+[mpf(random.uniform(.6,1.6)) for _ in range(N-1)]
        L0,e0=Lam(W,q,p); L1,e1=Lam(W,q[1:],[mpf(1)]+p[2:]); ent=[]
        for n in range(k+1): ent+=[q[n],p[n+1]]
        t=T(W,ent); worst=max(worst,abs(L0-t-L1)); neig+=int(e0>0)
        if tr==0: first=(L0,t,L1)
    print('%-10s Lambda(J)=%s  T=%s  Lambda(J1)=%s   max |Lambda(J)-T-Lambda(J1)| over 4 matrices: %s, %d with eigenvalues'%(name,*[M.nstr(x,8) for x in first],M.nstr(worst,3),neig))
