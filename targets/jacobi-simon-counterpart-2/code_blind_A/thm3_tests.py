# Theorem 3 and its converse (A=x^4, q=0): exact identity and two-sided comparison
#   d_n = E2(p_n,p_{n+1}) - (1/2) u_{n+1}(u_{n+2}-u_n)^2,  Q_n = V^2+W^4+W^2 y^2+W^2 C^2+C^6
import numpy as np
from common import *
np.set_printoptions(linewidth=170,precision=5)
A=[0,0,0,0,1.0]; rng=np.random.default_rng(5)
def E2(u,v): 
    s=u+v;t=u*v; return .5*(s**3/3+2*t*s-s*s-2*t-2*s-2*np.log(t)+10/3)
def d(p):
    u=p*p; return E2(u[:-2],u[1:-1])-.5*u[1:-1]*(u[2:]-u[:-2])**2
def parts(p):
    y=p-1; W=(y[:-1]+y[1:])/2; C=(y[1:]-y[:-1])/2; V=(W[:-1]+W[1:])/2
    return V,W[:-1],C[:-1],y[1:-1]
def Q(p):
    V,W,C,y=parts(p); return V**2+W**4+W**2*y**2+W**2*C**2+C**6
def tel(p):
    V,W,C,y=parts(p); y0=p-1; Wf=(y0[:-1]+y0[1:])/2
    return 16*(Wf[:-1]**2-Wf[1:]**2)+80/3*(Wf[:-1]**3-Wf[1:]**3)
print('(1) sum of local densities minus sum of d_n for finite perturbations (must vanish):')
for t in range(3):
    M=60; p=np.ones(M); p[20:30]=1+rng.uniform(-.4,.4,10)
    print('   ',H_partial(A,p,np.zeros(M))[-1]-d(p).sum())
print('(2) random p with sup|p-1|=s: (d_n - telescoping)/Q_n, min and max over 10^6 random windows')
for s in (.1,.03,.01,.003):
    lo,hi=9e9,-9e9
    for shape in ('iid','alternating','small V'):
        for rep in range(4):
            if shape=='iid': y=rng.uniform(-1,1,(3,250000))
            elif shape=='alternating':
                c=rng.uniform(-1,1,250000); y=np.stack([c,-c*(1+.3*rng.normal(size=c.size)),c*(1+.3*rng.normal(size=c.size))])
            else:
                c=rng.uniform(-1,1,250000); w=rng.normal(size=c.size)*rng.choice([s,s*s],size=c.size); y0=c; y1=-c+2*w
                v=rng.normal(size=c.size)*rng.choice([0,s,s*s],size=c.size)*w; y=np.stack([y0,y1,4*v-2*y1-y0])
            y=s*y/np.maximum(1,np.abs(y).max(0)); p=1+y
            u=p*p; dd=E2(u[0],u[1])-.5*u[1]*(u[2]-u[0])**2
            W0=(y[0]+y[1])/2;W1=(y[1]+y[2])/2;V=(W0+W1)/2;C=(y[1]-y[0])/2
            r=(dd-16*(W0**2-W1**2)-80/3*(W0**3-W1**3))
            q=V**2+W0**4+W0**2*y[1]**2+W0**2*C**2+C**6
            ok=q>1e-11   # double precision
            if ok.any():
                x=(r/np.maximum(q,1e-300))[ok]; lo=min(lo,x.min()); hi=max(hi,x.max())
    print(f'    s={s}: [{lo:.3f},{hi:.3f}]')
print('(3) p_n = 1+(-1)^n .3 n^-g cos(n^b): growth exponents of S_K, and of sum(V^2), sum(y^6)')
n=np.arange(1,400001,dtype=float); sg=np.where(np.arange(1,400001)%2==0,1.,-1.)
for g,b in ((.2,.3),(.2,.6),(.2,.8),(.12,.3),(.12,.5),(.25,.9),(.3,.85)):
    p=1+.3*sg*n**-g*np.cos(n**b); S=np.cumsum(d(p)); V,W,C,y=parts(p); sv=np.cumsum(V**2); s6=np.cumsum(y**6)
    K=[1000,10000,100000,399000]
    print(f'    g={g} b={b}: S_K {np.array([S[k] for k in K])}  32 sum V^2 {np.array([32*sv[k] for k in K])}  4 sum y^6 {np.array([4*s6[k] for k in K])}',
          ' predicted: V in l2:',2*(g+2-2*b)>1 and 2*g+4*(1-b)>1,' y in l6:',6*g>1)
