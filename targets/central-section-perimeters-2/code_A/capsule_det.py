# Curated by Paata Ivanisvili
# Exact capsule-type body (long side G=1+c^-2 q, q''=psi_w, spherical ends): 2x2 determinant of the pole conditions on the two solutions from the equator.
import numpy as np, time, sys
from scipy.special import gammaln, erf
from scipy.optimize import brentq
t0=time.time()
T4=lambda x: 8*x**4-8*x**2+1
D=np.load('cylA.npz'); v=D['v']; Ast=D['m02']*D['A0']-D['m00']*D['A2']
def prof(w): # psi = (1-w) exp(-v^2) + w v^2 exp(-v^2)
    E=lambda x: np.exp(-x*x); sp=np.sqrt(np.pi)
    qa=lambda x: x*sp/2*erf(x)-(1-E(x))/2; qa1=lambda x: sp/2*erf(x)
    qb1=lambda x: -x/2*E(x)+sp/4*erf(x); qb=lambda x: x*qb1(x)-.5*(1-(1+x*x)*E(x))
    return (lambda x:(1-w)*qa(x)+w*qb(x), lambda x:(1-w)*qa1(x)+w*qb1(x), lambda x:((1-w)+w*x*x)*E(x))
xs=np.linspace(0,.6,61); 
def series(a0,a2,n=60):
    def beta_int(m,i): return 0.5*np.exp(gammaln(m+.5)+gammaln(i+.5)-gammaln(m+i+1))
    iota=lambda m,i: 8*beta_int(m+2,i)-8*beta_int(m+1,i)+beta_int(m,i)
    bn=[1.0]
    for k in range(n): bn.append(bn[-1]*(-1.5-k)/(k+1))
    al=[a0,a2]
    for k in range(2,n): al.append(-sum(al[m]*bn[k-m]*iota(m,k-m) for m in range(k))/iota(k,0))
    return np.array(al)
S0,S2=series(1,0),series(0,1)
As=lambda x: np.where(x<.6, D['m02']*np.polyval(S0[::-1],np.minimum(x,.6)**2)-D['m00']*np.polyval(S2[::-1],np.minimum(x,.6)**2), np.interp(x,v,Ast))
gx=np.linspace(0,9.9,20001)
Lf=lambda w: np.trapezoid(prof(w)[2](gx)*As(gx),gx)
ws=brentq(Lf,0,1); print("w_* with int psi_w A_* = 0: %.5f ; L at 0,.3,.6,1:"%ws,[round(Lf(x),5) for x in(0,.3,.6,1)])
gs,gw=np.polynomial.legendre.leggauss(12); xx=(gs+1)/2; ww=gw/2
def det(c,w,h):
    q,q1,q2=prof(w); e=c**-2
    G=lambda x: 1+e*q(x); G1=lambda x: e*q1(x); G2=lambda x: e*q2(x)
    def k(s,x): N=G(x)-x*G1(x); return (N+s*G2(x))/(G(x)**2+s*(N*N+G1(x)**2))**1.5
    # junction: cone n rho + th z = 1 tangent to the sphere centred (0,c)
    th=G1(c); n=G(c)-c*th; nn=np.hypot(n,th); Rs=(1-th*c)/nn; rc=Rs*n/nn; zc=c+Rs*th/nn; vc=zc/rc; cp=c/Rs
    m=int(np.ceil(vc**2/h)); h=vc**2/m; t=h*np.arange(m+1); A=np.zeros((m+1,2)); A[0]=[1,0]
    # start: impose a = a0 + a2 t + O(t^2) on the first nodes through the cylinder series (error O(c^-2 t^2), harmless) 
    ns=max(3,int(.02/h)); ts=t[1:ns+1]; A[1:ns+1,0]=np.polyval(S0[::-1],ts); A[1:ns+1,1]=np.polyval(S2[::-1],ts)
    for i in range(ns+1,m+1):
        s=t[i]; kk=np.arange(i); y1=np.sqrt(h*(i-kk)); y0=np.sqrt(h*(i-kk-1)); Y=y0[:,None]+(y1-y0)[:,None]*xx; tt=np.maximum(s-Y**2,1e-300); x=np.sqrt(tt)
        W=(y1-y0)[:,None]*ww*2*T4(np.sqrt(tt/s))*k(Y**2,x)/(2*x)
        # first panel has the t^{-1/2} factor: integrate in x instead
        X=np.sqrt(h)*xx; r=s-X**2; W0=np.sqrt(h)*ww*T4(X/np.sqrt(s))*k(r,X)/np.sqrt(r); lam=(tt-t[:i][:,None])/h; cL=(W*(1-lam)).sum(1); cR=(W*lam).sum(1)
        if i>1: l0=X**2/h; cL[0]=(W0*(1-l0)).sum(); cR[0]=(W0*l0).sum()
        A[i]=-(cL@A[:i]+cR[:-1]@A[1:i])/cR[-1]
    # F_lat for P>vc and moments
    B=np.sqrt(cp*cp-1); x1=B/vc; gg,ggw=np.polynomial.legendre.leggauss(60); u=(gg+1)/2; xp=x1*(1-(1-u)**2*1.0); jac=x1*2*(1-u)*ggw/2
    M=np.zeros((2,2)); vv=np.sqrt(t)
    from numpy import interp
    for xq,j in zip(xp,jac):
        P=B/xq; s=P*P
        # integrate over v in (0,vc), geometric near vc through v = vc - ...: use r-substitution
        tot=np.zeros(2); y1=np.sqrt(s); y0=np.sqrt(s-vc**2); Yn=y0+(y1-y0)*np.linspace(0,1,400)**2 if y0<1 else None
        r=np.concatenate([np.linspace(0,1,4001)]) ; th_=np.arcsin(vc/P)*r; x=P*np.sin(th_); f=T4(x/P)*k(np.maximum(s-x*x,0),x)
        for a in (0,1): tot[a]=np.trapezoid(f*np.interp(x*x,t,A[:,a]),th_)
        wt=np.sqrt(1-xq*xq)*B*B/(xq*xq+B*B)*(1+s)
        M[0]+=j*wt*tot; M[1]+=j*wt*xq*xq*tot
    return np.linalg.det(M)*c**4, M*c*c, A, t
mu=[np.pi/4,np.pi/16,np.pi/32]; dm=mu[0]*mu[2]-mu[1]**2
for c,h in ((6,.02),(12,.04),(24,.12)):
    r=[]
    for w in (0,.3,.6,1):
        d,_,_,_=det(c,w,h); r.append(round(float(d),5))
    print("c=%g: c^4 det at w=0,.3,.6,1:"%c,r," limit:",[round(dm*Lf(w),5) for w in(0,.3,.6,1)],"%.0fs"%(time.time()-t0),flush=True)

    f=lambda w: det(c,w,h if c<20 else .2)[0]
    lo,hi=0.,1.
    if r[0]*r[-1]<0:
        a,b,fa,fb=0.,1.,r[0],r[-1]
        for _ in range(4):
            m=a-fa*(b-a)/(fb-fa); fm=f(m)
            if fa*fm<0: b,fb=m,fm
            else: a,fa=m,fm
        print("   zero of the determinant in w: %.5f   (limit %.5f)"%(m,ws),"%.0fs"%(time.time()-t0),flush=True)
