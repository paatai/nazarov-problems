# Curated by Paata Ivanisvili
# Finite-scale test of inequality (3.4) for the extremal example f = (F^ O)^v, F(x)=x^2 e^{-x} (x>0); f=0 on (-inf,-a),
# sigma_f(b)=e^{-4 pi^2 ab} sigma_F(b).  omega*M must stay below (right side of the Jensen inequality), and tends to 2 pi.
from mpmath import mp, mpf, mpc, quad, exp, log, pi, atan, inf, fabs, arg
mp.dps=30
def sigF(b): return quad(lambda t:4/(1+4*pi**2*t**2)**3,[b,2*b,10*b,inf])
def Fh(x): return 2/(1+2j*pi*x)**3
def O(x,a,b):
    L=2*pi**2*a*b; w=x+b
    r=exp(2j*pi*a*x-1j*(L/pi)*log(fabs(w)/b)); return r if w>0 else r*exp(-L)
print(' a    b   omega*M   right side   2pi=%s'%mp.nstr(2*pi,6))
for a,b in ((5,20),(10,40),(20,60),(40,120)):
    a,b=mpf(a),mpf(b); x0=mpf(2); y=1/b
    M=(4*pi**2*a*b-log(sigF(b)))/2
    om=atan(y/(a+x0))/pi                       # harmonic measure of (-inf,-a) from x0+iy
    # |H(x0+iy)| = e^{-2pi} |int_{-b}^inf f^(eta) e^{2 pi i x0 eta} e^{-2 pi eta/b} d eta|
    g=lambda e: Fh(e)*O(e,a,b)*exp(2j*pi*x0*e-2*pi*e/b)
    pts=[-b+mpf(10)**(-6)]+[-b+k*b/40 for k in range(1,40)]+[-b/80,0,b/80]+[k*b/20 for k in range(1,60)]+[4*b,8*b]
    I=quad(g,pts,maxdegree=7); Hz=exp(-2*pi)*fabs(I)
    X=(x0**2*exp(-x0))**2                      # |f(x0)|^2 up to o(1)
    u=1-om; rhs=u/2*log(X/u)-log(Hz)
    lhs=om*M-om/2*log(9*b/(pi*om))
    print(mp.nstr(a,4),mp.nstr(b,4),mp.nstr(om*M,8),mp.nstr(rhs,8),' (left side of (3.4) with the logarithm: %s)'%mp.nstr(lhs,8))
