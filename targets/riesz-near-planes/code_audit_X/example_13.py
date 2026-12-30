# Curated by Paata Ivanisvili
# The construction of Section 1.3, literally: smooth compactly supported eta, H_1, u; H_L=H_1-(1+delta)L^{-2}u(./L)(1-eta_2), eta_2=eta; p=2, n=3.
import numpy as np
from scipy.special import ive
from scipy.optimize import minimize
from two_sheets import panels, field, predict
from maximum import search
def step(x): x=np.clip(x,1e-12,1-1e-12); a=np.exp(-1/x); b=np.exp(-1/(1-x)); return a/(a+b)
eta=lambda r:step(2-np.asarray(r,float))*(np.asarray(r)<2)+0.0
def bump(r): r=np.asarray(r,float); return np.where(r<1,np.exp(-1/np.maximum(1-r*r,1e-12)),0)
r0,w0=panels(np.linspace(0,1,41),8); cb=1/np.sum(w0*2*np.pi*r0*bump(r0)); H1=lambda r:cb*bump(r)
def P(f,z,t,R):
    st=np.sqrt(t); r,w=panels(np.unique(np.clip(np.concatenate([np.linspace(0,R,61),z+st*np.linspace(-9,9,37)]),0,R)),8)
    return np.sum(w*f(r)*np.exp(-(r-z)**2/(2*t))*ive(0,r*z/t)*r/t)
delta=.5
print('Curated by Paata Ivanisvili'); print('sup H_1 = %.4f, int eta^2 = %.4f'%(H1(0.),P(lambda r:eta(r)**2,0,1e6,2)*2*np.pi*1e6))
rr,ww=panels(np.linspace(0,2,81),8); E2=np.sum(ww*2*np.pi*rr*eta(rr)**2)
Q=lambda tau:2*tau/E2*(1-(1+delta)*np.sum(w0*2*np.pi*r0*H1(r0)*np.exp(-r0**2/(2*tau)))); ta=np.geomspace(1e-3,3,3000); q=[Q(x) for x in ta]
print('limit: sup Q = %.5f at tau = %.4f'%(max(q),ta[int(np.argmax(q))]))
print('L | S_L/L^2, |z|, t/L^2 at the maximum of q_L | lambda | max Psi, |z\'|, t\' | (|x-z\'|^2/t\')_max on supp eta')
print('(for L=3 the integral of H_L is %.3f > 0: q_L is unbounded; L has to be large)'%(1-(1+delta)*np.sum(w0*2*np.pi*r0*H1(r0)*(1-eta(3*r0)))))
for L in (5,8,16):
    HL=lambda r:H1(r)-(1+delta)*L**-2.*H1(np.asarray(r)/L)*(1-eta(r))
    qL=lambda z,t:2*t*P(HL,z,t,L)/P(lambda r:eta(r)**2,z,t,2)
    G=[(qL(z,t),z,t) for t in L*L*np.geomspace(1e-3,3,60) for z in L*np.linspace(0,1.5,16) if z*z<600*t]; G.sort(reverse=True)
    m=minimize(lambda v:-qL(abs(v[0]),np.exp(v[1])),[G[0][1],np.log(G[0][2])],method='Nelder-Mead',options=dict(xatol=1e-7,fatol=1e-11)); S=-m.fun
    lam=1.1/S; Psi=lambda z,t:lam*P(HL,z,t,L)-P(lambda r:eta(r)**2,z,t,2)/(2*t)
    G=[(Psi(z,t),z,t) for t in L*L*np.geomspace(1e-4,3,80) for z in L*np.linspace(0,1.5,16)]; G.sort(reverse=True)
    k=minimize(lambda v:-Psi(abs(v[0]),np.exp(v[1]))*1e3,[G[0][1],np.log(G[0][2])],method='Nelder-Mead',options=dict(xatol=1e-7,fatol=1e-12)); zz,tt=abs(k.x[0]),np.exp(k.x[1])
    print(L,'| %.5f %.1e %.4f | %.5f | %.3e %.1e %.4f | %.3f'%(S/L**2,abs(m.x[0]),np.exp(m.x[1])/L**2,lam,-k.fun/1e3,zz,tt,(2+zz)**2/tt),flush=True)
    H=lambda r:lam*HL(r)
    for h in (.02,.005) if L in (5,8) else ():
        s=search(h,eta,H,L,tmin=1e-7,tmax=3e3*L,zmax=1.5*L,nt=80,nz=30); v,z,t=s[0]; pts={(round(x[1],3),round(x[2],2)) for x in s if x[0]>v*(1-1e-5)}
        I=field(h,eta,H,t,2,rmax=max(6*np.sqrt(t),L+1),nr=40,nth=120); print('    h=%.3f: max Theta-1 = %.4e = h^2*%.3e at'%(h,v,v/h/h),pts,'I/h = %.5f, first order %.5f'%(I/h,predict(1,eta,t,2)),flush=True)
