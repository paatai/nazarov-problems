# Curated by Paata Ivanisvili
# check of the multiplier of Section 4 with an explicit F: F(x)=x^2 e^{-x} (x>0), F^(xi)=2/(1+2 pi i xi)^3
from mpmath import mp, mpf, mpc, quad, exp, log, pi, fabs, inf, arg, conj, sqrt
mp.dps=30
def Fh(z): return 2/(1+2j*pi*z)**3
def O(z,a,b):   # z in the closed lower half plane
    L=2*pi**2*a*b
    w=z+b
    th=arg(w)
    if th>0: th=th-2*pi     # argument in [-pi,0]
    return exp(2j*pi*a*z)*exp(-(1j*L/pi)*(log(fabs(w))-log(b)+1j*th))
def f(x,a,b,h):  # contour Im z=-h
    g=lambda t: Fh(mpc(t,-h))*O(mpc(t,-h),a,b)*exp(2j*pi*x*mpc(t,-h))
    pts=[-inf,-4*b,-b-1,-b,-b+1,-1,0,1,b,4*b,inf]
    return quad(g,pts)
for a,b in ((mpf(1),mpf(4)),(mpf(2),mpf(12))):
    for x in (-a-mpf('0.5'),-a-mpf('0.1'),-a/2,mpf('0.5'),mpf(1),mpf(3)):
        h=mpf('0.25') if x>-a else mpf(2)
        v=f(x,a,b,h); F=(x**2*exp(-x) if x>0 else mpf(0))
        print('a=%s b=%s x=%s'%(a,b,mp.nstr(x,4)),'|f(x)|=',mp.nstr(fabs(v),8),' f(x)=',mp.nstr(v,6),' F(x)=',mp.nstr(F,6))
    L=2*pi**2*a*b
    print('  |O| at xi=-b-1:',mp.nstr(fabs(O(mpc(-b-1,0),a,b)),8),' e^{-L}=',mp.nstr(exp(-L),8),' |O| at xi=-b+1:',mp.nstr(fabs(O(mpc(-b+1,0),a,b)),8))
