# exploration: lower bound  A >= min_{h'} [2 rho0 log(h'/(2rho0)) + lambda(h') E(h')],  lambda = min over inscribed arcs (k=1,2 vertices, circle arcs in between) of g/e
import numpy as np
M0=np.sqrt(np.pi**2/4-1)
def m_of(d):
    h=np.sqrt(np.pi**2/4-d*d)
    if h>=np.pi/2: return 0.
    lo,hi=0,np.pi/2
    for _ in range(50):
        m=(lo+hi)/2
        if m+np.cos(m)<np.pi/2/h: lo=m
        else: hi=m
    return h*np.sin(lo)
def Lam(a,b):
    d=b-a; return np.where(np.abs(d)>1e-6*(a+b),(np.log(b)-np.log(a))/np.where(d==0,1,d),2/(a+b))
def corners(r0,h,M=M0):
    # intersection of circle with Y=h(1+X/r0) and Y=h(X/r0-1), first quadrant
    s=h/r0
    A=1+s*s; Xv=(-h*s+np.sqrt(h*h*s*s-A*(h*h-M*M)))/A if M>h else np.nan
    Xp=(h*s+np.sqrt(h*h*s*s-A*(h*h-M*M)))/A
    return np.arctan2(h*(1+Xv/r0),Xv),np.arctan2(max(h*(Xp/r0-1),1e-9),Xp)
def lam(r0,h,n=120,M=M0):
    aV,aP=corners(r0,h,M); al=np.linspace(max(aP,.02),aV,n); X,Y=M*np.cos(al),M*np.sin(al)
    c0=np.hypot(r0,h)
    # k vertices between al[i]<=al[j]: chord for the gain, circle arc for the length
    A1=r0*np.log(Y/(2*r0)); A3=(X*h-0*Y)*Lam(Y,h); L1=np.hypot(X-r0,Y); L3=np.hypot(X,Y-h)
    I,J=np.meshgrid(np.arange(n),np.arange(n),indexing='ij'); ok=J>=I
    A2=(X[I]*Y[J]-X[J]*Y[I])*Lam(Y[I],Y[J]); L2=M*(al[J]-al[I])
    g=A1[I]+A2+A3[J]-r0*np.log(h/(2*r0)); e=L1[I]+L2+L3[J]-c0
    q=np.where(ok&(e>1e-9),g/np.maximum(e,1e-9),np.inf); k=np.argmin(q); i,j=np.unravel_index(k,q.shape)
    q1=np.diag(q); 
    return q[i,j],al[i],al[j],e[i,j],q1.min()
def bound(r0,nh=60,M=M0,mm=None):
    h1=min(np.sqrt(np.pi**2/4-r0**2),M-1e-6); h0=max(.57,m_of(r0)) if mm is None else mm
    best=None
    for h in np.linspace(h0,h1,nh):
        if h>=M: continue
        l,a,b,e,l1=lam(r0,h,M=M); E=np.pi-2*np.hypot(r0,h); v=2*r0*np.log(h/(2*r0))+l*E
        if best is None or v<best[0]: best=(v,h,l,a,b,e,E)
    return best
if __name__=='__main__':
    for r0 in (.57,.6,.7,.8,.9,.95,1.,1.03,1.06,1.1,1.13,1.16,1.2,1.21):
        b=bound(r0); rh=2*r0*np.log(np.sqrt(np.pi**2/4-r0**2)/(2*r0))
        print(f'{r0:.2f} rhombus {rh:.4f}  bound {b[0]:.4f} diff {b[0]-rh:.3f} at h={b[1]:.3f} lam={b[2]:.3f} angles {np.degrees(b[3]):.1f},{np.degrees(b[4]):.1f} e={b[5]:.3f} E={b[6]:.3f}  m={m_of(r0):.3f}',flush=True)
