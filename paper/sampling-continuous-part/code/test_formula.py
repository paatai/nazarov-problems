# Curated by Paata Ivanisvili
# Numerical test (not a proof) of the two exact formulas of the paper.
#  line:   int_R |F|^2 = int_E coth(pi b v)|F|^2 dx + sum over x outside E with b phi(x) in Z of |F(x)|^2/(b phi'(x))
#  circle: int_T |R|^2 = int_E (1+M)/(1-M) |R|^2 + sum over w outside E with M(w) = 1 of |R(w)|^2/|M'(w)|
import numpy as np
from scipy.optimize import brentq
T,W=np.polynomial.legendre.leggauss(300)
def quad(f,a,b,n=1):
    h=(b-a)/n; return sum(h/2*np.sum(W*f(a+(i+.5)*h+h/2*T)) for i in range(n))
def sing(f,c,d):                                  # integral over (c,d) with x = centre + r sin(pi t/2)
    return quad(lambda t: f((c+d)/2+(d-c)/2*np.sin(np.pi/2*t))*(d-c)/2*np.pi/2*np.cos(np.pi/2*t),-1,1,4)
b=1.3
F=lambda x: np.sinc(b/4*x-.3)**2*np.sinc(b/8*(x-.7))**2*np.sinc(b/8*(x+1.1))**2      # spectrum in [-b/2,b/2]
for E in ([(-.5,.5)],[(-1.0,-.2),(.1,.6)],[(-1.4,-1.1),(-.6,.3),(.5,.52)]):
    L=sum(d-c for c,d in E); q=lambda x: np.prod([(x-d)/(x-c) for c,d in E],axis=0)
    cont=sum(sing(lambda x: F(x)**2/np.tanh(np.pi*b*L*np.sqrt(np.maximum(-q(x),1e-300))/(1-q(x))),c,d) for c,d in E)
    phi=lambda x: L*np.sqrt(q(x))/(1-q(x)); dphi=lambda x: L*np.sqrt(q(x))*sum((d-c)/((x-c)*(x-d)) for c,d in E)*(1+q(x))/(2*(1-q(x))**2)
    comp=[(-300,E[0][0])]+[(E[i][1],E[i+1][0]) for i in range(len(E)-1)]+[(E[-1][1],300)]; disc=0; n=0
    for l,r in comp:
        e=1e-12; segs=[(l,r)]
        if l>-300 and r<300: p=brentq(lambda x: q(x)-1,l+e,r-e); segs=[(l,p),(p,r)]
        for l1,r1 in segs:
            lo,hi=l1+(1e-9 if l1>-300 else 0),r1-(1e-9 if r1<300 else 0); f0,f1=b*phi(lo),b*phi(hi)
            for k in range(int(np.ceil(max(f0,-4000))),int(np.floor(min(f1,4000)))+1):
                if k and f0<k<f1: x=brentq(lambda t: b*phi(t)-k,lo,hi,xtol=1e-14,rtol=1e-14,maxiter=2000); disc+=F(x)**2/(b*dphi(x)); n+=1
    print('line   N = %d: continuous %.9f + discrete %.9f (%d points) = %.9f, int |F|^2 = %.9f'%(len(E),cont,disc,n,cont+disc,quad(lambda x: F(x)**2,-60,60,60)))
rng=np.random.default_rng(5)
for E,n in (([(0,.3)],4),([(0,.2),(.5,.65)],3),([(.1,.15),(.3,.6),(.8,.9)],5)):
    ex=lambda t: np.exp(2j*np.pi*np.asarray(t)); D=sum(d-c for c,d in E); z=.6*np.sqrt(rng.random(n))*ex(rng.random(n)); C=rng.normal(size=n)+1j*rng.normal(size=n)
    R=lambda w: sum(C[j]*w**j for j in range(n))/np.prod([1-np.conj(p)*w for p in z],axis=0)
    Q=lambda w: np.exp(-1j*np.pi*D)*np.prod([(w-ex(d))/(w-ex(c)) for c,d in E],axis=0)
    om=lambda p: np.angle(Q(p))/np.pi
    def M(w):
        m=1
        for p in z: y=np.sqrt(Q(w)/abs(Q(p))+0j); y=np.where(y.imag<-1e-14,-y,y); eta=(y-1/y)/2j; s=np.sin(np.pi*om(p)/2); m=m*(eta-s)/(eta+s)
        return m
    cont=sum(sing(lambda t: abs(R(ex(t)))**2*((1+M(ex(t)))/(1-M(ex(t)))).real,c,d) for c,d in E); disc=0; cnt=0
    comp=[(E[i][1],E[(i+1)%len(E)][0]+(1 if i==len(E)-1 else 0)) for i in range(len(E))]
    for l,r in comp:                                # argument of M, increasing from 0 to 2 pi n
        t=(l+r)/2-(r-l)/2*np.cos(np.linspace(0,np.pi,20001)[1:-1]); a=np.unwrap(np.angle(M(ex(t)))); a-=2*np.pi*round(a[0]/(2*np.pi))
        for k in range(1,n):
            i=np.searchsorted(a,2*np.pi*k); g=lambda u: np.angle(M(ex(u))); x=brentq(g,t[i-1],t[i],xtol=1e-14,maxiter=2000); h=1e-6; dm=abs(M(ex(x+h))-M(ex(x-h)))/(2*h)/(2*np.pi); disc+=abs(R(ex(x)))**2/dm; cnt+=1
    print('circle N = %d, n = %d: continuous %.9f + discrete %.9f (%d points) = %.9f, int |R|^2 = %.9f'%(len(E),n,cont,disc,cnt,cont+disc,np.mean(abs(R(ex(np.arange(4096)/4096)))**2)))
