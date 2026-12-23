# Curated by Paata Ivanisvili
# Test (floating point, evidence only) of the identity (3.2): the mean of the quadratic part of the integrand against the sum of the forms M_k,
# for zonal functions rho on S^{n-1}, b = R(rho^{n-1}), h=c/b (h need not be a support function), random multipliers; all degrees, no isotropy.
import numpy as np
def leg(n,kmax,x):          # values and derivatives of the zonal polynomials (value 1 at x=1), by the three-term recursion
    V=[np.ones_like(x),x.copy()]; dV=[0*x,np.ones_like(x)]
    for k in range(1,kmax):
        V.append(((2*k+n-2)*x*V[k]-k*V[k-1])/(k+n-2)); dV.append(((2*k+n-2)*(V[k]+x*dV[k])-k*dV[k-1])/(k+n-2))
    return V,dV
def lam(n,k):
    if k%2: return 0.
    r=(-1.)**(k//2)
    for i in range(k//2): r*=(2*i+1)/(n-1+2*i)
    return r
rng=np.random.default_rng(4)
for n in (9,10,11,12):
    th,w=np.polynomial.legendre.leggauss(300); th=(th+1)*np.pi/2; x=np.cos(th); w=w*np.sin(th)**(n-2); w/=w.sum(); K=44; V,dV=leg(n,K,x); nrm=[(w*v*v).sum() for v in V]
    ph=.12*x**2-.09*x**4+.05*x**6; dph=.24*x-.36*x**3+.3*x**5; mean=(w*np.exp((n-1)*ph)).sum(); ph-=np.log(mean)/(n-1); rho=np.exp(ph); s2=1-x*x      # |grad f|^2=(1-t^2) f'(t)^2
    pw=[n-1,n+2,-3,2*n]; g=np.stack([rho**q-1 for q in pw]); dg=np.stack([q*rho**q for q in pw]); co=np.array([[(w*gi*v).sum()/m for v,m in zip(V,nrm)] for gi in g])      # coefficients of the harmonic components
    b=1+sum(lam(n,k)*co[0,k]*V[k] for k in range(1,K+1)); db=sum(lam(n,k)*co[0,k]*dV[k] for k in range(1,K+1)); c=1.07; h=c/b; dpsi=-db/b; y=s2*dph**2; z=s2*dpsi**2; s=s2*dph*dpsi
    A=rng.normal(size=(4,4)); A=A+A.T; B=rng.normal(size=(4,4)); B=B+B.T; d,e=rng.normal(size=4),rng.normal(size=4); be,ga=rng.normal(),rng.normal()
    I=np.einsum('ik,ij,jk->k',g,A,g)+y*np.einsum('ik,ij,jk->k',dg,B,dg)+(b-1)*(d@g)-b*s*(e@dg)+be*(b-1)**2+ga*b*b*z; left=(w*I).sum(); right=0; E1=np.zeros((4,4)); E1[0,0]=1; u=np.eye(4)[0]
    for k in range(0,K+1):
        l,E=(lam(n,k),k*(k+n-2)) if k else (0.,0.); M=A+E*B+l*(np.outer(u,d)+np.outer(d,u))/2+E*l*(np.outer(u,e)+np.outer(e,u))/2+(be*l*l+ga*E*l*l)*E1; right+=nrm[k]*co[:,k]@M@co[:,k]
    print(n,'mean of the integrand %.12f   sum of the forms %.12f'%(left,right))
