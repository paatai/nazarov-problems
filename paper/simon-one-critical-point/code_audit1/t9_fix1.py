# Curated by Paata Ivanisvili
# Audit check 9: the formula in fix 1. E(M(g,h)) = 4^{2m+1}/(4 pi) int xi^{4m+2}(log|a(xi;g)|^2+log|a(xi;h)|^2) dxi against
# (1/2)4^{2m}*4*sum_pm E_m(V_pm), V_+=g^2-g', V_-=h^2+h', E_m=int (V^{(2m)})^2+... (KdV recursion of check 6), and |a(2k;g)|=|a(k;V_+)|.
import os; HERE=os.path.dirname(os.path.abspath(__file__))
import numpy as np
src=open(HERE+'/t6_kdv_min.py').read().split("# test: m=1 density")[0]; ns={}; exec(src,ns); E_and_grad=ns['E_and_grad']; x=ns['x']; D=ns['D']
g=lambda X:0.9*np.exp(-X**2)*np.sin(1.1*X+.5); h=lambda X:0.7*np.exp(-(X-.3)**2)
def loga(q,xi,n=48000,L=6.5):
    X=(np.arange(n)+.5)*2*L/n-L; dx=2*L/n; a=np.ones(len(xi),complex); b=np.zeros(len(xi),complex)
    for y in X[::-1]:
        c=q(y); r=c*dx; ch,sh=np.cosh(r),np.sinh(r); ph=np.exp(1j*xi*y); a,b=ch*a+sh/ph*b, ch*b+sh*ph*a
    return a,b
gx,w=np.polynomial.legendre.leggauss(160); K=8.0; xi=(gx+1)*K; w=w*K                # 0<xi<16
ag,_=loga(g,xi); ah,_=loga(h,xi)
for m in [1,2]:
    s=4.0**(2*m+1)/(4*np.pi)*2*np.sum(w*xi**(4*m+2)*(np.log(abs(ag)**2)+np.log(abs(ah)**2)))
    Vp=g(x)**2-D(g(x)); Vm=h(x)**2+D(h(x)); e=0.5*4.0**(2*m)*4*(E_and_grad(Vp,m)[0]+E_and_grad(Vm,m)[0])
    print(f"m={m}: scattering side {s:.6f}, KdV densities {e:.6f}")
# |a(2k;g)| against |a(k;V_+)| (Schroedinger equation by RK4)
def aS(V,k,n=20000,L=7.0):
    dx=-2*L/n; y=L; psi=np.exp(-1j*k*y); dp=-1j*k*psi
    f=lambda y,p,d:(d,(V(y)-k*k)*p)
    for _ in range(n):
        k1=f(y,psi,dp); k2=f(y+dx/2,psi+dx/2*k1[0],dp+dx/2*k1[1]); k3=f(y+dx/2,psi+dx/2*k2[0],dp+dx/2*k2[1]); k4=f(y+dx,psi+dx*k3[0],dp+dx*k3[1])
        psi+=dx/6*(k1[0]+2*k2[0]+2*k3[0]+k4[0]); dp+=dx/6*(k1[1]+2*k2[1]+2*k3[1]+k4[1]); y+=dx
    return abs((1j*k*psi-dp)/(2j*k))
dg=lambda y:0.9*np.exp(-y*y)*(1.1*np.cos(1.1*y+.5)-2*y*np.sin(1.1*y+.5))
for k in [0.3,0.8,1.5]:
    A,_=loga(g,np.array([2*k])); print(f"k={k}: |a(2k;g)|={abs(A[0]):.8f}  |a(k;g^2-g')|={aS(lambda y:g(y)**2-dg(y),k):.8f}")
