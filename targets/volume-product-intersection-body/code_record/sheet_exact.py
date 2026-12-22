# Exact checks for the proof of Theorem 2 as printed on the sheet N113 (constants 7/20, 10, 1/18, 1/6).  Rational arithmetic only.
import sympy as sp
from fractions import Fraction as F
R=sp.Rational; t=sp.symbols('t'); q=1+t+t**2+t**3+t**4; ok=lambda n,e: print(('OK   ' if e else 'FAIL ')+n)
E1=(1-q/18)**2; E2=(1+t-q/6)**2
X=1+R(7,20)*(20-14*E1); Y=3+(t-1); Z=10*(R(9,64)*(1+t)**2+R(7,64)*E2)              # densities with respect to (rho-1)^2
psi=20-2*t-R(147,10)*E1-R(45,32)*(1+t)**2-R(35,32)*E2
ok('3X-2Y-Z = psi',sp.expand(3*X-2*Y-Z-psi)==0); ok('X = 8 eta - (49/10) E1',sp.expand(X-8+R(49,10)*E1)==0)
ok('t^5-1=(t-1)q',sp.expand((t-1)*q-t**5+1)==0)
Q=sp.sqrt(R(10,3)); beta=sp.sqrt(2)-1
ok('1/(1+Q) >= 7/20',bool(1/(1+Q)>=R(7,20))); ok('2 beta+beta^2=1',sp.simplify(2*beta+beta**2-1)==0); ok('2(3+beta)+3 = 7+2 sqrt2 <= 10',sp.simplify(2*(3+beta)+3-7-2*sp.sqrt(2))==0 and bool(7+2*sp.sqrt(2)<=10)); ok('3-beta >= 2',bool(3-beta>=2))
ok('1/sqrt(2.7) > 2-sqrt2',bool(1/sp.sqrt(R(27,10))>2-sp.sqrt(2)))
A,V,l,h,s=sp.symbols('A V l h s',positive=True)
ok('cylinder: V h^2/3',sp.simplify(2*sp.integrate(s**2*V/(2*h),(s,0,h))-V*h**2/3)==0)
ok('double cone, height h: volume V, moment V h^2/10',sp.simplify(2*sp.integrate(3*V/(2*h)*(1-s/h)**2,(s,0,h))-V)==0 and sp.simplify(2*sp.integrate(s**2*3*V/(2*h)*(1-s/h)**2,(s,0,h))-V*h**2/10)==0)
ok('cylinder with section A: V^3/(12A^2)',sp.simplify(2*sp.integrate(s**2*A,(s,0,V/(2*A)))-V**3/(12*A**2))==0)
L=3*V/(2*A); ok('double cone with section A: volume V, moment 9V^3/(40A^2)',sp.simplify(2*sp.integrate(A*(1-s/L)**2,(s,0,L))-V)==0 and sp.simplify(2*sp.integrate(s**2*A*(1-s/L)**2,(s,0,L))-9*V**3/(40*A**2))==0)
m3,m5=sp.symbols('m3 m5',positive=True); M=4*sp.pi/15*m5; Vv=4*sp.pi/3*m3; ok('a^2 <= 2 (E rho^3)^3/E rho^5',sp.simplify(9*Vv**3/(40*M)/sp.pi**2-2*m3**3/m5)==0)
ok('144 pi^2 (4 pi/3)^2=(4 pi)^4',sp.simplify(144*sp.pi**2*(4*sp.pi/3)**2-(4*sp.pi)**4)==0)
# positivity of psi: Sturm
for a,b,m in ((R(1,2),R(37,20),R(7,5)),(R(547,1000),R(1826,1000),2)):
    p=sp.Poly(psi-m,t); ok(f'psi > {m} on [{a},{b}] (Sturm)',p.count_roots(a,b)==0 and p.eval(1)>0)
ok('547/1000 < 1/Q, Q < 1826/1000',R(547,1000)**2<R(3,10) and R(1826,1000)**2>R(10,3)); ok('1/2 < 1/Q, Q < 37/20',R(1,4)<R(3,10) and R(37,20)**2>R(10,3))
# remark on approximate solutions: 3W=E[xi^2 B(rho)], B<=21 on [1/Q,Q]; eta<=(R-1)(1-r)<=(Q-1)^2/(4Q)<0.094; 7*0.094<0.66
Bp=4+2*t+R(45,32)*(1+t)**2+R(35,32)*E2; ok('2Y+Z has the density B',sp.expand(2*Y+Z-Bp)==0); ok('B < 21 on [547/1000,1826/1000] (Sturm)',sp.Poly(21-Bp,t).count_roots(R(547,1000),R(1826,1000))==0 and Bp.subs(t,1)<21)
ok('(Q-1)^2/(4Q) < 0.094, 7*0.094 < 0.66, 2/1.66 > 1',bool((Q-1)**2/(4*Q)<R(94,1000)) and 7*R(94,1000)<R(66,100))
n=sp.symbols('n',positive=True); j=sp.symbols('j',integer=True,positive=True)
ok('range of h^2 in isotropic position: (n+1)(n+2)/6 (n=3..12)',all(sp.integrate((1-s)**(k-1),(s,0,1))/sp.integrate(s**2*(1-s)**(k-1),(s,0,1))/3==R((k+1)*(k+2),6) for k in range(3,13)))
# table: lower bound on [a,b] from the endpoints only
qf=lambda x:1+x+x**2+x**3+x**4; g=lambda x:1+x-qf(x)/6
def row(a,b):
    T1=20-2*b; T2=F(147,10)*max((1-qf(a)/18)**2,(1-qf(b)/18)**2); T3=F(45,32)*(1+b)**2; lo=min(g(a),g(b)); up=1+b-qf(a)/6; T4=F(35,32)*max(abs(lo),abs(up))**2
    return T1,T2,T3,T4,T1-T2-T3-T4
nodes=[F(1,2),F(7,10),F(9,10),F(11,10),F(27,20),F(37,20)]
print('   a      b     q(a)      q(b)      T1      T2      T3      T4   lower bound')
for a,b in zip(nodes,nodes[1:]): r=row(a,b); print(f'{float(a):5.3f}  {float(b):5.3f}  {float(qf(a)):8.4f}  {float(qf(b)):8.4f}  '+'  '.join(f'{float(x):6.3f}' for x in r))
