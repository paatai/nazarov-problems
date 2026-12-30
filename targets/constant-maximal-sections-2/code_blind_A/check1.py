# Curated by Paata Ivanisvili
# sanity checks of the exact formulas used in the reconstruction
import numpy as np
rng=np.random.default_rng(1)
d=5
# random orthonormal pair a,b and e
Qm,_=np.linalg.qr(rng.normal(size=(d,d)))
a,b,e=Qm[:,0],Qm[:,1],Qm[:,2]
def gam(t): return np.cos(t)*a+np.sin(t)*b
def Z(tau,Lam):
    zeta=np.exp(-1j*tau)/2*(a+1j*b); zs=np.exp(1j*tau)/2*(a-1j*b)
    return zeta+Lam+(1-Lam @ Lam)*zs
# a test function: polynomial-ish entire function on C^d
c1=rng.normal(size=d); c2=rng.normal(size=d)
def phi(z): return (c1 @ z)**3*(c2 @ z)**2+np.sin(c2 @ z)*(z @ z)
def grad(z,h=1e-6):
    g=np.zeros(d,complex)
    for j in range(d):
        E=np.zeros(d); E[j]=h
        g[j]=(phi(z+E)-phi(z-E))/(2*h)
    return g
tau=0.37+0.9j
x1=0.62; lam=np.sqrt(1-x1**2)
Ra=gam(tau); Rx=x1*gam(tau+np.pi/2)+lam*e
taup=tau+np.pi/2+1j*np.log(x1)
print("R_tau x - Z:",np.abs(Rx-Z(taup,lam*e)).max(), " Z.Z-1:",abs(Z(taup,lam*e) @ Z(taup,lam*e)-1))
h=1e-6
lhs=grad(Rx) @ Ra
rhs=-(1/x1)*(phi(Z(taup+h,lam*e))-phi(Z(taup-h,lam*e)))/(2*h)
print("derivative formula:",lhs,rhs)
# |Z|^2 formula
Lam=(0.3+0.2j)*e+(0.1-0.5j)*Qm[:,3]
eta=taup.imag
z=Z(taup,Lam)
print("|Z|^2:",np.vdot(z,z).real, .5*np.exp(2*eta)+np.vdot(Lam,Lam).real+.5*abs(1-Lam @ Lam)**2*np.exp(-2*eta))
# t(R_tau z)<=|Im tau|+t(z)
def tt(z): return np.arcsinh(np.linalg.norm(z.imag))
def R(tau,z):
    za,zb=a @ z,b @ z
    return z-za*a-zb*b+za*gam(tau)+zb*gam(tau+np.pi/2)
worst=-1
for _ in range(20000):
    X=rng.normal(size=d);X/=np.linalg.norm(X);Y=rng.normal(size=d);Y-=X*(X @ Y);Y/=np.linalg.norm(Y)
    s=rng.exponential(); zz=np.cosh(s)*X+1j*np.sinh(s)*Y
    ta=rng.normal()+1j*rng.normal()
    worst=max(worst,tt(R(ta,zz))-abs(ta.imag)-s)
print("max of t(Rz)-|Im|-t(z):",worst)
