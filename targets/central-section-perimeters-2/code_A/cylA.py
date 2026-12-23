# Curated by Paata Ivanisvili
# Infinite cylinder, mode 4: b(t)=a(sqrt t)/(2 sqrt t); exact power series near 0, then second-kind Volterra in t; check decay, m0, A_*.
import numpy as np, time
from scipy.special import gammaln, gamma
from math import comb
t0=time.time()
def binom(al,i):
    r=1.0
    for k in range(i): r*=(al-k)/(k+1)
    return r
def beta_int(m,i): # int_0^1 x^{2m}(1-x^2)^{i-1/2} dx
    return 0.5*np.exp(gammaln(m+.5)+gammaln(i+.5)-gammaln(m+i+1))
def iota(m,i): return 8*beta_int(m+2,i)-8*beta_int(m+1,i)+beta_int(m,i)
def series(a0,a2,n=60):
    al=[a0,a2]
    for k in range(2,n):
        s=sum(al[m]*binom(-1.5,k-m)*iota(m,k-m) for m in range(k)); al.append(-s/iota(k,0))
    return np.array(al)
for d in ((1,0),(0,1)):
    print("series",d,np.round(series(*d,n=8),5))
# continue: collocation in v by product integration on graded grid using ODE-free approach: solve int_0^P a(v) T4(v/P)(1+P^2-v^2)^(-3/2) dv/sqrt(P^2-v^2)=0 with piecewise-linear a in t=v^2
T4=lambda x: 8*x**4-8*x**2+1
def solve(a0,a2,vs,tmax,n):
    # grid in v, uniform in t for large v (scale 1/v): use v_i with t_i = uniform step h beyond ts
    se=series(a0,a2)
    ts=vs**2; h=(tmax-ts)/n; t=ts+h*np.arange(n+1); a=np.zeros(n+1); a[0]=np.polyval(se[::-1],ts)
    x,w=np.polynomial.legendre.leggauss(24); xx=(x+1)/2; ww=w/2
    gs,gw=np.polynomial.legendre.leggauss(40); th=(gs+1)/2*vs; gwv=gw/2*vs; aser=np.polyval(se[::-1],th**2)
    for i in range(1,n+1):
        s=t[i]; P=np.sqrt(s)
        F=np.sum(gwv*aser*T4(th/P)*(1+s-th**2)**-1.5/np.sqrt(s-th**2)) # smooth part 0..vs
        # panels k: t in (t_k,t_{k+1}); r=s-t; substitution r=y^2
        k=np.arange(i); y1=np.sqrt(h*(i-k)); y0=np.sqrt(h*(i-k-1)); Y=y0[:,None]+(y1-y0)[:,None]*xx; tt=s-Y**2
        W=(y1-y0)[:,None]*ww*2*T4(np.sqrt(tt/s))*(1+Y**2)**-1.5/(2*np.sqrt(tt))
        lam=(tt-t[:i][:,None])/h
        cL=(W*(1-lam)).sum(1); cR=(W*lam).sum(1)
        a[i]=-(F+np.dot(cL,a[:i])+np.dot(cR[:-1],a[1:i]))/cR[-1]
    return t,a,se
vs=0.6; tmax=100.0
res={}
for n in (1200,2400):
    out=[]
    for d in ((1,0),(0,1)):
        t,a,se=solve(*d,vs,tmax,n); v=np.sqrt(t)
        gs,gw=np.polynomial.legendre.leggauss(40); th=(gs+1)/2*vs
        m0=np.sum(gw/2*vs*np.polyval(se[::-1],th**2))+np.trapezoid(a,v); tail=-a[-1]*v[-1]**3 # a ~ -m0 v^-3
        m0+= a[-1]*v[-1]/2
        out.append((v,a,m0,tail)); print("n",n,"data",d,"m0=%.6f"%m0,"-a v^3 at the end %.6f"%tail,"a at v=1,2,3,5:",np.round(np.interp([1,2,3,5],v,a),6),"%.0fs"%(time.time()-t0),flush=True)
    res[n]=out
v,A0,m00,_=res[2400][0]; _,A2,m02,_=res[2400][1]
Ast=m02*A0-m00*A2
print("A_*=m0(A2)A0-m0(A0)A2: A_*(0)=%.6f"%m02,"A_* at v=.6,.8,1,1.2,1.5,2,2.5,3,4,5,7:",np.round(np.interp([.6,.8,1,1.2,1.5,2,2.5,3,4,5,7],v,Ast),6))
np.savez('cylA.npz',v=v,A0=A0,A2=A2,m00=m00,m02=m02)
