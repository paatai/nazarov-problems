# Curated by Paata Ivanisvili
# Test of Lemma 3.6 in the notation of the paper: hat L_l(xi) = int_0^inf P_l(t,1) t^z dt/t, z = -1-vt-i xi, against -C_0 N_l(xi/2).
# P_l(.,1): Funk-Hecke coefficient of P(t w,w') = E(t w-w')-E(w')+t w.K_{s'}(w'), computed by quadrature. No proof uses this.
import numpy as np
from scipy.special import loggamma, gamma, eval_gegenbauer
def leg(a,b,n=60):
    x,w=np.polynomial.legendre.leggauss(n); return (b-a)/2*x+(b+a)/2,(b-a)/2*w
# angle nodes, refined geometrically at 0
th=[];wt=[]
e=[0]+list(np.pi*2.0**-np.arange(40,-1,-1))
for a,b in zip(e[:-1],e[1:]):
    x,w=leg(a,b,24); th.append(x); wt.append(w)
th=np.concatenate(th); wt=np.concatenate(wt); c=np.cos(th)
def Pl(l,t,d,sp):
    Sd=2*np.pi**((d-1)/2)/gamma((d-1)/2)               # measure of the sphere S^{d-2}
    lam=(d-2)/2; Y=eval_gegenbauer(l,lam,c)/eval_gegenbauer(l,lam,1.0)
    r2=(t[:,None]-1)**2+4*t[:,None]*np.sin(th/2)**2
    E=-(r2**((1-sp)/2))/(sp-1)
    small=t<0.02
    v=E+1/(sp-1)+t[:,None]*c
    if small.any():                                     # Taylor polynomial of degree 2..5 in t for small t
        from numpy.polynomial import polynomial as Po
        tt=t[small][:,None]; q=-2*tt*c+tt*tt; al=(1-sp)/2; bi=1; S=0*q; 
        for k in range(1,9):
            bi=bi*(al-k+1)/k; S=S+bi*(q**k if k>1 else tt*tt)
        v[small]=-S/(sp-1)
    return Sd*(v*Y*np.sin(th)**(d-2)*wt).sum(1)
def test(d,s,vt,l,xi):
    sp=s-2*vt; T=[];Wt=[]
    for a,b in [(-60/ (1-vt)*0-40,-12),(-12,-3),(-3,-.7)]:
        for k in range(12): x,w=leg(a+(b-a)*k/12,a+(b-a)*(k+1)/12,24); T.append(x); Wt.append(w)
    for sg in (-1,1):
        g=[0]+list(.7*2.0**-np.arange(30,-1,-1))
        for a,b in zip(g[:-1],g[1:]): x,w=leg(a,b,24); T.append(sg*x); Wt.append(w)
    U=30.0
    for k in range(30): x,w=leg(.7+(U-.7)*k/30,.7+(U-.7)*(k+1)/30,24); T.append(x); Wt.append(w)
    u=np.concatenate(T); w=np.concatenate(Wt); z=-1-vt-1j*xi
    P=Pl(l,np.exp(u),d,sp); I=(P*np.exp(z*u)*w).sum()
    if l==1: I+=(2*np.pi**(d/2)/gamma(d/2)/d)*(-np.exp((1+z)*U)/(1+z))       # tail of the linear term
    a=(s+1)/2; p=(l-1-vt)/2; q=(l+d-s+vt)/2; y=xi/2
    lg=loggamma
    N=np.exp(lg(p+a+1j*y)+lg(p-1j*y)-lg(q+a+1j*y)-lg(q-1j*y))
    C0=np.pi**(d/2)*gamma((d+1-sp)/2)/((sp-1)*gamma((sp-1)/2))
    return I,-C0*N
m=0
for d,s,vt,l,xi in [(3,2,.02,0,1.3),(3,2,.02,1,1.3),(3,2,.02,2,.7),(4,2,.05,0,.6),(4,2,.05,1,2.1),(4,2,.05,3,1.7),(5,3,.1,0,2.),(5,3,.1,1,1.1),(5,3,.1,2,1.),(4,1.5,.03,0,1.5),(4,1.5,.03,1,.9),(6,2.5,.04,2,3.)]:
    I,J=test(d,s,vt,l,xi); r=abs(I-J)/abs(J); m=max(m,r); print(d,s,vt,l,xi,np.round(I,7),np.round(J,7),'rel. error %.1e'%r)
print('largest relative error %.1e'%m)
