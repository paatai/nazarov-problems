# Curated by Paata Ivanisvili
# Second paper audit N149 (paper III): the identity proposed in the report (fix 1)
#   E(u) = 2^{8m+4} sum_{+-} [ (1/pi) int_0^inf k^{4m+2} log|a(k;V)|^2 dk + (2/(4m+3)) sum_i kappa_i(V)^{4m+3} ],  V=-u/2,
# against the local densities (m=1: 32 int (V''^2+10 V V'^2+5 V^4)), for potentials with and without eigenvalues,
# and |a(k; g^2-g')| = |a_ZS(2k;g)| for the Miura transform.  RK4, vectorised in k.
import numpy as np
from scipy.linalg import eigh_tridiagonal
def rk(f,y,x0,x1,n):
    h=(x1-x0)/n; x=x0
    for _ in range(n):
        k1=f(x,y); k2=f(x+h/2,y+h/2*k1); k3=f(x+h/2,y+h/2*k2); k4=f(x+h,y+h*k3)
        y=y+h/6*(k1+2*k2+2*k3+k4); x+=h
    return y
def a_schr(k,V,R,n=6000):
    k=np.atleast_1d(np.asarray(k,float))
    # Lagrange form psi = A e^{-ikx}+B e^{ikx}: A' = -V psi e^{ikx}/(2ik), B' = V psi e^{-ikx}/(2ik)
    def f(x,y):
        e=np.exp(1j*k*x); psi=y[0]/e+y[1]*e; w=V(x)*psi/(2j*k)
        return np.array([-w*e,w/e])
    return rk(f,np.array([np.ones(len(k),complex),np.zeros(len(k),complex)]),R,-R,n)[0]
def a_zs(xi,q,R,n=6000):
    xi=np.atleast_1d(np.asarray(xi,float))
    f=lambda x,y:np.array([-q(x)*np.exp(1j*xi*x)*y[1],-np.conj(q(x))*np.exp(-1j*xi*x)*y[0]])
    return rk(f,np.array([np.zeros(len(xi),complex),np.ones(len(xi),complex)]),R,-R,n)[1]
def kappas(V,R=14):
    out=[]
    for n in (14001,28001):
        x=np.linspace(-R,R,n); h=x[1]-x[0]
        out.append(eigh_tridiagonal(2/h**2+V(x),-np.ones(n-1)/h**2,eigvals_only=True,select='v',select_range=(-100,-1e-6)))
    return np.sqrt(-(4*out[1]-out[0])/3)          # Richardson
c=2.0**12
s,w=np.polynomial.legendre.leggauss(400)
K=12.0; r=(s+1)/2; kk=K*r**2; wk=w/2*K*2*r       # substitution k=K r^2 (logarithmic singularity at 0)
for name,V,Vp,Vpp,R in (
  ('1.2 exp(-x^2)   ',lambda x:1.2*np.exp(-x*x),lambda x:-2.4*x*np.exp(-x*x),lambda x:1.2*(4*x*x-2)*np.exp(-x*x),7),
  ('-3 exp(-x^2)    ',lambda x:-3*np.exp(-x*x),lambda x:6*x*np.exp(-x*x),lambda x:-3*(4*x*x-2)*np.exp(-x*x),7),
  ('-6 exp(-x^2/2)  ',lambda x:-6*np.exp(-x*x/2),lambda x:6*x*np.exp(-x*x/2),lambda x:-6*(x*x-1)*np.exp(-x*x/2),9)):
    xs=np.linspace(-12,12,240001); h=xs[1]-xs[0]
    local=32*np.sum(Vpp(xs)**2+10*V(xs)*Vp(xs)**2+5*V(xs)**4)*h
    I=np.sum(wk*kk**6*np.log(abs(a_schr(kk,V,R))**2))
    ka=kappas(V)
    spec=c*(I/np.pi+2/7*np.sum(ka**7))
    print(f'V={name} local {local:.5f}   spectral {spec:.5f}   (continuous part {c*I/np.pi:.5f}, kappa={np.round(ka,5)})',flush=True)
g=lambda x:0.8*np.exp(-(x-0.3)**2)+0.5*np.exp(-2*(x+0.8)**2)
gp=lambda x:-1.6*(x-0.3)*np.exp(-(x-0.3)**2)-2.0*(x+0.8)*np.exp(-2*(x+0.8)**2)
for k in (0.2,0.7,1.5):
    print(f"Miura: k={k}: |a(k;g^2-g')|={abs(a_schr(k,lambda x:g(x)**2-gp(x),8)[0]):.9f}  |a(k;g^2+g')|={abs(a_schr(k,lambda x:g(x)**2+gp(x),8)[0]):.9f}  |a_ZS(2k;g)|={abs(a_zs(2*k,g,8)[0]):.9f}",flush=True)
