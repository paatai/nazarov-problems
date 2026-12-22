# Curated by Paata Ivanisvili
"""Theorem 1.3 on an explicit example with large positive jumps of hu.

u(x)=sum a_i Phi_0((x-t_i)/r_i), Phi_0(x)=(1/2)log(1+x^-2), has (hu)'=sum a_i (pi delta_{t_i} - r_i/(r_i^2+(x-t_i)^2)) >= -sum a_i/r_i.
All functions of the proof are explicit: A, n, s, and f=(-1)^n exp(-v-hs) exp(i pi sigma x).  We compare
  (1) w=v+hs, with hs computed as a principal value from s, and
  (2) -log|F|, F(x)=prod (1-x/tau_l)^{m_l} over the points tau_l where n jumps by m_l (F has type pi sigma by construction).
Their difference must be constant; this checks (3.1), (3.2), the signs and the claim about the spectrum at the same time.
Then the bound (3.3) and the exponents in (b) are tested.
"""
import numpy as np
sig=1.0; M=1; K=M+6
t0=np.array([-3.3,1.2,6.1]); a=np.array([2.6,1.9,0.7]); r=np.array([9.,7.,5.])
eta=np.sum(a/r); R=K/(np.pi*sig-eta)*1.02
print('eta=%.3f  pi sigma=%.3f  R=%.2f'%(eta,np.pi*sig,R))
u=lambda x: sum(.5*ai*np.log1p((ri/(x-ti))**2) for ai,ti,ri in zip(a,t0,r))
v=lambda x: u(x)+.5*K*np.log1p((x/R)**2)
def A(x): return np.pi*sig*x+sum(ai*(np.pi*(x>=ti)-np.arctan((x-ti)/ri)) for ai,ti,ri in zip(a,t0,r))-K*np.arctan(x/R)+.37
# jump points of n=floor(A/pi)
def zeros(T):
    out=[]; g=np.unique(np.r_[np.linspace(-T,T,int(40*T)+1),t0])
    for lo,hi in zip(g[:-1],g[1:]):
        Al=A(np.nextafter(lo,hi)); Ah=A(np.nextafter(hi,lo))
        k0=int(np.floor(Al/np.pi)); k1=int(np.floor(Ah/np.pi))
        for k in range(k0+1,k1+1):
            p,q=lo,hi
            for _ in range(60):
                m=.5*(p+q)
                if A(m)<k*np.pi: p=m
                else: q=m
            out.append((.5*(p+q),1))
    for ti in t0:
        m=int(np.floor(A(ti)/np.pi)-np.floor(A(np.nextafter(ti,-1e9))/np.pi))
        if m: out.append((ti,m))
    return sorted(out)
Z=zeros(1500.); tau=np.array([z[0] for z in Z]); m=np.array([z[1] for z in Z])
print('jumps of n at the spikes:',[(z[0],z[1]) for z in Z if z[0] in t0],' minimal gap of A: nondecreasing', bool(np.min(np.diff(A(np.linspace(-60,60,200001))))>-1e-9))
def logF(x):
    x=np.atleast_1d(x); s=np.zeros_like(x)
    for tt,mm in zip(tau,m): s+=mm*np.log(np.abs(1-x/tt))
    # tail: zeros near +-(l+c)/sigma beyond T
    T=1500.; cp=(tau[-1]*sig)%1; 
    lp=np.arange(1,400001); tp=tau[-1]+lp/sig; tm=tau[0]-lp/sig
    s1=np.sum(1/tp+1/tm); s2=np.sum(1/tp**2+1/tm**2)
    return s-x*s1-.5*x*x*s2
def hs(x,T=400.,h=2e-3):
    """principal value; between consecutive breakpoints s is smooth"""
    br=np.unique(np.r_[-T,tau[(np.abs(tau)<T)],t0,x,T]); tot=0.
    n=lambda y: np.floor(A(y)/np.pi)
    gx,gw=np.polynomial.legendre.leggauss(24)
    sx=float(A(x)-np.pi*np.floor(A(x)/np.pi)-np.pi/2)
    for lo,hi in zip(br[:-1],br[1:]):
        mid=.5*(lo+hi); nn=np.floor(A(mid)/np.pi); y=mid+.5*(hi-lo)*gx; sy=A(y)-np.pi*nn-np.pi/2
        near=(abs(lo-x)<1e-12 or abs(hi-x)<1e-12)
        tot+=.5*(hi-lo)*np.sum(gw*sy*y/(1+y*y))
        if near: tot+=.5*(hi-lo)*np.sum(gw*(sy-sx)/(x-y))
        else: tot+=.5*(hi-lo)*np.sum(gw*sy/(x-y))
    # p.v. of sx/(x-y) over the two neighbouring intervals
    i=int(np.argmin(np.abs(br-x))); tot+=sx*np.log((x-br[i-1])/(br[i+1]-x))
    return tot/np.pi
xs=np.array([-11.37,-4.4,-3.1,-1.03,0.51,2.24,3.3,5.77,8.18,13.4,21.9])
w1=np.array([float(v(x))+hs(x) for x in xs]); w2=-logF(xs); d=w1-w2
print('w+log|F| (must be constant): spread %.1e, values'%(d.max()-d.min()),np.round(d,5))
c=np.mean(d)
# (3.3): log|f| <= C - (M+2) log(2+|x|) - P_eps*u ;   P_eps*Phi_0(./r)= (1/2) log(((r+eps)^2+x^2)/(eps^2+x^2))
Pu=lambda x,e: sum(.5*ai*np.log(((ri+e)**2+(x-ti)**2)/(e*e+(x-ti)**2)) for ai,ti,ri in zip(a,t0,r))
for e in (1.,.1,.01):
    row=[]
    for lo,hi in ((0,5),(5,20),(20,60),(60,120)):
        x=np.r_[np.linspace(lo,hi,1501),-np.linspace(lo,hi,1501)]+1e-7; g=logF(x)-c+Pu(x,e)+(M+2)*np.log(2+np.abs(x)); row.append(g.max())
    print('eps=%5.2f  max of log|f|+P_eps*u+(M+2)log(2+|x|) on |x| in [0,5],[5,20],[20,60],[60,120]:'%e,np.round(row,2))
x=np.linspace(-3.3-1e-3,-3.3+1e-3,7)[[0,1,2,4,5,6]]
print('without averaging: max near the first spike of log|f|+u =',np.round((logF(x)-c+u(x)).max(),2),'(unbounded as x->t_1 iff a_1 is not an integer)')
mult={z[0]:z[1] for z in Z}
print('(b): near t_i the integrand is |x-t_i|^{-(p theta a_i-p m_i)}, m_i=order of the zero of f; for p=1, theta -> 1 the exponents are',[round(float(ai-mult.get(ti,0)),3) for ai,ti in zip(a,t0)],'< 1')
