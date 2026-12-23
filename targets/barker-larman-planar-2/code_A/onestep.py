# Curated by Paata Ivanisvili
# one correction stage near the hyperbolic point: incoming curve (sign s), outgoing curve (sign -s) prescribed by b
from mpmath import mp, mpf, tan, sin, cos, pi, exp, log, asinh, atan, quad, findroot, linspace
import sys
mp.dps=60
delta=mpf(sys.argv[1]); zs=mpf(sys.argv[2]); eps=mpf(10)**(-int(sys.argv[3])); sg=int(sys.argv[4]) if len(sys.argv)>4 else 1
kap=2*asinh(delta); lam=exp(-kap)
def K(t,s): return tan(t/2+pi/4)-1 if s>0 else 1-tan(-t/2+pi/4)
def Ki(p,s): return 2*atan(1+p)-pi/2 if s>0 else -(2*atan(1-p)-pi/2)
phi0=lambda y: delta**2*sin(4*y)
# Taylor coefficients of cal Y_s by iteration on truncated power series
N=26
def mul(a,b): return [sum(a[i]*b[k-i] for i in range(k+1)) for k in range(N+1)]
def comp(c,a):
    r=[mpf(0)]*(N+1)
    for ck in reversed(c): r=mul(r,a); r[0]+=ck
    return r
from mpmath import taylor
TK={s:taylor(lambda t:K(t,s),0,N) for s in(1,-1)}; Tphi=taylor(phi0,0,N)
def series(s):
    c=[mpf(0)]*(N+1); c[1]=mpf(1)
    for it in range(2,N+1):
        A=[c[k]*lam**(2*k)-c[k]*lam**k for k in range(N+1)]; B=[c[k]*lam**k-c[k] for k in range(N+1)]; L=[c[k]*lam**k for k in range(N+1)]
        a=comp(TK[s],A); b=comp(TK[s],B); f=comp(Tphi,L); k=it; d=(1-lam**(k-1))*(1-lam**(k+1)); c[k]-=(a[k]-b[k]-f[k])/d
    return c
C={s:series(s) for s in(1,-1)}
def ev(c,z):
    r=mpf(0)
    for ck in reversed(c): r=r*z+ck
    return r
def Y(x,s): return ev(C[s],exp(-kap*x))
def dY(x,s): z=exp(-kap*x); return -kap*z*ev([ (k+1)*C[s][k+1] for k in range(N)]+[mpf(0)],z)
def Xi(y,s):   # inverse of Y
    z=y
    for _ in range(60):
        dz=(ev(C[s],z)-y)/ev([(k+1)*C[s][k+1] for k in range(N)]+[mpf(0)],z); z-=dz
        if abs(dz)<mpf(10)**(-55)*abs(z): break
    return -log(z)/kap
X0=-log(zs)/kap
print('kappa',mp.nstr(kap,6),'check invariance',mp.nstr(K(Y(X0+1,sg)-Y(X0,sg),sg)-K(Y(X0,sg)-Y(X0-1,sg),sg)-phi0(Y(X0,sg)),3))
psi=lambda x: Xi(Y(x,sg),-sg)
a1=lambda x: psi(x+1)-psi(x)-1
print('a1/(kappa zeta)',[mp.nstr(a1(X0+t)/(kap*exp(-kap*(X0+t))),6) for t in(0,1,2)])
# partition of unity: chi(s)=B(s)-B(s-1), B smooth step
from mpmath import mpf as m
def h(t): return exp(-1/t) if t>0 else mpf(0)
def step(t): return h(t)/(h(t)+h(1-t))
w=mpf('0.8')
def chi(s): return step((s+w/2)/w)-step((s-1+w/2)/w)      # support [-0.4,1.4], sum over integer shifts = 1
E=lambda x: eps*(cos(2*pi*x)+mpf('0.3')*sin(4*pi*x))       # incoming potential deviation, periodic
dE=lambda x: eps*(-2*pi*sin(2*pi*x)+mpf('1.2')*pi*cos(4*pi*x))
xs=X0+mpf('0.6')
num=quad(lambda s: chi(s-xs)*E(s)/a1(s+4),linspace(xs-w/2,xs+1+w/2,7)); den=quad(lambda s: chi(s-xs)/a1(s+4),linspace(xs-w/2,xs+1+w/2,7)); c=-num/den
def dbh(s):  # b-hat'(s), supported in s-5 in supp chi
    t=s-5; return chi(t-xs)*(E(t)+c)/a1(t+4) if xs-w/2<t<xs+1+w/2 else mpf(0)
def beta(y): s=Xi(y,-sg); d=dbh(s); return d/dY(s,-sg) if d!=0 else mpf(0)
def w0(y,s): x=Xi(y,s); return K(y-Y(x-1,s),s)
def wout(y): return w0(y,-sg)+beta(y)
def phi(y):
    # N^{-1} z = z - K^{-1}(wout(z)); solve N^{-1}z=y for z, then phi=wout(z)-wout(y)
    s=Xi(y,-sg); z=Y(s+1,-sg)
    F=lambda z: z-Ki(wout(z),-sg)-y
    z1=z; 
    for _ in range(40):
        e=F(z1); d=(F(z1*(1+mpf(10)**-25))-e)/(z1*mpf(10)**-25); dz=e/d; z1-=dz
        if abs(dz)<mpf(10)**-50*abs(z1): break
    return wout(z1)-wout(y)
def run(x,modify=True,nst=10):
    y=Y(x,sg); p=w0(y,sg)+dE(x)/dY(x,sg)
    for n in range(nst):
        f=phi(y) if modify else phi0(y); p=p+f; y=y+Ki(p,sg)
    X=Xi(y,sg); return X,(p-w0(y,sg))*dY(X,sg)
T=[X0+mpf(i)/8 for i in range(8)]
r0=[run(x,False) for x in T]; r1=[run(x,True) for x in T]
m0=max(abs(r[1]) for r in r0); m1=max(abs(r[1]) for r in r1)
print('delta',mp.nstr(delta,4),'zeta*',mp.nstr(zs,4),'eps 1e-%s'%sys.argv[3],'sign',sg,': deviation without correction %s, with correction %s, ratio %s'%(mp.nstr(m0,5),mp.nstr(m1,5),mp.nstr(m1/m0,5)))
