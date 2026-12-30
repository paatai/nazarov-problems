# Curated by Paata Ivanisvili
# Own symbolic/numerical check of the pointwise identities on which the proofs rest; random test functions, exact differentiation, evaluation at random points with 30 digits.
import sympy as sp, random
random.seed(7); x,y=sp.symbols('x y',real=True); z=x+sp.I*y
dz=lambda f:(sp.diff(f,x)-sp.I*sp.diff(f,y))/2
db=lambda f:(sp.diff(f,x)+sp.I*sp.diff(f,y))/2
lap=lambda f:sp.diff(f,x,2)+sp.diff(f,y,2)
grad=lambda f:sp.diff(f,x)+sp.I*sp.diff(f,y)        # vectors as complex numbers
div=lambda v:sp.diff(sp.re(v),x)+sp.diff(sp.im(v),y)
def vec(a,b): return a+sp.I*b
def dv(a,b): return sp.diff(a,x)+sp.diff(b,y)
def test(name,e,n=3):
    m=0
    for _ in range(n):
        p={x:sp.Rational(random.randint(10,60),100),y:sp.Rational(random.randint(10,60),100)}; m=max(m,abs(sp.N(e.subs(p),30)))
    print('%-62s max error %.1e'%(name,m)); assert m<1e-20,name
rf=lambda s:sp.sin(x*(1+s)+y/2)/3+sp.cos(y*(2+s)-x)/4+x*y*s/5
F=sp.exp(x/2)*(2+sp.sin(y+x)); psi=rf(1)/10; beta=1+rf(2)/3; q=-lap(F)/F
Fx,Fy=sp.diff(F,x),sp.diff(F,y); L=sp.log(F)
lhs=lap((1+psi)*F)-dv(beta*psi*Fx,beta*psi*Fy)
Lpsi=lap(psi)+(2-beta)*(sp.diff(L,x)*sp.diff(psi,x)+sp.diff(L,y)*sp.diff(psi,y))-(sp.diff(beta,x)*sp.diff(L,x)+sp.diff(beta,y)*sp.diff(L,y)+(1-beta)*q)*psi-q
test('(2.9): Delta((1+psi)F)-div(beta psi grad F) = F(L psi - q)',lhs-F*Lpsi)
al=sp.Rational(1,8); w=x+sp.I*y; g1=1+w/3+w**2/7     # g' for a conformal map; R(g(w))=(1-|w|^2)|g'(w)|, Delta_z = |g'|^-2 Delta_w
R=(1-x**2-y**2)*sp.sqrt((sp.re(sp.expand(g1)))**2+(sp.im(sp.expand(g1)))**2); ab2=(sp.re(sp.expand(g1)))**2+(sp.im(sp.expand(g1)))**2
test('Lemma 2.1: Delta log R = -4/R^2',lap(sp.log(R))/ab2+4/R**2)
test('Lemma 2.1: Delta R^a = R^(a-2)(a^2|grad R|^2-4a)',lap(R**al)/ab2-R**(al-2)*(al**2*(sp.diff(R,x)**2+sp.diff(R,y)**2)/ab2-4*al))
P,Pt=rf(3),rf(1); E1=sp.diff(P,x)-sp.diff(Pt,y); E2=sp.diff(P,y)+sp.diff(Pt,x)   # grad P - E = (Pt_y,-Pt_x)
W=P+sp.I*Pt; X=2*grad(P)-vec(E1,E2)
test('w_z = conj(X)/2',dz(W)-sp.conjugate(X)/2); test('w_zbar = E/2',db(W)-vec(E1,E2)/2)
h=z+sp.Rational(1,10)*(sp.conjugate(z)*z**2+sp.conjugate(z)); G=sp.exp(x)*sp.cos(y)+x**2*y; mu=db(h)/dz(h); p=2*dz(G)
a=(p-sp.conjugate(mu)*sp.conjugate(p))/(2*(1-mu*sp.conjugate(mu)))     # a = (W_w o h) h_z ; G o h^-1 harmonic iff a_zbar=(mu a)_z
test('(3.1)',2*(db(a)-dz(mu*a))-(lap(G)/2-2*sp.re(dz((mu*p-mu*sp.conjugate(mu)*sp.conjugate(p))/(1-mu*sp.conjugate(mu))))),2)
phi=1+rf(1)/5; u=rf(2); Vx,Vy=-phi**2*sp.diff(u,y),phi**2*sp.diff(u,x)
wz=(sp.diff(u,x)+sp.I*Vx-sp.I*(sp.diff(u,y)+sp.I*Vy))/2; wb=(sp.diff(u,x)+sp.I*Vx+sp.I*(sp.diff(u,y)+sp.I*Vy))/2
test('(4.1): w_zbar/w_z',wb/wz-(1-phi**2)/(1+phi**2)*db(u)/dz(u))
J=sp.Matrix([[sp.diff(sp.re(h),x),sp.diff(sp.re(h),y)],[sp.diff(sp.im(h),x),sp.diff(sp.im(h),y)]]); A=J.det()*(J.T*J).inv(); v=sp.Rational(3,7)-sp.I*sp.Rational(5,9); Av=A*sp.Matrix([sp.re(v),sp.im(v)]); m2=mu*sp.conjugate(mu)
test('Lemma 7.4: A v = ((1+|mu|^2)v-2 mu conj v)/(1-|mu|^2)',Av[0]+sp.I*Av[1]-((1+m2)*v-2*mu*sp.conjugate(v))/(1-m2))
H=1+z**3/3+z**5/9; S=sp.exp(-H); Lam=sp.Rational(7,3); Psi=Lam*sp.re(sp.expand(H)); chi=-sp.log(x**2+y**2)/2; bp=-Lam*z*dz(S)
test('(7.2): S Psi_z - chi_zz + b chi_z = -1/(2z^2)',S*dz(Psi)-dz(dz(chi))+bp*dz(chi)+1/(2*z**2))
be=sp.Rational(5,3); r=(x**2+y**2)**((be-1)/2)*z; al2=(be-1)/(be+1); test('radial stretch: coefficient alpha z/zbar',db(r)/dz(r)-al2*z/sp.conjugate(z)); test('beta=(1+alpha)/(1-alpha)',sp.sympify(be-(1+al2)/(1-al2)))
# reflection: hh(z)=1/conj(h(1/conj z)), coefficient (z/zbar)^2 conj(mu(1/conj z))
zi=1/sp.conjugate(z); sub={x:x/(x**2+y**2),y:y/(x**2+y**2)}; hr=1/sp.conjugate(h.subs(sub,simultaneous=True)); test('Lemma 2.8: reflected coefficient',db(hr)/dz(hr)-(z/sp.conjugate(z))**2*sp.conjugate(mu.subs(sub,simultaneous=True)),2)
print('Omega radius: int_0^1 (1-s^2)^(-1/4) ds =',sp.N(sp.beta(sp.Rational(1,2),sp.Rational(3,4))/2,8),'< 4/3')
