# Curated by Paata Ivanisvili
# Blind reconstruction A, target busemann-petty-5-r3.  Exact checks for B1 (polynomial majorant) and B3 (profiles).
import sympy as sp
t,n,s=sp.symbols('t n s',positive=True)
# B1: t0=1/s, s=sqrt(n+2); p(t)=D(-t^4+(1+2t0+3t0^2)t^2+t0^2(1+2t0)), p(t)-t=D(t-t0)^2(1-t)(t+1+2t0), D=1/(2 t0 (1+t0)^2)
t0=1/s; D=1/(2*t0*(1+t0)**2); p=D*(-t**4+(1+2*t0+3*t0**2)*t**2+t0**2*(1+2*t0))
print('B1 factorization:',sp.simplify(p-t-D*(t-t0)**2*(1-t)*(t+1+2*t0)))
N=s**2-2; Ep=D*(-3/(N*(N+2))+(1+2*t0+3*t0**2)/N+t0**2*(1+2*t0))
print('B1 value - (2+(n-1)sqrt(n+2))/(n(n+1)):',sp.simplify(Ep-(2+(N-1)*s)/(N*(N+1))))
# B3: beta in [b0,b1], delta=(3b-b^2)/2, M=1/3-b/2+b^2/5, Nn=1/3-2d/3+d^2/2-2d^3/15; claim M/Nn<1.285^2
b=sp.symbols('b'); d=(3*b-b**2)/2; M=sp.Rational(1,3)-b/2+b**2/5; Nn=sp.Rational(1,3)-2*d/3+d**2/2-2*d**3/15
q=lambda B:1/(2*(1-B+B**2/3)); P=sp.Poly(sp.expand(sp.Rational(1285,1000)**2*Nn-M),b)
b0=(3-sp.sqrt(5))/2; b1=sp.nsolve(q(b)-(1+sp.sqrt(5))/4,0.45)
print('beta range: q(b0)=',sp.simplify(q(b0)),' b1=',b1); print('sqrt ratio at the ends:',[sp.N(sp.sqrt((M/Nn).subs(b,x)),8) for x in (b0,b1)])
hi=sp.Rational(4493,10000); print('q(0.4493)-(1+sqrt5)/4 =',sp.N(q(hi)-(1+sp.sqrt(5))/4),'(must be >0)'); print('real roots of 1.285^2 N - M in [0.38,0.4493]:',P.count_roots(sp.Rational(38,100),hi),' value at 0.4493:',sp.N(P.eval(hi)))
