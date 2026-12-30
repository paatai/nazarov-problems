# Curated by Paata Ivanisvili
# Symbolic check of identities used in Section 2 and Section 7 of the paper. No proof depends on this program.
import sympy as sp
x,y,a=sp.symbols('x y a',real=True)
D=lambda f:(sp.diff(f,x),sp.diff(f,y))
lap=lambda f:sp.diff(f,x,2)+sp.diff(f,y,2)
dot=lambda u,v:u[0]*v[0]+u[1]*v[1]
F=sp.Function('F')(x,y); psi=sp.Function('psi')(x,y); be=sp.Function('be')(x,y); q=sp.Function('q')(x,y)
# (2.7) divided by F is (2.9)
lhs=lap((1+psi)*F)-sum(sp.diff(be*psi*sp.diff(F,v),v) for v in (x,y))
sub={sp.diff(F,x,2):-q*F-sp.diff(F,y,2)}
L=lap(psi)+(2-be)*dot(D(F),D(psi))/F-(dot(D(be),D(F))/F+(1-be)*q)*psi-q
print('(2.9):',sp.simplify(sp.expand(lhs.subs(sub)/F-L)))
# barrier (2.2): Delta(R^a)=R^(a-2)(a^2|grad R|^2-4a) if Delta log R=-4/R^2
R=sp.Function('R',positive=True)(x,y)
lapR=(dot(D(R),D(R))-4)/R
e=lap(R**a).subs(sp.diff(R,x,2),lapR-sp.diff(R,y,2))-R**(a-2)*(a**2*dot(D(R),D(R))-4*a)
print('(2.2):',sp.simplify(e))
# slit plane: R=4 r cos(t/2) satisfies Delta log R=-4/R^2, |grad R|<=4
r,t=sp.symbols('r t',positive=True); Rs=4*r*sp.cos(t/2)
lp=lambda f:sp.diff(f,r,2)+sp.diff(f,r)/r+sp.diff(f,t,2)/r**2
print('slit plane:',sp.simplify(lp(sp.log(Rs))+4/Rs**2),sp.simplify(sp.diff(Rs,r)**2+sp.diff(Rs,t)**2/r**2))
# w=P+i Pt with (Pt_y,-Pt_x)=grad P-E gives w_z=conj(2 grad P-E)/2, w_zb=E/2
P1,P2,E1,E2=sp.symbols('P1 P2 E1 E2',real=True)
Pty=P1-E1; Ptx=-(P2-E2)
wx=P1+sp.I*Ptx; wy=P2+sp.I*Pty
print('Beltrami:',sp.simplify((wx-sp.I*wy)/2-sp.conjugate(2*(P1+sp.I*P2)-(E1+sp.I*E2))/2),sp.simplify((wx+sp.I*wy)/2-(E1+sp.I*E2)/2))
# (7.2): the terms with S' cancel; b'=-L z S', Psi1=-L log|S|
z,Lm=sp.symbols('z L'); S=sp.Function('S')(z)
dPsi=-Lm*sp.diff(S,z)/(2*S); chi_z=-1/(2*z); bp=-Lm*z*sp.diff(S,z)
print('(7.2):',sp.simplify(S*dPsi-sp.diff(chi_z,z)+bp*chi_z+1/(2*z**2)))
