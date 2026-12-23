"""Curated by Paata Ivanisvili
Tests of Lemmas 4, 5, 6 on bodies of revolution that satisfy (H1); not part of the proof."""
import numpy as np
from scipy.interpolate import interp1d
from scipy.integrate import quad
def D1(e): return quad(lambda t:(1-t**(-2*e))**2+e/2*(1-t**(-4*e)),1,2)[0]
def D2(e): return e/2*quad(lambda t:np.log(2-t**(-4*e)),1,2)[0]
def fmin(p,Q,amin):
    q=Q**-0.5; a=np.linspace(amin,1,1500)[:,None]; w=np.concatenate([np.linspace(1,3,1500),np.linspace(3,40,300)])[None,:]; b=2-a
    r1=1-q*a/2
    if p==1: J=(2-3*q)*(1-a)-q*a*a/4; T=Q*a*a*((1+w)/2)**2+b**4/4/(r1+(w-1)*np.maximum(J/b,0))**2
    else: J=3*(1-q)-(2.5-3*q)*a-q*a*a/4; T=Q*a*w+b**3/4/(r1+(w-1)*np.maximum(J/b,0))**2
    return T.min()
def body(p,coef,N=40001):
    ph=np.linspace(1e-4,np.pi-1e-4,N)  # polar angle
    t=np.cos(ph); y=sum(c*t**k for k,c in coef.items())
    if np.abs(y).max()>=1: return None
    a=1+y; rho=a**(1/p)
    f=np.log(rho); f1=np.gradient(f,ph,edge_order=2); f2=np.gradient(f1,ph,edge_order=2)
    B1=1+f1**2-f2; B2=1-f1/np.tan(ph)        # meridian and parallel directions
    ok=slice(20,-20)
    if B1[ok].min()<=0 or B2[ok].min()<=0: return None
    s=rho**2*(1+f1**2)**2/(B1*B2); h=rho/np.sqrt(1+f1**2)
    nang=ph-np.arctan(f1)                     # polar angle of the normal
    s_of=interp1d(nang[ok],s[ok],bounds_error=False,fill_value="extrapolate"); h_of=interp1d(nang[ok],h[ok],bounds_error=False,fill_value="extrapolate")
    U=(h<1); idx=np.where(U)[0]; idx=idx[(idx>20)&(idx<N-20)]
    r=s[idx]/h[idx]**2; Q=r.max(); i=idx[np.argmax(r)]
    n1=nang[i]; sumv=s[i]+float(s_of(np.pi-n1))
    area=np.trapezoid(rho**2*np.sqrt(1+f1**2)*np.sin(ph),ph)/2   # = r^2
    e=1-Q**-0.5 if Q<=9 else 0.5+Q/54
    D=(D1 if p==1 else D2)(e)
    return Q,e,rho.min(),4**(-e),area-1,D,sumv,fmin(p,Q,rho.min()**p)
print(" p  coef | Q eta | rho_min >= 4^-eta | area/4pi-1 <= D | s_K+s_L at n1 >= min f")
for p in (1,2):
    for coef in [{1:0.05},{1:0.2},{1:0.35},{3:0.1},{1:-0.1,3:0.2},{1:0.3,3:-0.1},{1:0.1,5:0.05},{1:0.6,3:-0.15},{1:0.8,3:-0.3},{1:0.45}]:
        r=body(p,coef)
        if r is None: print(p,coef,"not convex"); continue
        Q,e,rm,lb,ar,D,sv,fm=r
        print(p,coef,"| %.4f %.4f | %.4f %.4f %s | %.5f %.5f %s | %.5f %.5f %s"%(Q,e,rm,lb,rm>=lb-1e-6,ar,D,ar<=D+1e-7,sv,fm,sv>=fm-1e-4))
