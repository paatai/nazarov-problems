# Independent check of the scalar estimates in the preprint (Section 3, Appendix A). Interval bounds: mpmath iv; polynomial positivity: exact rational arithmetic (sympy Sturm sequences).
from mpmath import iv, mp
import sympy as sp
iv.dps=40; pi=iv.pi
print('Lemma 3.2: min W - pi^2/192 in', (pi/2-iv.mpf(2)/3*(3*pi**2/16+pi/4)*iv.sqrt(pi/6+iv.mpf(2)/9))-pi**2/192)
print('(3.34): min_{y>=1} Theta_0 - pi/128 in', pi/2-pi**2/8*iv.sqrt(pi/2)-pi/128)
t=pi/12; at=iv.mpf(0)
for k in range(60): at+= (iv.mpf(-1)**k)*t**(2*k+1)/(2*k+1)
print('(3.35): min E + 1/45 in', 2*t/(1+t*t)-2*at+iv.mpf(1)/45, '(series tail < 1e-60)'); print('(3.29): pi/128-1/45 in', pi/128-iv.mpf(1)/45)
u,r,s,z,c=sp.symbols('u r s z c',positive=True)
m=sp.Rational(3,10)*(4*u**3+3*u**2+2*u+1)/(2*u+1); g=sp.Rational(27,50)*(8*u**2+9*u+3)**2/(2*u+1)**3
num=sp.Poly(sp.together(81*m-g**2).as_numer_denom()[0],u); print('(3.18): roots of 81 m - gamma^2 in [0,1]:', num.count_roots(0,1), ' value at 1/2 > 0:', (81*m-g**2).subs(u,sp.Rational(1,2))>0)
q=sp.Poly((1+s**2/2+3*s**4/8)**3-3*s,s); print('(3.19), r=s^2: roots of phi^3-3s on [0,50]:', q.count_roots(0,50), ' value at 1/2:', q.eval(sp.Rational(1,2)))
J=sp.integrate(z*(1-z)**2*(1+2*z),(z,u,1)); L0=sp.integrate(z*(1-z),(z,u,1)); print('(3.22):', sp.simplify(J**2/L0**3-g)==0, ' (3.17) m:', sp.simplify(sp.integrate(z**3*(1-z),(z,u,1))/L0-m)==0)
x=sp.symbols('x'); Q=sp.sqrt(1-x**2); print('H(beta)=0:', sp.simplify(sp.integrate(Q,(x,0,1))**2-3*sp.pi**2/32*sp.integrate(Q**2,(x,0,1))+sp.pi/32*sp.integrate(Q**4-4*x**2*Q**2,(x,0,1)))==0)
print('(3.14):', sp.simplify(sp.expand(z**2*(z-sp.pi*sp.sqrt(3)/24)**2-(z**4+sp.pi**2/192*z**2-sp.pi*sp.sqrt(3)/12*z**3)))==0)
