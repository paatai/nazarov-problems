# Curated by Paata Ivanisvili
"""Numerical check of Lemma 19: phi''(0;g)+phi''(0;ig) = q(h) if V_g(r_2)=0.  f = exp(P), P'(z) = b1 z + b2 z^2 + b3 z^3, saddle s = 0, h = z^2(c1 + c2 z), g = h f."""
import numpy as np
from scipy.integrate import solve_ivp
rng=np.random.default_rng(4)
def run():
    b1=rng.uniform(1.3,2.5)*np.exp(2j*np.pi*rng.uniform()); b2=rng.uniform(0,.6)*np.exp(2j*np.pi*rng.uniform()); b3=rng.uniform(0,.3)*np.exp(2j*np.pi*rng.uniform())
    dP=lambda z:b1*z+b2*z*z+b3*z**3; ddP=lambda z:b1+2*b2*z+3*b3*z*z
    def Xt(z,c1,c2,th):
        h=z*z*(c1+c2*z); dh=2*c1*z+3*c2*z*z
        return z-np.conj(dP(z)+th*dh/(1+th*h))
    def unst(F): return np.exp(1j*(-np.angle(F)/2+np.pi/2))
    e0=unst(b1); d0=1e-5
    def sep(c1,c2,th,tmax,ev=None):
        F=b1+2*th*c1; e=unst(F); e=e if (e*np.conj(e0)).real>0 else -e
        # second order correction of the unstable manifold is O(d0^2), irrelevant after contraction
        z=d0*e
        return solve_ivp(lambda t,v:(lambda w:[w.real,w.imag])(Xt(v[0]+1j*v[1],c1,c2,th)),(0,tmax),[z.real,z.imag],method='DOP853',rtol=1e-13,atol=1e-16,dense_output=True,events=ev)
    # base curve, clock at 0.05
    s=sep(0,0,0,40.0/1.0 if False else 9.0); tt=np.linspace(0,s.t[-1],20001); v=s.sol(tt); z=v[0]+1j*v[1]
    if np.abs(z).max()<0.06: return None
    i0=np.argmax(np.abs(z)>0.05); t0=tt[i0]
    lim=np.argmax(np.abs(z)>0.9) if (np.abs(z)>0.9).any() else len(tt)-1
    t2=tt[lim]; ta=t0+0.55*(t2-t0)
    if t2-t0<0.5: return None
    # functionals V(r_2) for z^2 and z^3
    r=np.linspace(0,t2,400001); v=s.sol(r); z=v[0]+1j*v[1]; X=Xt(z,0,0,0); x=np.abs(X); al=(ddP(z)*(X/x)**2).imag
    dr=r[1]-r[0]; rr=r-t0
    def cum(f): 
        o=np.zeros(len(f),complex); o[1:]=np.cumsum(.5*dr*(f[1:]+f[:-1])); return o
    lam=1+abs(b1)
    f1=np.exp(-2*rr)*2*z*X; f2=np.exp(-2*rr)*3*z*z*X
    V1=cum(f1)+f1[0]/(2*lam-2); V2=cum(f2)+f2[0]/(3*lam-2)
    c1=1.0+0j; c2=-V1[-1]/V2[-1]*c1
    V=c1*V1+c2*V2; dV=c1*f1+c2*f2
    w=np.exp(2*rr)/x**2; ig=w*((np.conj(V)*dV).imag+np.abs(V)**2*al)
    q=-4*np.sum(.5*dr*(ig[1:]+ig[:-1]))
    za=s.sol(ta); za=za[0]+1j*za[1]; z2=s.sol(t2); z2=z2[0]+1j*z2[1]; Xa=Xt(za,0,0,0)
    def cross(t,v): return (np.conj(Xa)*(v[0]+1j*v[1]-za)).real
    cross.terminal=True
    def omega(c1,c2,th):
        def ev(t,v): return (np.conj(Xa)*(v[0]+1j*v[1]-za)).real
        ev.terminal=True; ev.direction=1
        a=sep(c1,c2,th,t2+3,ev); 
        p=a.y_events[0][-1]; p=p[0]+1j*p[1]
        def evb(t,v): return (np.conj(Xa)*(v[0]+1j*v[1]-za)).real
        evb.terminal=True; evb.direction=-1
        b=solve_ivp(lambda t,v:(lambda w:[-w.real,-w.imag])(Xt(v[0]+1j*v[1],c1,c2,th)),(0,t2),[z2.real,z2.imag],method='DOP853',rtol=1e-13,atol=1e-16,events=evb)
        pw=b.y_events[0][-1]; pw=pw[0]+1j*pw[1]
        om=lambda p:(np.conj(Xa)*(p-za)).imag/abs(Xa)**2
        return om(p)-om(pw)
    fac=np.exp(-2*(ta-t0))*abs(Xa)**2
    tot=0; first=[]
    for m in (1,1j):
        e=2e-3/max(1,abs(c2)); w0=omega(m*c1,m*c2,0.0); wp=omega(m*c1,m*c2,e); wm=omega(m*c1,m*c2,-e); wp2=omega(m*c1,m*c2,2*e); wm2=omega(m*c1,m*c2,-2*e)
        d2=(-wp2+16*wp-30*w0+16*wm-wm2)/(12*e*e); first.append((8*(wp-wm)-(wp2-wm2))/(12*e)*fac); tot+=d2*fac
    return tot,q,first,abs(c2),t2-t0
print("phi''(g)+phi''(ig)      q(h)          rel.diff     first variations (should be 0)")
k=0
while k<8:
    o=run()
    if o is None: continue
    k+=1; tot,q,f,c,T=o
    print(f"{tot:14.6e} {q:14.6e} {abs(tot-q)/abs(q):10.2e}   {f[0]:9.1e} {f[1]:9.1e}   |c2|={c:.2f} time={T:.2f}")
