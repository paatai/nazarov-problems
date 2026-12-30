# Curated by Paata Ivanisvili
# sanity check of the island lemma, n = 3: Phi = F(phi, x2, x3), F = y1 + mu(y3) psi(y1,y2)
import numpy as np
rng=np.random.default_rng(1)
def theta(t):
    # smooth cut-off 1 on [0,1], 0 for t>=2 ; value, first and second derivative
    u=np.clip(t-1,0,1)
    f=1-u**3*(10-15*u+6*u*u); f1=-30*u**2*(1-u)**2; f2=-(60*u-180*u**2+120*u**3)
    f1=np.where((t<1)|(t>2),0,f1); f2=np.where((t<1)|(t>2),0,f2)
    return f,f1,f2
def k(t,eps):
    a=t*t+eps*eps
    h=2*a**.25-2; h1=t*a**-.75; h2=a**-1.75*(eps*eps-.5*t*t)
    f,f1,f2=theta(t)
    return f*h, f1*h+f*h1, f2*h+2*f1*h1+f*h2
def mu(z):
    r=64*z*z; ok=r<1
    d=np.where(ok,1-r,1.0)
    v=np.where(ok,np.exp(1-1/d),0)
    # d/dz exp(1-1/d) = v*(d'/d^2), d'=-128 z
    q=-128*z/d**2; v1=np.where(ok,v*q,0)
    q1=-128/d**2+2*128*z/d**3*(-128*z)
    v2=np.where(ok,v*(q*q+q1),0)
    return v,v1,v2
def test(s1,R,c12,delta,N=400000):
    m=c12*R*R*s1; Lam=R/m; eps=(4*Lam)**-2
    # sample y' with log-uniform radius, y3 uniform
    t=np.exp(rng.uniform(np.log(eps*1e-2),np.log(2.2),N)); th=rng.uniform(0,2*np.pi,N)
    y1=R*t*np.cos(th); y2=R*t*np.sin(th); y3=rng.uniform(-.14,.14,N)
    kk,k1,k2=k(t,eps); M,M1,M2=mu(y3)
    c,s=np.cos(th),np.sin(th)
    ps=m*kk; p1=m/R*k1*c; p2=m/R*k1*s
    kt=k1/t
    p11=m/R**2*(k2*c*c+kt*s*s); p22=m/R**2*(k2*s*s+kt*c*c); p12=m/R**2*(k2-kt)*c*s
    F1=1+M*p1; F2=M*p2; F3=M1*ps
    H=np.zeros((N,3,3))
    H[:,0,0]=M*p11;H[:,1,1]=M*p22;H[:,0,1]=H[:,1,0]=M*p12
    H[:,0,2]=H[:,2,0]=M1*p1;H[:,1,2]=H[:,2,1]=M1*p2;H[:,2,2]=M2*ps
    # phi: gradient e1+zeta, |zeta|<=sqrt(3) s1, hessian s1(e3e3+delta E)
    z=rng.normal(size=(N,3)); z=z/np.linalg.norm(z,axis=1)[:,None]*np.sqrt(3)*s1
    E=rng.normal(size=(N,3,3)); E=(E+E.transpose(0,2,1))/2
    nr=np.abs(np.linalg.eigvalsh(E)).max(1); E=E/nr[:,None,None]
    D=s1*delta*E; D[:,2,2]+=s1
    J=np.tile(np.eye(3),(N,1,1)); J[:,0,:]+=z   # rows = grad y_i
    A=np.einsum('nia,nij,njb->nab',J,H,J)+F1[:,None,None]*D
    ev=np.linalg.eigvalsh(A)
    b=np.where(t<=1,M*m/R**2*(t*t+eps*eps)**-.75,0); beta=np.maximum(s1,b)
    q=(ev[:,-1]+ev[:,0])/beta
    i=np.argmin(q)
    return q.min(), t[i], y3[i], b[i]/s1, eps
for a in ((1e-3,.05,.02,1/4000),(1e-3,.02,.02,1/4000),(1e-2,.02,.02,1/4000),(1e-4,.05,.05,1/4000),(1e-3,.05,.2,1/4000)):
    print(a,test(*a))
