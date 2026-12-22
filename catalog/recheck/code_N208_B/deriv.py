import sympy as sp, mpmath as mp
x=sp.Symbol('x',positive=True); l=sp.log(1/x); k=1/sp.sqrt(sp.log(2))
L=x*sp.sqrt(l)*k
f={1:k*(l-sp.Rational(1,2))/sp.sqrt(l),2:-k/2*(l+sp.Rational(1,2))/(x*l**sp.Rational(3,2)),3:k/2*(l**2-sp.Rational(3,4))/(x**2*l**sp.Rational(5,2)),
   4:k/2*(-2*l**3+l**2/2+sp.Rational(3,2)*l-sp.Rational(15,8))/(x**3*l**sp.Rational(7,2))}
for n,e in f.items():
    d=sp.diff(L,x,n); print("L^(%d): max |diff| at test points"%n, max(abs(sp.N((d-e).subs(x,sp.Rational(p,97)),30)) for p in (1,7,20,33,48,70,90)))
exec(open('refute.py').read().split('# 1. exhaustive')[0])
t0=Pinv(1/(2*w)); kap=1/(2*w*phi(t0)); 
print("t0=",mp.nstr(t0,15),"kappa=",mp.nstr(kap,15),"gamma=",mp.nstr(kap**2,15),"1/(4w^2I^2)=",mp.nstr(1/(4*w**2*I(1/(2*w))**2),15))
for z in ('0.51','0.6','0.8','0.97'):
    z=mp.mpf(z); print(z,mp.nstr(mp.diff(J,z)-kap*Pinv((1-z)/w),5),mp.nstr(J(z)*mp.diff(J,z,2)+kap**2,5))
# numerical constant in the step x in [e^{-sqrt3/2},y], y<=1/2 of the proof of G_1[L]>=0
Lf=lambda z: z*mp.sqrt(mp.log(1/z)/mp.log(2)); xs=mp.e**(-mp.sqrt(3)/2); h=mp.mpf(1)/2-xs
lo=(1/mp.mpf('0.5'))*(1+h**2/Lf(xs)**2)**(-1.5); ddL=sp.lambdify(x,f[2],'mpmath')
print("x*=e^{-sqrt3/2}=",mp.nstr(xs,10),"L''(x*)=",mp.nstr(ddL(xs),8),"L''(1/2)=",mp.nstr(ddL(mp.mpf(1)/2),8),"lower bound of g'' on [x*,y]:",mp.nstr(lo+ddL(mp.mpf(1)/2)-ddL(xs)/2,6))
