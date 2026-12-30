# Curated by Paata Ivanisvili
# beta for nu = n2-fold product of H^2|_E, E=(Qx0)u(0xQ) in R^4 (a=0.3): T=int M w^{n2-1} dt/t,
# w=eta(A^2+B^2), M=2 eta(A A1+B B1), A=E P(x+sqrt t xi in [a,b]u[-b,-a]), A1=E[x(x-y);y in ..]/sqrt t, B=E[e^{-x^2/2t}]*2P(sqrt t xi in[a,b]), B1 with x^2, /sqrt t.
# (x distributed on [a,b] with density ~exp(-x^2/2)).  T is analytic in log t in the strip |Im|<pi/2, so the trapezoidal rule converges exponentially.
import numpy as np, mpmath as mp
from math import exp, sqrt, pi, log
from scipy.special import erf
from scipy.optimize import brentq
h=lambda x:x*exp(-x*x/2)
def setup(a):
    b=brentq(lambda u:h(u)-h(a),1,12,xtol=1e-15,rtol=1e-15); g=0.5*(erf(b/sqrt(2))-erf(a/sqrt(2))); return b,g
def ABf(a,b,g,L,npan,ng):
    x0,w0=np.polynomial.legendre.leggauss(ng); e=a+(b-a)*np.sin(0.5*pi*np.linspace(0,1,npan+1))**2
    X=np.concatenate([0.5*(e[i+1]-e[i])*x0+0.5*(e[i+1]+e[i]) for i in range(npan)]); W=np.concatenate([0.5*(e[i+1]-e[i])*w0 for i in range(npan)])
    G=W*np.exp(-X*X/2); G/=G.sum()
    t=np.exp(L)[:,None]; r=np.sqrt(2*t); ph=lambda u:np.exp(-u*u/2)/sqrt(2*pi); st=np.sqrt(t)
    A=(0.5*(erf((b-X)/r)-erf((a-X)/r)+erf((b+X)/r)-erf((a+X)/r))) @ G
    A1=(X*(ph((b-X)/st)-ph((a-X)/st)+ph((a+X)/st)-ph((b+X)/st))) @ G
    y=(erf(b/r)-erf(a/r))[:,0]; ex=np.exp(-X*X/(2*t)); B=(ex @ G)*y; B1=(ex @ (G*X*X))*y/st[:,0]
    return A,A1,B,B1
def T(a,n2,step,lo=-60,hi=12,npan=60,ng=16,full=False):
    b,g=setup(a); L=np.arange(lo,hi+step/2,step); A,A1,B,B1=ABf(a,b,g,L,npan,ng); eta=1/(2*(2*g)**2)
    w=eta*(A*A+B*B); M=2*eta*(A*A1+B*B1); f=M*w**(n2-1)
    if full: return f.sum()*step, f[f>0].sum()*step, f[f<0].sum()*step
    return f.sum()*step
if __name__=="__main__":
    print('a=0.3, n2=15 (s=30,d=60): step 0.1/0.05/0.025, nodes 960/1920:')
    for st in (0.1,0.05,0.025): print('   %.15e   %.15e'%(T(0.3,15,st),T(0.3,15,st,npan=120)))
    print('   total, positive part, negative part:',T(0.3,15,0.05,full=True))
    for n2 in (15,16,18,20): print('n2',n2,'s',2*n2,'T(a=0.3)=%.6e'%T(0.3,n2,0.05),' T(a=0.307)=%.6e'%T(0.307,n2,0.05), ' T(a=0.2)=%.6e'%T(0.2,n2,0.05),' 2(2g)^2 at 0.307: %.6f'%(2*(2*setup(0.307)[1])**2))
    # second method: mpmath, substitution, different formula: M w^{n-1} with double integrals written by Owen type single integrals
    mp.mp.dps=25
    a=mp.mpf(3)/10; b=mp.findroot(lambda u:u*mp.exp(-u*u/2)-a*mp.exp(-a*a/2),mp.mpf('1.96'))
    g=(mp.erf(b/mp.sqrt(2))-mp.erf(a/mp.sqrt(2)))/2; eta=1/(2*(2*g)**2)
    phi=lambda u:mp.exp(-u*u/2)/mp.sqrt(2*mp.pi)
    # closed form of int_a^b x exp(-x^2/2) phi((c-x)/r)dx, r=sqrt t : complete the square
    def J(c,r):
        v=1+1/r**2; mu=c/(r*r)/v; K=mp.exp(-c*c/(2*r*r)+mu*mu*v/2)/mp.sqrt(2*mp.pi); sv=mp.sqrt(v)
        I0=mp.sqrt(mp.pi/2)/sv*(mp.erf((b-mu)*sv/mp.sqrt(2))-mp.erf((a-mu)*sv/mp.sqrt(2)))
        I1=(mp.exp(-(a-mu)**2*v/2)-mp.exp(-(b-mu)**2*v/2))/v
        return K*(mu*I0+I1)
    Z=mp.sqrt(2*mp.pi)*g
    def f(l,n2=15):
        t=mp.exp(l); r=mp.sqrt(t)
        A1=(J(b,r)-J(a,r)+J(-a,r)-J(-b,r))/Z
        A=mp.quad(lambda x:mp.exp(-x*x/2)*(mp.erf((b-x)/r/mp.sqrt(2))-mp.erf((a-x)/r/mp.sqrt(2))+mp.erf((b+x)/r/mp.sqrt(2))-mp.erf((a+x)/r/mp.sqrt(2)))/2,mp.linspace(a,b,9))/Z
        y=mp.erf(b/r/mp.sqrt(2))-mp.erf(a/r/mp.sqrt(2)); v=1+1/t; sv=mp.sqrt(v)
        E0=mp.sqrt(mp.pi/2)/sv*(mp.erf(b*sv/mp.sqrt(2))-mp.erf(a*sv/mp.sqrt(2)))/Z
        E2=(E0*Z/v+(a*mp.exp(-a*a*v/2)-b*mp.exp(-b*b*v/2))/v)/Z
        B=E0*y;B1=E2*y/r
        return 2*eta*(A*A1+B*B1)*(eta*(A*A+B*B))**(n2-1)
    s1=mp.mpf(0); st=mp.mpf('0.2'); L=[-16+st*i for i in range(int(26/st)+1)]
    s1=sum(f(l) for l in L)*st
    print('second method (mpmath, closed forms, step 0.2, l in [-16,10]):',mp.nstr(s1,12),'  first method on the same range:',T(0.3,15,0.2,lo=-16,hi=10))
