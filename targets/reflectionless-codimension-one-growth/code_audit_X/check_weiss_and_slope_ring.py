# Curated by Paata Ivanisvili
# (a) (2.2) integrated between two radii for a centre OFF the support (M_z != 0): W(r2)-W(r1) = int 2 r^-3 int Y^2 + 2 r^-4 M.
# (b) (2.9) for the branched ring solution and a centre on the support, where u~ = 0 on supp mu, so the left side is 0:
#     the four terms on the right must cancel; the branch circle lies inside the support of xi.
import numpy as np, sympy as sp, sys
sys.path.insert(0,__file__.rsplit('/',1)[0])
from check_branched_ring import *
def Ypart(z,r):
    uz=float(uF([np.array([c]) for c in z])[0][0]); u,F=uF(pt(z,r,NU)); ut=u-uz; Fn=sum(NU[i]*F[i] for i in range(3))
    return 2*r**-3*float(np.sum(WW*(Fn-ut/r)**2))*r*r, -2*uz*float(np.sum(WW*Fn))*r*r*r**-4
z=(.8,.1,.35); r1,r2=.5,1.1; g,w=np.polynomial.legendre.leggauss(24); s=(g+1)/2*(r2-r1)+r1; ww=w/2*(r2-r1)
a=sum(w_*np.array(Ypart(z,r)) for r,w_ in zip(s,ww)); W=lambda r: test(z,(0,0,1),r)[4]
print(f"(2.2) off the support: W(r2)-W(r1)={W(r2)-W(r1):.6f}, square part={a[0]:.6f}, mass part={a[1]:.6f}, sum={a.sum():.6f}")
R=.8; m=6; A=sp.symbols('a1 a2 a3'); S=1-(A[0]**2+A[1]**2+A[2]**2)/sp.Rational(16,25)
q=1+sp.Rational(1,2)*A[0]+sp.Rational(3,10)*A[1]; xi=q*S**m; g1=-q*sp.Rational(16,25)*S**(m+1)/(2*(m+1))
L=lambda e: sum(sp.diff(e,t_,2) for t_ in A); lam=lambda e: sp.lambdify(A,sp.factor(e),'numpy',cse=True)
fLxi=lam(L(xi)); fd=[lam(sp.diff(xi,A[i])) for i in (0,1)]; fdL=[lam(sp.diff(L(g1),A[i])) for i in (0,1)]; f3=[[lam(sp.diff(g1,A[0],A[b],A[c])) for c in (0,1)] for b in (0,1)]
nu,wb=sphere(160); gr,wr=np.polynomial.legendre.leggauss(70)
for z in [(1.,0.,0.),(.55,.3,0.)]:
    tot=np.zeros(4); uz=float(uF([np.array([c]) for c in z])[0][0])
    for r,wt in zip((gr+1)/2*R,wr/2*R):
        v=[r*n_ for n_ in nu]; u,F=uF([z[i]+v[i] for i in range(3)]); psi=u-uz-v[2]*F[2]; f2=F[0]**2+F[1]**2
        P=[[F[b]*F[c]-(f2 if b==c else 0) for c in (0,1)] for b in (0,1)]; I=lambda f: wt*r*r*float(np.sum(wb*f))
        tot+=[-I(psi*F[0]*fLxi(*v)),-2*I(F[0]*(F[0]*fd[0](*v)+F[1]*fd[1](*v))),I(sum(P[0][c]*fdL[c](*v) for c in (0,1))),-I(sum(P[b][c]*f3[b][c](*v) for b in (0,1) for c in (0,1)))]
    print(f"(2.9) centre {z}: terms {np.round(tot,5)} sum={tot.sum():+.1e} (must be 0)")
