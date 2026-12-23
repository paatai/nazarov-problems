# Curated by Paata Ivanisvili
# Audit of Theorem 2+: identity (1), Dupin's formula, doubly odd reduction, propagation (evidence only).
import numpy as np
rng=np.random.default_rng(7)
def sphere(nt,nph):
    x,w=np.polynomial.legendre.leggauss(nt); ph=(np.arange(nph)+.5)*2*np.pi/nph
    X,PH=np.meshgrid(x,ph,indexing='ij'); s=np.sqrt(1-X**2)
    return np.stack([s*np.cos(PH),s*np.sin(PH),X],-1).reshape(-1,3),(w[:,None]*np.ones(nph)*2*np.pi/nph).ravel()
TH,W=sphere(700,1400)
# (A) general unconditional body {sum |x_l/a_l|^p<=1}: int_{bd K}(<x,u>-t)_+<Ax,nu>dS = int_{E}<u,Ax>dx (+ trace term)
a=np.array([1.,1.4,.8]); p=3.
gauge=lambda x:(np.abs(x/a)**p).sum(-1)**(1/p)
def gradN(x):
    g=gauge(x)[...,None]; return np.sign(x)*np.abs(x/a)**(p-1)/a*g**(1-p)
rho=1/gauge(TH); X=TH*rho[:,None]; G=gradN(X)
for _ in range(4):
    A=rng.normal(size=(3,3)); A-=np.eye(3)*np.trace(A)/3; u=rng.normal(size=3); u/=np.linalg.norm(u); t=rng.uniform(0,.8)
    lhs=(W*np.maximum(X@u-t,0)*((X@A.T)*G).sum(-1)*rho**3).sum()
    c=TH@u; ok=c*rho>t; rhs=(W[ok]*(TH[ok]@A.T@u)*(rho[ok]**4-(t/c[ok])**4)/4).sum()
    print('(A) trace 0: lhs %.7f rhs %.7f diff %.1e'%(lhs,rhs,lhs-rhs))
A=np.diag([1.,2.,0.]); lhs=(W*np.maximum(X@u-t,0)*((X@A.T)*G).sum(-1)*rho**3).sum()
rhs=(W[ok]*(TH[ok]@A.T@u)*(rho[ok]**4-(t/c[ok])**4)/4).sum(); print('(A) trace 3 (must differ): lhs %.5f rhs %.5f'%(lhs,rhs))
# (B) a true solution (ellipsoid), t=tau*h: equation, eigenfunctions, doubly odd reduction on D for each pair (i,j)
D=np.array([1.,1.4,.7]); h=lambda u:np.sqrt(((D*u)**2).sum(-1)); xx=lambda u:D**2*u/h(u)[...,None]
sig=W*np.prod(D)**2/h(TH)**3; XV=xx(TH); print('(B) sigma total / (3|K|) =',sig.sum()/(4*np.pi*np.prod(D)))
for tau in (0,.3,.8):
    dl=np.prod(D)*np.pi*(1-tau**2)**2/4
    u=np.abs(rng.normal(size=3)); u/=np.linalg.norm(u); t=tau*h(u)
    for i,j in ((0,1),(0,2),(1,2)):
        F=lambda v,i,j:v[...,i]*xx(v)[...,j]/h(v)
        full=(sig*np.maximum(XV@u-t,0)*F(TH,i,j)).sum()/(dl*h(u))
        m=(TH[:,i]>0)&(TH[:,j]>0); aa=u[i]*XV[m,i]; bb=u[j]*XV[m,j]; z=XV[m]@u-aa-bb
        k=np.maximum(0,np.minimum(bb,t-z+aa)-np.maximum(-bb,t-z-aa))/(dl*h(u))
        print('(B) tau %.1f pair %d%d  F %.7f  full %.7f  on D %.7f  | part of D with k=0: %.3f'%(tau,i,j,F(u,i,j),full,(k*sig[m]*F(TH[m],i,j)).sum(),(sig[m]*(k==0)).sum()/sig[m].sum()))
