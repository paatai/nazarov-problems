# Curated by Paata Ivanisvili
# Blind reconstruction A, claim A: the exact identity  int |grad rho^2|^2 dx = 4 int sec(alpha) (f h^4) h^-2 |grad log h|^2 du  on S^2,
# sec(alpha)=|y|/h(u), y=grad h(u); test with a smooth even convex body (h given), by quadrature in u and in x.
import numpy as np
from numpy.polynomial.legendre import leggauss
def quad(nt,nf):
    z,w=leggauss(nt); f=2*np.pi*np.arange(nf)/nf; Z,F=np.meshgrid(z,f,indexing='ij'); s=np.sqrt(1-Z**2)
    return np.stack([s*np.cos(F),s*np.sin(F),Z],-1).reshape(-1,3),np.repeat(w,nf)*2*np.pi/nf
# h(u)= |u| (1 + e*(sum u_i^4)/|u|^4 + e2*u1^2 u2 u3../..): 1-homogeneous extension, derivatives by complex-free analytic autodiff (sympy)
import sympy as sp
x,y,z=sp.symbols('x y z',real=True); r=sp.sqrt(x*x+y*y+z*z)
H=r*(1+sp.Rational(3,100)*(x**4+y**4+z**4)/r**4+sp.Rational(1,50)*x*y*z**2/r**4+sp.Rational(1,20)*z**2/r**2)
g=[sp.diff(H,a) for a in (x,y,z)]; D2=[[sp.diff(a,b) for b in (x,y,z)] for a in g]
lh=sp.lambdify((x,y,z),H,'numpy'); lg=[sp.lambdify((x,y,z),a,'numpy') for a in g]; lD=[[sp.lambdify((x,y,z),a,'numpy') for a in row] for row in D2]
U,W=quad(60,120); a=U.T; h=lh(*a); G=np.stack([q(*a) for q in lg],-1); D=np.stack([np.stack([np.broadcast_to(q(*a),h.shape) for q in row],-1) for row in lD],-2)
# f = second elementary symmetric function of D2h (kernel u)
f=.5*((np.trace(D,axis1=1,axis2=2))**2-np.einsum('nij,nji->n',D,D)); print('min f',f.min(),' 3|K| check int h f =',(W*h*f).sum())
T=G-h[:,None]*U; gl2=(T**2).sum(1)/h**2; sec=np.linalg.norm(G,axis=1)/h
rhs=4*(W*sec*f*h**4*h**-2*gl2).sum()
# rho by Newton: for direction v solve grad h(u) || v ; rho = min_u h(u)/<u,v>
def rho_and_grad(V):
    u=V.copy()
    for _ in range(200):
        a=u.T; hh=lh(*a); GG=np.stack([q(*a) for q in lg],-1); n=GG/np.linalg.norm(GG,axis=1)[:,None]; u=u+.8*(V-n); u/=np.linalg.norm(u,axis=1)[:,None]
    a=u.T; hh=lh(*a); GG=np.stack([q(*a) for q in lg],-1); rho=np.linalg.norm(GG,axis=1); c=(u*V).sum(1); return rho,np.sqrt(np.maximum(1/c**2-1,0)),np.abs(GG/rho[:,None]-V).max()
rho,tanx,err=rho_and_grad(U); lhs=(W*4*rho**4*tanx**2).sum()
print('Newton residual',err,'  int|grad rho^2|^2 =',lhs,'  right side =',rhs,'  int rho^3 =',(W*rho**3).sum())
