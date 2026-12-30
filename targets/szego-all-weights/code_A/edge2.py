# Curated by Paata Ivanisvili
# A=(2-x)^2 (k=1): equation 5(conj(l)-q0)=K(l)(p1^2+|l-q0|^2), l in C_+ or l=b>2 real (then a mass at b).
# Test of Proposition II.9 including eigenvalues of the minimizers.
import numpy as np
from line_lib import *
from scipy.optimize import brentq
Wt=Weight([2.0,2.0]); nb=Wt.nubar
def Kz(z): return 5*z-4*z*z+z**3
def zeta(l):
    s=np.sqrt(l*l-4+0j); z=(l-s)/2
    return z if abs(z)<1 else (l+s)/2
def phiint(a,b):   # int_a^b (x-2)^2 sqrt(x^2-4) dx, 2<=a<b
    if b<=a: return 0.0
    X,W=np.polynomial.legendre.leggauss(40); u0,u1=np.sqrt(a-2),np.sqrt(b-2)
    u=(u0+u1)/2+(u1-u0)/2*X; return ((u1-u0)/2*W*u**4*u*np.sqrt(4+u*u)*2*u).sum()
def solve(q,p):
    """returns r,lambda(or b),tau"""
    f=lambda b:5*(b-q)-Kz((b-np.sqrt(b*b-4))/2)*(p*p+(b-q)**2)
    # real candidate b>=2 with mass tau>=0
    bs=2+np.concatenate([[0],np.geomspace(1e-12,1.0,400)]); v=[f(b) for b in bs]
    for i in range(len(bs)-1):
        if v[i]*v[i+1]<=0:
            b=brentq(f,bs[i],bs[i+1],xtol=1e-15) if v[i]*v[i+1]<0 else (bs[i] if v[i]==0 else bs[i+1])
            r=5/(p*p+(b-q)**2); tau=1-(Wt.nu/(r*(Wt.x-b)**2)).sum()
            if tau>=-1e-12: return r,b,max(tau,0.0)
    # complex solution: Newton in (Re l, Im l) from several starts
    F=lambda l:5*(np.conj(l)-q)-Kz(zeta(l))*(p*p+abs(l-q)**2)
    best=None
    for rad in (3,1,.3,.1,.03,.01,.003,1e-3,3e-4,1e-4):
        for an in np.linspace(0.05,3.1,14):
            l=2+rad*np.exp(1j*an)
            for it in range(60):
                h=1e-7*max(abs(l-2),1e-9); F0=F(l)
                a=(F(l+h)-F0)/h; b=(F(l+1j*h)-F0)/h
                J=np.array([[a.real,b.real],[a.imag,b.imag]])
                try: st=np.linalg.solve(J,-np.array([F0.real,F0.imag]))
                except Exception: break
                t=1.0
                while t>1e-6 and (l+t*(st[0]+1j*st[1])).imag<=0: t/=2
                l=l+t*(st[0]+1j*st[1])
                if abs(st[0])+abs(st[1])<1e-14*max(1,abs(l)): break
            if l.imag>1e-12 and abs(F(l))<1e-11:
                r=5/(p*p+abs(l-q)**2)
                if abs((Wt.nu/(r*abs(Wt.x-l)**2)).sum()-1)<1e-7: return r,l,0.0
    return None
def data(sol):
    r,l,tau=sol; R=r*np.abs(Wt.x-l)**2
    c=np.array([(Wt.x**j*Wt.nu/R).sum()+(tau*l**j if tau>0 else 0) for j in range(5)]).real
    V=(np.log(R/Wt.Ax)*Wt.nu).sum(); y=data_from_moments(c)[2:]
    g=0.0
    if tau>0:   # zero a of m below b : m(x)=int dsigma/(t-x)
        m=lambda x:(Wt.nu/R/(Wt.x-x)).sum()+tau/(l-x)
        if l>2+1e-13:
            a=2.0
            if m(2+1e-13*(1))<0: a=brentq(m,2+1e-13,l-1e-15*l if l-2>1e-9 else l*(1-1e-16),xtol=1e-16)
            g=phiint(a,l)
    return V,y,g
rng=np.random.default_rng(5)
if __name__=="__main__":
  for eps in (0.2,0.14,0.1):
    rat=[];lo=[];ng=0;up=[];cmp=[]
    for _ in range(60):
        h=eps*rng.uniform(0.3,1); v0,v1=h*h*rng.normal(),h**3*rng.normal()   # KdV scaling of the slow wave
        # sequence x_j close to a slowly varying one: x1=q0, x2=2(p1-1), next pair
        x1=v0; x2=v0+v1; x3=x2+v1+h**4*rng.normal(); x4=2*x3-x2+h**4*rng.normal()
        w=np.array([x1,1+x2/2,x3,1+x4/2]); S=solve(w[0],w[1]); S1=solve(w[2],w[3])
        if S is None or S1 is None: continue
        V,y,g=data(S); V1,y1,g1=data(S1); e=tlocal(Wt,w)+V1-V; dy2=np.sum((w[2:]-y)**2)
        rat.append(e/(dy2+g)); lo.append(e/dy2); ng+=(g>0); 
        if g1>1e-14: cmp.append(g1/e)
        up.append((e-g)/dy2)
    print(eps,len(rat),"states with eigenvalue:",ng," e/(|y-Psi|^2+g) in [%.3f,%.3f]"%(min(rat),max(rat))," (e-g)/|y-Psi|^2 <= %.3f"%max(up)," g(s')/e<=",max(cmp) if cmp else None)
