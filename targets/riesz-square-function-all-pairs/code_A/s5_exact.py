# Curated by Paata Ivanisvili
# Exact check (sympy) of the s=5 identity, all d.   X = lambda_l + tau^2, lambda_l = l(l+d-2)
# m_u = (x_l+u+i eta)(y_l-u-1-i eta), x_l=(l-1)/2, y_l=(l+d+1)/2, eta=tau/2, G_{u+1}=m_u G_u, c(n)=Gamma(Delta-n)/Gamma(n-1), Delta=(d+2)/2
import sympy as sp
l,d,tau=sp.symbols('l d tau',real=True)
eta=tau/2; x=(l-1)/2; y=(l+d+1)/2
m=lambda u: sp.expand((x+u+sp.I*eta)*(y-u-1-sp.I*eta))
X=l*(l+d-2)+tau**2
# formula 4 m_u = X+(2u-1)(d-1-2u) + i tau (d-4u)
for u in range(0,5):
    assert sp.simplify(sp.expand(4*m(u)-(X+(2*u-1)*(d-1-2*u)+sp.I*tau*(d-4*u))))==0
im=lambda z: sp.expand((sp.expand(z)-sp.expand(z).subs(sp.I,-sp.I))/(2*sp.I))
ab=lambda z: sp.expand(sp.expand(z)*sp.expand(z).subs(sp.I,-sp.I))
# s=3 (H=2): E(0,2)=c(2)|G0|^2 Im(m0 m1)
E02=im(m(0)*m(1)); print('s=3: Im(m0 m1) =',sp.factor(E02), '| (d-2) tau (X+1)/8:', sp.simplify(E02-(d-2)*tau*(X+1)/8)==0)
# s=5 (H=3): total = E(0,3)+[E(0,1)+E(1,2)+E(2,0)], c(1)=0, c(3)=Gamma(D), D=(d-4)/2, c(2)=Gamma(D+1)=D Gamma(D)
D=(d-4)/2
tot=im(m(0)*m(1)*m(2)) + ab(m(0))*im(m(1)) - D*im(m(0)*m(1))   # divided by Gamma(D)|G0|^2
claim=eta*D*sp.Rational(1,4)*((X-1)**2+2*(d-2)+2*d*tau**2)
print('s=5 identity:',sp.simplify(sp.expand(tot-claim))==0)
# physical space: s=5, PQ=1, T=2cosh t, R=T-2c
t,c=sp.symbols('t c',real=True); T=2*sp.cosh(t); R=T-2*c; P=sp.exp(t); Q=sp.exp(-t)
lam=(P-Q)*(R-P)*(R-Q)/(P*Q*R)**3
M=R*((P**3-Q**3)/(P*Q*R)**3+lam)-2*sp.sinh(t)
Phi=4*c**2/R-2*c*sp.log(R)
print('M = -Phi_t:',sp.simplify((M+sp.diff(Phi,t)).rewrite(sp.exp))==0, ' M=2cT T_t/R^2:', sp.simplify((M-2*c*T*sp.diff(T,t)/R**2).rewrite(sp.exp))==0)
