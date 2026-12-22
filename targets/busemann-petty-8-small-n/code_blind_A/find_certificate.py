# Curated by Paata Ivanisvili
"""Floating-point SEARCH for the certificate used in the proof of Theorem B (R^4).
Nothing here is rigorous; the output certificate.json (rational numbers) is checked by verify_certificate.py in ball arithmetic.
Notation: R=r^2=lambda/2 in [R1,R2]; x=rho in [sqrt R1, sqrt(5 R2)]; y=x^3-1; X=x^6-1;
W(x)=int_1^x sqrt(r1 t/(r1+t))dt, r1=sqrt R1; Q=(W'(1)/3) y - W >= 0;  G1=x^6-2R2x^4, G2=2R1x^4-x^6 (E G1<=0, E G2<=0)."""
import numpy as np, json, warnings, sys
import cvxpy as cp
from scipy.optimize import linprog
warnings.filterwarnings('ignore')
B=3*np.pi/8*np.sqrt(1.6)
def om(x,r): return np.sqrt(r)*(np.sqrt(x*(r+x))-r*np.arcsinh(np.sqrt(x/r)))
jj=lambda t:2.5+5*t+3.75*t*t+t**3
f6=lambda z:float('%.7g'%z)
def sup_lin(F,y,G):
    A=np.c_[-np.ones_like(y),-y,-G]; o=linprog([1,0,0,0],A_ub=A,b_ub=-F,bounds=[(None,None)]*2+[(0,None)]*2,method='highs'); return o.x
def J2(zm,n=6000):
    p=np.linspace(0,1/zm,n+1); lo=np.maximum(0,(1-p*zm)/(1-p)); v=p*(zm-1)**2/(1-p)
    return v,np.log(p*zm**5+(1-p)*lo**5)-1.25*np.log(p*zm**4+(1-p)*lo**4)
def supquad(y,X,G):
    v=cp.Variable(); c=cp.Variable(2); al=cp.Variable(); be=cp.Variable(2,nonneg=True)
    L=v+al*y+G@be-y*y/25; e=(4/15)*(y-c[0]*X-c[1])
    cp.Problem(cp.Minimize(v),[cp.SOC(L+1,cp.vstack([2*e,L-1]),axis=0)]).solve(solver=cp.CLARABEL)
    return [float(v.value)]+[float(t) for t in c.value]+[float(al.value)]+[max(0,float(t)) for t in be.value]
def tangent(v,J,v0,eps):
    # tangent line of the concave hull at v0, valid for all p
    k=np.argmax(J); i=int(np.clip(np.searchsorted(v[:k+1],v0),1,k)); C=max(0,(J[i]-J[i-1])/(v[i]-v[i-1])) if i<k else 0.0
    return max(0,(J-C*v).max())+eps,C
def common(R1,R2,nx):
    r1=np.sqrt(R1); x=np.linspace(r1,np.sqrt(5*R2),nx); y=x**3-1; X=x**6-1; W=om(x,r1)-om(1.0,r1); a=np.sqrt(r1/(1+r1)); Q=a/3*y-W
    G=np.c_[x**6-2*R2*x**4,2*R1*x**4-x**6]; return r1,x,y,X,W,a,Q,G
def cell(R1,R2,nx=400,slopes=9,first=False):
    r1,x,y,X,W,a,Q,G=common(R1,R2,2500); m=sup_lin(x**4,y,G); m[0]+=4e-5; q=sup_lin(Q,y,G); q[0]+=2e-5
    r1,x,y,X,W,a,Q,G=common(R1,R2,nx); v=supquad(y,X,G); v[0]+=6e-5          # small inflation: room for the rigorous check
    th=min(1.0,m[0]/np.sqrt(2*R1)); zm=B*th+1e-6
    vv,JJ=J2(zm)
    if first: Ac,Cc=0.0,jj(zm-1)+1e-6
    else: Ac,Cc=tangent(vv,JJ,v[0],1e-6)
    LV=.75*np.log(m[0])+Ac+Cc*v[0]; Dm=np.expm1(LV)*(1+2e-5)+1e-7; ka=np.log1p(Dm)/Dm*(1-2e-6)
    out=dict(R1=R1,R2=R2,first=first,M=[f6(t) for t in m],Q=[f6(t) for t in q],V=[f6(t) for t in v],Jcap=[f6(Ac),f6(Cc)],zm=f6(zm),Dm=f6(Dm),ka=f6(ka))
    if first:
        s=x-1; ok=abs(s)>1e-3; x,y,X,W,Q,s=[u[ok] for u in (x,y,X,W,Q,s)]; S=W/s; qq=Q/s**2; P=X/s; Y=y/s
        c=cp.Variable(); d=cp.Variable(); t=cp.Variable(); C=Cc
        L=ka*(24*S*S-24*q[0]*qq)-(.75*x*x+.5*x+.25)-C*Y*Y/25-t
        pr=cp.Problem(cp.Maximize(t),[cp.SOC(L+1,cp.vstack([2*np.sqrt(16*ka)*(S-c*P),2*np.sqrt(C)*(4/15)*(Y-d*P),L-1]),axis=0)]); pr.solve(solver=cp.CLARABEL)
        out.update(J=[0.0,f6(C)],c=[f6(c.value),0.0],d=[f6(d.value),0.0],M0=1.0,mu=-1.0,b=[0.0,0.0],t=float(t.value),rel=float(t.value)); return out
    best=None; vtop=min(v[0],vv[np.argmax(JJ)])
    Pp=cp.Parameter(nonneg=True); sP=cp.Parameter(nonneg=True); A0=cp.Parameter(); m0=cp.Parameter(nonneg=True); lm=cp.Parameter()
    c=cp.Variable(2); d=cp.Variable(2); mu=cp.Variable(); be=cp.Variable(2,nonneg=True); t=cp.Variable()
    L=ka*(24*W*W-24*q[0]*Q)-(.75*m0*x**4+lm)-A0-Pp*(y*y/25)-t-mu*y+G@be
    e1=np.sqrt(16*ka)*(W-c[0]*X-c[1]); e2=(4/15)*(sP*y-d[0]*X-d[1])
    pr=cp.Problem(cp.Maximize(t),[cp.SOC(L+1,cp.vstack([2*e1,2*e2,L-1]),axis=0)])
    for M0 in np.linspace(1,m[0],3):
        m0.value=1/M0; lm.value=.75*(np.log(M0)-1)
        for s in np.linspace(0.05,1,slopes):
            A,C=tangent(vv,JJ,vtop*s,1e-6)
            if C<=0: continue
            Pp.value=C; sP.value=np.sqrt(C); A0.value=A; pr.solve(solver=cp.CLARABEL)
            if t.value is not None and (best is None or t.value>best['t']):
                best=dict(J=[f6(A),f6(C)],c=[f6(u) for u in c.value],d=[f6(u/np.sqrt(C)) for u in d.value],M0=f6(M0),mu=f6(mu.value),b=[f6(max(0,u)) for u in be.value],t=float(t.value),rel=float(t.value)/LV)
    out.update(best); return out
if __name__=='__main__':
    for R2 in (.501,.505,.51,.515,.52,.53):
        d=cell(.5,R2,first=True); print('first cell R2=%.3f t=%.4f ka=%.4f c=%.4f d=%.4f C=%.3f Qb=%.4f'%(R2,d['t'],d['ka'],d['c'][0],d['d'][0],d['J'][1],d['Q'][0]),flush=True)
