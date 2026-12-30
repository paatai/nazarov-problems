# Curated by Paata Ivanisvili
# Mean field estimate by Monte Carlo. Piece: P={r omega: omega in a spherical cap of angle th0 in S^{s-1}}, density f(r): c1 for a<r<r1, 1 for r1<r<b
# (b from E_gamma f(|x|)(|x|^2-s)=0).  T=J+MF, J=int M dtau/tau, M(tau)=-E[x.g (c(x+sqrt(tau)g)-c(x))], MF isotropic in R^d.
import numpy as np, sys
from scipy.special import ive, gammaln, gammainc
from scipy.optimize import brentq
rng=np.random.default_rng(1)
def radial(s,c1,a,r1):
    G=lambda R:gammainc(s/2,R*R/2); G2=lambda R:s*gammainc(s/2+1,R*R/2)
    mom=lambda b:c1*(G2(r1)-G2(a)-s*(G(r1)-G(a)))+(G2(b)-G2(r1)-s*(G(b)-G(r1)))
    if mom(12+np.sqrt(s))<0: return None
    lo=max(r1,np.sqrt(s))
    if mom(lo)>0: return None
    b=brentq(mom,lo,12+np.sqrt(s)); return b,c1*(G(r1)-G(a))+G(b)-G(r1)
def capfrac(s,th0):
    t=np.linspace(0,np.pi,20001); d=np.sin(t)**(s-2); cs=np.cumsum(d); return np.interp(th0,t,cs)/cs[-1]
def sample(s,th0,c1,a,r1,b,n):
    r=np.linspace(a,b,4001); r=0.5*(r[1:]+r[:-1]); w=np.exp((s-1)*np.log(np.maximum(r,1e-9))-r*r/2-((s-1)/2*np.log(s-1)-(s-1)/2))*np.where(r<r1,c1,1.0)
    cd=np.cumsum(w); u=(np.arange(n)+rng.random(n))/n; rng.shuffle(u); R=np.interp(u*cd[-1],cd,r)
    t=np.linspace(0,th0,4001); t=0.5*(t[1:]+t[:-1]); d=np.sin(t)**(s-2); cd=np.cumsum(d); u=(np.arange(n)+rng.random(n))/n; rng.shuffle(u); th=np.interp(u*cd[-1],cd,t)
    return R,th
def Jself(s,th0,c1,a,r1,b,n=60000,L=np.arange(-12,3.01,0.5)):
    R,th=sample(s,th0,c1,a,r1,b,n)
    x1=R*np.cos(th); u1=R*np.sin(th); cx=np.where(R<r1,c1,1.0)
    out=[];er=[]
    ct=np.cos(th0)
    for l in L:
        st=np.exp(l/2)
        g1=rng.normal(size=n); g2=rng.normal(size=n); chi=rng.chisquare(s-2,size=n)
        v=0
        for sg in (1,-1):
            y1=x1+sg*st*g1; y2=u1+sg*st*g2; yy=np.sqrt(y1*y1+y2*y2+st*st*chi)
            cy=np.where((y1>ct*yy)&(yy>a)&(yy<b),np.where(yy<r1,c1,1.0),0.0)
            v=v-0.5*sg*(x1*g1+u1*g2)*(cy-0*cx)
        out.append(v.mean()); er.append(v.std()/np.sqrt(n))
    out=np.array(out); dl=L[1]-L[0]
    return out.sum()*dl, np.sqrt(np.sum(np.array(er)**2))*dl, out
def MF(s,d,R,nb=120):
    h,e=np.histogram(R,bins=nb,density=False); p=h/h.sum(); rm=0.5*(e[1:]+e[:-1]); nd=d/2-1
    a=rm[:,None];b=rm[None,:]; val=0
    for l in np.arange(-3,7,0.05):
        t=np.exp(l); z=a*b/t
        lg=gammaln(d/2)+nd*np.log(2/z)+z+b*b/2-(a*a+b*b)/(2*t)-0.5*(s+1)*l
        val+=np.sum(p[:,None]*p[None,:]*np.exp(lg)*(a*a*ive(nd,z)-a*b*ive(nd+1,z)))*0.05
    return val
if __name__=="__main__":
    s=int(sys.argv[1]); ds=[int(v) for v in sys.argv[2].split(',')]
    res=[]
    for deg in (20,25,30,35,40,50):
        for c1 in (0.3,0.45,0.6,0.8,1.0):
            for r1 in (np.sqrt(s)-0.8,np.sqrt(s)-0.5,np.sqrt(s)-0.2):
                for a in (np.sqrt(s)-2.5,np.sqrt(s)-1.3):
                    if a>=r1: continue
                    q=radial(s,c1,a,r1)
                    if q is None: continue
                    b,mr=q; th0=np.deg2rad(deg)
                    J,er,_=Jself(s,th0,c1,a,r1,b,n=20000)
                    R,_=sample(s,th0,c1,a,r1,b,20000)
                    mf=[MF(s,d,R,60) for d in ds]
                    res.append((J+mf[-1],deg,c1,r1,a,b,J,er,1/(mr*capfrac(s,th0)))+tuple(mf))
    res.sort()
    print('s',s,'d',ds,'  columns: T(last d) deg c1 r1 a b J err N | MF(d)')
    for r in res[:7]: print(' '.join('%.4g'%v for v in r))
