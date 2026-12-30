# Curated by Paata Ivanisvili
# numerical verification of every step of the certificate, I=[-1,1], C=2 pi c
import mpmath as mp, sys
sys.path.insert(0,'/tmp/n131')
exec(open('pswf.py').read().split("print('C chi")[0])
mp.mp.dps=30
def setup(C):
    chi,be=pswf(C,N=24+int(C)); mp.mp.dps=30
    n=len(be); F0=sum(be[k]*mp.legendre(2*k,0) for k in range(n)); nu=2*be[0]/F0; lam=C*nu**2/(2*mp.pi)
    F=lambda s: sum(be[k]*mp.legendre(2*k,s) for k in range(n))      # polynomial expansion, use for |s|<=1
    c=mp.mpf(C)/(2*mp.pi)
    psi=lambda x: F(x/c)/(c*nu)                                      # F(xi)=int_{-c}^c psi e^{2 pi i x xi}dx
    return chi,F,psi,lam,c,nu
for C in (0.7,2.0,5.0):
    chi,F,psi,lam,c,nu=setup(C)
    O=lambda z: mp.quad(lambda x: psi(x)*mp.exp(2j*mp.pi*x*z),[0,c/2,c])
    V=lambda z: mp.quad(lambda s: F(s)/(s-z),[-1,-0.5,0,0.5,1])/(2j*mp.pi)
    X=lambda z: O(z)-V(z)
    beta=mp.mpf(C)**2*psi(0)/(2*mp.pi)
    # check O+conj O = F on I and ODE for y(eta)=X(i eta)
    y=lambda e: mp.re(X(1j*mp.mpf(e)))
    e0=mp.mpf('0.6'); h=mp.mpf('0.01')
    y0,yp,ym=y(e0),y(e0+h),y(e0-h); d1=(yp-ym)/(2*h); d2=(yp-2*y0+ym)/h**2
    res=-(1+e0**2)*d2-2*e0*d1+(chi+C**2*e0**2)*y0-(1-lam)*beta*e0
    print('C=%.1f lam=%.6f'%(C,lam),'F(.3)-2ReO:',mp.nstr(F(0.3)-2*mp.re(O(mp.mpf('0.3'))),3),'ODE residual (O(h^2)):',mp.nstr(res,3),
          'y at .05,.5,2,6:',[mp.nstr(y(t),4) for t in (0.05,0.5,2,6)])
    # d on (0,1): d = nu1 - b, nu1=Im V boundary value (approach from above)
    eps=mp.mpf('1e-6')
    dd=[-mp.im(X(x+1j*eps)) *(1) for x in (mp.mpf('0.2'),mp.mpf('0.5'),mp.mpf('0.8'))]
    print('   -Im X = d at .2,.5,.8:',[mp.nstr(t,5) for t in dd],' m at .2,.5,.8:',[mp.nstr(2*mp.re(V(x+1j*eps)/O(x+1j*eps))-lam,6) for x in (0.2,0.5,0.8)],
          ' m at 1.3,2,3.7,8:',[mp.nstr(2*mp.re(V(mp.mpf(x))/O(mp.mpf(x)))-lam,6) for x in (1.3,2,3.7,8)])
