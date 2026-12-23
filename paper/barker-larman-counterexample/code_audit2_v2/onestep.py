# Curated by Paata Ivanisvili
# Independent numerical check of Lemmas 11.3, 11.4, 11.5 in the printed form.
import numpy as np, sys, time
from fractions import Fraction as F
from formal import formal, SIN
kap=F(3,2)                      # e(t)=t+kap t^2
k1=4/3*float(kap)
A0=1.5; eta0=np.arcsin(np.tanh(A0)); xi1=2.0; A1=np.arctanh(np.sin(eta0)/np.cosh(xi1))
def e1(t): return t+float(kap)*t*t
def e2(t): return t-float(kap)*t*t
def e1p(t): return 1+2*float(kap)*t
def e2p(t): return 1-2*float(kap)*t
ee=[None,e1,e2]; eep=[None,e1p,e2p]
class Setup:
    def __init__(s,eps,M):
        s.eps=eps; s.M=M; s.X=formal(M,[F(0),F(1),kap])
        # V/sin as Laurent coefficients
        s.vs={}; s.v={}
        for i,x in enumerate(s.X):
            for k,c in x.d.items(): s.v[k]=s.v.get(k,0)+eps**(i+1)*complex(float(c[0]),float(c[1]))
            for k,c in x.divsin().d.items(): s.vs[k]=s.vs.get(k,0)+eps**(i+1)*complex(float(c[0]),float(c[1]))
        s.nu=sum(1j*k*c for k,c in s.v.items()).real
        s.H1=eta0/s.nu; s.Delta=0.5*k1*(A0+A1); s.H2=s.H1-s.Delta
    def V(s,th,i):      # V_1=V, V_2(th)=-V(-th)
        sg=1 if i==1 else -1
        Z=np.exp(1j*sg*th); r=0
        ks=sorted(s.v); 
        for k in ks: r=r+s.v[k]*Z**k
        return sg*r
    def ratio(s,xi,i):  # V_i(Theta)/sin(Theta) ; Theta=2 arctan e^xi, e^{i Theta}=(1+i t)/(1-i t), t=e^xi
        th=Theta(xi); sg=1 if i==1 else -1
        Z=np.exp(1j*sg*th); r=0
        for k in sorted(s.vs): r=r+s.vs[k]*Z**k
        return r
    def flowxi(s,xi,tau,i,n=4):   # xi' = V_i/sin , time tau (array ok), RK4 with n steps, slow variable
        h=tau/n
        for _ in range(n):
            a=s.ratio(xi,i); b=s.ratio(xi+h/2*a,i); c=s.ratio(xi+h/2*b,i); d=s.ratio(xi+h*c,i)
            xi=xi+h/6*(a+2*b+2*c+d)
        return xi
    def T(s,th,sgn,n=6):          # time +-1 map of V
        h=sgn/n; y=th.copy()
        for _ in range(n):
            a=s.V(y,1); b=s.V(y+h/2*a,1); c=s.V(y+h/2*b,1); d=s.V(y+h*c,1)
            y=y+h/6*(a+2*b+2*c+d)
        return y
    def E(s,th): return e1(s.T(th,1)-th)-e1(th-s.T(th,-1))
    def w0(s,th): return 0.5*(s.E(th)+s.E(th+np.pi))
    def wbar(s,th): return 0.5*(s.E(th)-s.E(th+np.pi))
    def xi0(s,i,fr,h,X):
        """xi_i^0(n+fr-ih), n=-X..X, array (2X+1,len(fr))"""
        nst=max(8,int(h))
        x0=s.flowxi(np.array([0j]),-1j*h,i,n=4*nst)       # at -ih
        base=s.flowxi(np.repeat(x0,len(fr)),np.asarray(fr,dtype=complex),i,n=4)
        out=np.empty((2*X+1,len(fr)),complex); out[X]=base
        c=base
        for n in range(1,X+1):
            c=s.flowxi(c,1.0,i,n=5); out[X+n]=c
        c=base
        for n in range(1,X+1):
            c=s.flowxi(c,-1.0,i,n=5); out[X-n]=c
        return out
def Theta(xi): # stable for large |Re xi|
    r=np.where(xi.real<=0,2*np.arctan(np.exp(np.minimum(xi.real,0)+1j*xi.imag)),
               np.pi-2*np.arctan(np.exp(-np.maximum(xi.real,0)-1j*xi.imag)))
    return r
if __name__=='__main__':
    print('eta0',eta0,'xi1',xi1,'A0',A0,'A1',A1,'kappa1(A0-A1)',k1*(A0-A1))
    # ---- Lemma 11.3 (c): time shift
    for eps in (0.04,0.02,0.01):
        s=Setup(eps,3)
        # x1 on several complex points, theta=S_1(x1), solve for x2 by Newton
        rng=np.random.default_rng(0)
        x1=(rng.uniform(-2.5,2.5,60)+1j*rng.uniform(-eta0,eta0,60))/s.nu
        def S(x,i):
            xi=s.flowxi(np.zeros_like(x),x,i,n=400); return xi
        th=Theta(S(x1,1)); x2=x1-k1*(th-np.pi/2)
        for _ in range(6):
            xx=S(x2,2); f=Theta(xx)-th; x2=x2-f/(s.ratio(xx,2)/np.cosh(xx))
        d=x1-x2-k1*(th-np.pi/2)
        print('eps',eps,'nu',round(s.nu,8),'residual S2(x2)-theta',abs(Theta(S(x2,2))-th).max(),' max|x1-x2-k1(th-pi/2)|/eps =',abs(d).max()/eps)
        # (11.16)
        a=np.array([xi1/s.nu+0.5-1j*s.H1]); b=np.array([0.5-1j*s.H2])
        for (x,i,j,nm,Hs) in ((a,1,2,'black arc in 2nd plane, below strip by',s.H2),(b,2,1,'white arc in 1st plane, below strip by',s.H1)):
            t=Theta(S(x,i)); y=x+(-1 if i==1 else 1)*k1*(t-np.pi/2)
            for _ in range(8):
                xx=S(y,j); y=y-(Theta(xx)-t)/(s.ratio(xx,j)/np.cosh(xx))
            print('   ',nm,(-y.imag-Hs)[0],' predicted',0.5*k1*(A0-A1))
