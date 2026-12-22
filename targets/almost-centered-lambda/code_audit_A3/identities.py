# Curated by Paata Ivanisvili
# Exact / symbolic checks of the constants and identities in constructor_A3.md
import sympy as sp, numpy as np
from fractions import Fraction as Fr
ok=True
def T(n,c):
    global ok; ok&=bool(c); print(('ok   ' if c else 'FAIL ')+n)
p,th,q,r=sp.symbols('p vartheta q r',positive=True)
sol=sp.solve(sp.Eq(1/p,(1-th)/2+th/(2*p)),th)[0]
T('Riesz-Thorin exponent 1-theta = 1/(p-1)',sp.simplify(1-sol-1/(p-1))==0)
T('right side of (4.4): 1/p+(p-3)/p+2/p = 1',sp.simplify(1/p+(p-3)/p+2/p-1)==0)
T('J1: (p-2)/p+1/p+1/p = 1',sp.simplify((p-2)/p+2/p-1)==0)
T('(T5) duality: 2/q+(q-2)/q = 1',sp.simplify(2/q+(q-2)/q-1)==0)
T('(T5) q<=2: q(2-q)/2+q^2/2 = q',sp.simplify(q*(2-q)/2+q**2/2-q)==0)
# (d/2 Laplace - d_tau) u^q for the heat equation in 1D and 2D
x,y,t=sp.symbols('x y t',positive=True)
u=sp.Function('u')(x,y,t)
L=lambda F: sp.diff(F,x,2)/2+sp.diff(F,y,2)/2-sp.diff(F,t)
heat=sp.diff(u,x,2)/2+sp.diff(u,y,2)/2
e=sp.expand((L(u**q)-q*(q-1)/2*u**(q-2)*(sp.diff(u,x)**2+sp.diff(u,y)**2)).subs(sp.diff(u,t),heat).doit())
T('(1/2 Lap - d_tau) u^q = q(q-1)/2 u^(q-2)|grad u|^2',sp.simplify(e)==0)
e=sp.expand((-L(u**2)+(sp.diff(u,x)**2+sp.diff(u,y)**2)).subs(sp.diff(u,t),heat).doit())
T('(d_tau - 1/2 Lap) u^2 = -|grad u|^2',sp.simplify(e)==0)
# (T3)
a,h=sp.symbols('a h',positive=True)
T('(T3): (exp(2h^2/t - h^2/t))^(1/2) = exp(h^2/(2t))',sp.simplify(sp.exp((2*h**2/t-h**2/t)/2)-sp.exp(h**2/(2*t)))==0)
# (4.2): tau (tau/2)^(-1/2) (tau/2)^(-1/2) = 2 ; R: e*(tau/2)^(-1)*2 = 4e/tau
T('(4.2) constant 2 and the constant 4e of R',sp.simplify(t*(t/2)**sp.Rational(-1,2)*(t/2)**sp.Rational(-1,2)-2)==0 and sp.simplify((t/2)**(-1)*2-4/t)==0)
# final step: (lam eps - C eps^2) at eps = lam/(2C) equals lam^2/(4C)
l,C=sp.symbols('l C',positive=True)
T('choice of eps: l*eps-C*eps^2 = l^2/(4C) at eps=l/(2C)',sp.simplify(l*(l/(2*C))-C*(l/(2*C))**2-l**2/(4*C))==0)
# reverse Doob
M0,EM,E1=sp.symbols('M0 EM E1',positive=True)
T('reverse Doob: M0^p - p/(p-1) M0^p = -M0^p/(p-1)',sp.simplify(M0**p-p/(p-1)*M0**p+M0**p/(p-1))==0)
# multiplier of S_sigma: sup_q min(q^2,1/q) rho q exp(-rho^2 q^2/4) <= C min(rho,rho^-2)
Q=np.exp(np.linspace(-14,14,200001)); w=0
for rho in np.exp(np.linspace(-9,9,181)):
    s=np.max(np.minimum(Q**2,1/Q)*rho*Q*np.exp(-(rho*Q)**2/4)); w=max(w,s/min(rho,rho**-2))
T('sup of the multiplier / min(rho,rho^-2) bounded: %.3f'%w,w<4)
print('ALL OK' if ok else 'FAILED')
