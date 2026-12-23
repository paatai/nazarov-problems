# Curated by Paata Ivanisvili
"""Exploration (floating point, not part of the proof): the one-variable problem that remains after Sections 3-5 of the report.
Over laws of rho with few atoms on [r,sqrt5 r], E rho^3=1, E rho^6=2r^2 E rho^4, minimize  log(1+D_low)/(3/4 log E rho^4+J_up)  with
D_low=Var W*(8+16 corr(W,rho^6)^2), J_up=two-point bound at the variance Var(rho^3)(1/25+16/225(1-corr(rho^3,rho^6)^2))."""
import warnings; warnings.filterwarnings("ignore")
import numpy as np
from scipy.optimize import minimize
rng=np.random.default_rng(1)
gx,gw=np.polynomial.legendre.leggauss(40)
def omega(x,r):  # int_1^x sqrt(r t/(r+t)) dt
    x=np.asarray(x,float); m=(x-1)/2; t=1+m[...,None]*(gx+1); return m*(gw*np.sqrt(r*t/(r+t))).sum(-1)
def Jtwo(v,B,b):  # sup of J for mean zero t in [b,B], variance v: two point law with atom at B
    lo=-v/B
    if lo<b: 
        # any mean: use the extreme two point law
        R=(1+B)/(1+b); p=np.linspace(0,1,2001); J=np.log(1+p*(R**5-1))-1.25*np.log(1+p*(R**4-1)); return J.max()
    p=v/(v+B*B); a5=p*(1+B)**5+(1-p)*(1+lo)**5; a4=p*(1+B)**4+(1-p)*(1+lo)**4
    return np.log(a5)-1.25*np.log(a4)
def evalu(p,x,full=False):
    # x radii relative (ratio to r) ; scale such that E rho^3=1; r is then determined, constraint E rho^6=2 r^2 E rho^4 is penalized
    p=p/p.sum(); sc=(p@x**3)**(-1/3); rho=x*sc; r=sc
    s=rho**3; E=lambda f:p@f
    lam=E(rho**6)/E(rho**4); w=omega(rho,r); Vw=E(w*w)-E(w)**2; z=rho**6; Vz=E(z*z)-E(z)**2
    c2=(E(w*z)-E(w)*E(z))**2/(Vw*Vz) if Vw*Vz>0 else 1
    D=Vw*(8+16*c2); Vs=E(s*s)-1; cs=(E(s*z)-E(z))**2/(Vs*Vz) if Vs*Vz>0 else 1
    th=E(rho**4)/lam**.5; v=Vs*(1/25+16/225*(1-cs)); J=Jtwo(v,1.4902*th-1,.83303*th-1)
    L=np.log(1+D)-.75*np.log(E(rho**4))
    if full: return dict(r=r,lam=lam/(2*r*r),rho=rho,p=p,D=D,L=L,J=J,Vs=Vs,cw=c2,cs=cs,v=v,th=th,E4=E(rho**4))
    return L-J, lam/(2*r*r)-1, L/J if J>0 else 9
def rat(p,x):
    d=evalu(p,x,True); den=.75*np.log(d['E4'])+d['J']; num=np.log(1+d['D']); return (num/den if den>1e-9 else 9), d['lam']-1, d
def obj(q,k):
    x=1+(np.sqrt(5)-1)/(1+np.exp(-np.clip(q[:k],-30,30))); qq=q[k:]-q[k:].max(); p=np.exp(np.clip(qq,-12,0)); a,c,d=rat(p,x); return a+300*c*c
for k in (2,3,4):
    res=[]
    for _ in range(12):
        q0=np.concatenate([rng.normal(size=k)*2.5,-abs(rng.normal(size=k))*2.5]); o=minimize(obj,q0,args=(k,),method='Nelder-Mead',options=dict(maxiter=2500,maxfev=3000,xatol=1e-5,fatol=1e-8)); res.append((o.fun,tuple(o.x)))
    res.sort(key=lambda t:t[0]); print(k,'atoms, smallest ratios',[round(t[0],4) for t in res[:6]])
    q=np.array(res[0][1]); x=1+(np.sqrt(5)-1)/(1+np.exp(-np.clip(q[:k],-30,30))); p=np.exp(np.clip(q[k:]-q[k:].max(),-12,0)); a,c,d=rat(p,x); print({u:(np.round(b,4).tolist()) for u,b in d.items()})
