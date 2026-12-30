# Curated by Paata Ivanisvili
# Independent numerical test of (2.7), (2.9), (2.10), (2.3) of the text n051_X (d = 3).
# Test function: u = phi(V), V a harmonic polynomial, phi(t) = ||t|-c0| (slopes +-1).
# Then |grad u|^2 = |grad V|^2, T[u] = T[V], div T = 0, and Lap u is a SIGNED measure on the
# levels V = c0, -c0 (where u = 0, positive mass) and V = 0 (where u = c0, negative mass).
# So u is not constant on the support, and the centre z is not a point of the support.
import numpy as np, sympy as sp
X=sp.symbols('x1 x2 x3'); x1,x2,x3=X
V=x3+sp.Rational(3,10)*(x1**2-x3**2)+sp.Rational(7,20)*(x2**2-x1**2)+sp.Rational(1,5)*x1*x2-sp.Rational(1,4)*x2*x3+sp.Rational(1,10)*(x1**3-3*x1*x3**2)+sp.Rational(1,2)*(x2**3-3*x2*x1**2)+sp.Rational(3,5)*x1*x2*x3+sp.Rational(1,3)*x1-sp.Rational(1,5)*x2
assert sp.simplify(sum(sp.diff(V,s,2) for s in X))==0
gV=[sp.lambdify(X,sp.diff(V,s),'numpy') for s in X]; fV=sp.lambdify(X,V,'numpy')
c0=0.35
phi=lambda t: np.abs(np.abs(t)-c0)
dphi=lambda t: np.sign(np.abs(t)-c0)*np.sign(t)
levels=[(c0,2.0),(-c0,2.0),(0.0,-2.0)]           # (level, jump of phi')
z=np.array([0.13,-0.21,0.08]); uz=phi(fV(*z))
def F(p):
    s=dphi(fV(*p)); return [s*(g(*p)+0*p[0]) for g in gV]
def surf_int(fun,inside,L=1.0,n=700):
    """sum over levels of int fun d(Lap u): graph x3 = x3(x1,x2), |grad V| dS = |grad V|^2/|V_3| dx1dx2"""
    t=(np.arange(n)+.5)/n*2*L-L; A,B=np.meshgrid(t+z[0],t+z[1],indexing='ij'); tot=0.0
    for c,j in levels:
        C=np.full_like(A,z[2])
        for _ in range(14): 
            st=(fV(A,B,C)-c)/gV[2](A,B,C); C=C-np.clip(st,-.2,.2)
        ok=(np.abs(fV(A,B,C)-c)<1e-10)&(gV[2](A,B,C)>0.05)
        g2=sum(g(A,B,C)**2 for g in gV)/gV[2](A,B,C)
        v=[A-z[0],B-z[1],C-z[2]]; m=ok&inside(v)
        tot+=j*np.sum(np.where(m,fun(v,phi(c)-uz)*g2,0.0))
    return tot*(2*L/n)**2
def sphere(n=500):
    ct,w=np.polynomial.legendre.leggauss(n); ph=(np.arange(2*n)+.5)*np.pi/n
    CT,PH=np.meshgrid(ct,ph,indexing='ij'); ST=np.sqrt(1-CT**2)
    return [ST*np.cos(PH),ST*np.sin(PH),CT], w[:,None]*np.pi/n
def ball_quad(fun,rho,nr=24,n=40):
    r,wr=np.polynomial.legendre.leggauss(nr); r=(r+1)/2*rho; wr=wr/2*rho; nu,w=sphere(n); s=0
    for a,b in zip(r,wr): s+=b*a*a*np.sum(w*fun([z[i]+a*nu[i] for i in range(3)]))
    return s
if __name__=='__main__':
    # check that V_3 > 0 in the balls used (levels are graphs)
    for rho in (0.35,0.6,0.8):
        nu,w=sphere(); p=[z[i]+rho*nu[i] for i in range(3)]; Fv=F(p); ut=phi(fV(*p))-uz
        assert gV[2](*p).min()>0.05
        psi=ut-rho*nu[2]*Fv[2]; Fp2=Fv[0]**2+Fv[1]**2; Fpnu=Fv[0]*nu[0]+Fv[1]*nu[1]
        I=lambda f: np.sum(w*f)*rho**2
        tilt=ball_quad(lambda q: gV[0](*q)**2+gV[1](*q)**2,rho); dir_=ball_quad(lambda q: sum(g(*q)**2 for g in gV),rho)
        M=surf_int(lambda v,ul: ul,lambda v: v[0]**2+v[1]**2+v[2]**2<rho**2)
        W=dir_-I(ut**2)/rho      # rho^d W
        lhs=2*tilt+2*M+W+I(psi**2)/rho; rhs=I(rho*Fp2*nu[2]**2+2*psi*Fpnu)
        en=I(ut*(Fv[0]*nu[0]+Fv[1]*nu[1]+Fv[2]*nu[2]))-dir_-M
        print(f"(2.7) rho={rho}: lhs={lhs:.6f} rhs={rhs:.6f} diff={lhs-rhs:.2e}   [terms: 2tilt={2*tilt:.4f} 2M={2*M:.4f} rho^dW={W:.4f}]  energy identity error {en:.1e}")
