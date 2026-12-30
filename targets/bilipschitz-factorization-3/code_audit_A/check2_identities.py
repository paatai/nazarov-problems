# Curated by Paata Ivanisvili
# Audit of N082 (constructor A): identities of Sections 0, 2.1, 2.3 and 5, with generic smooth functions.
import sympy as sp
x,y,s,t,sig=sp.symbols('x y s tau sigma',real=True)
G=sp.Function('G')(x,y); a=sp.Function('a')(x,y); b=sp.Function('b')(x,y); psi=sp.Function('psi')(x,y); E=sp.Function('E')(x,y)
dx=lambda u:sp.diff(u,x); dy=lambda u:sp.diff(u,y)
lap=lambda u:dx(dx(u))+dy(dy(u))
# complex functions are pairs (re,im); d_z=(dx-i dy)/2, d_zbar=(dx+i dy)/2
def dz(u): return ((dx(u[0])+dy(u[1]))/2,(dx(u[1])-dy(u[0]))/2)
def dzb(u): return ((dx(u[0])-dy(u[1]))/2,(dx(u[1])+dy(u[0]))/2)
def mul(u,v): return (u[0]*v[0]-u[1]*v[1],u[0]*v[1]+u[1]*v[0])
f=(dx(G),-dy(G)); V=(a,b)
Vg=a*dx(G)+b*dy(G)
print('V.grad G = Re(Vf):',sp.simplify(mul(V,f)[0]-Vg)==0)
mu=dzb(V)
lhs=lap(Vg)
rhs=4*dz(mul(mu,f))[0]+2*dz(V)[0]*lap(G)+a*dx(lap(G))+b*dy(lap(G))
print('(5.1):',sp.expand(lhs-rhs)==0)
# (5.2): replace lap G = -Q G, Q=(1-s)E. Use the identity (Delta+Q)w = L_G(psi,mu) - 2Re(V_z) Q G - (V.grad Q) G + [terms with (lap G + Q G)]
Q=(1-s)*E
w=psi*G+Vg
L=lap(psi*G)+Q*psi*G+4*dz(mul(mu,f))[0]
D=lap(G)+Q*G   # vanishes for a solution
res=lap(w)+Q*w-(L-2*dz(V)[0]*Q*G-(a*dx(Q)+b*dy(Q))*G)-(2*dz(V)[0]*D+a*dx(D)+b*dy(D))
print('(5.2) modulo the equation for G:',sp.expand(res)==0)
# (5.4)
Eg=sp.Function('Eg')(x,y) # E o g_tau
Qp=(1-s-t)*Eg
qhat=Qp-Q+t*E-t*(a*dx(Q)+b*dy(Q))
LN=sp.Function('LN')(x,y) # Delta N_0
# (Delta+Q)w = LN + E G - (V.grad Q)G and lap G=-QG:
lhs=(-Q*G+Qp*G)+t*(LN+E*G-(a*dx(Q)+b*dy(Q))*G)+t*(Qp-Q)*w
rhs=t*LN+qhat*G+t*(Qp-Q)*w
print('(5.4):',sp.expand(lhs-rhs)==0)
print('qhat formula:',sp.expand(qhat-((1-s)*(Eg-E-t*(a*dx(E)+b*dy(E)))-t*(Eg-E)))==0)
# 4 Re d_z j = div J for j=(J1+iJ2)/2
J1=sp.Function('J1')(x,y);J2=sp.Function('J2')(x,y)
print('4Re d_z j = div J:',sp.expand(4*dz((J1/2,J2/2))[0]-dx(J1)-dy(J2))==0)
# identity |1-conj(zeta) z|^2=|z-zeta|^2+(1-|z|^2)(1-|zeta|^2)
p,q,u,v=sp.symbols('p q u v',real=True)
one=(1-(u*p+v*q))**2+(u*q-v*p)**2
print('|1-zeta* z|^2 identity:',sp.expand(one-((p-u)**2+(q-v)**2+(1-p**2-q**2)*(1-u**2-v**2)))==0)
