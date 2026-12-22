# Curated by Paata Ivanisvili
# identity (7.4) and formula (3.3) by quadrature on the sphere, y and f = even polynomials restricted to the sphere
import numpy as np
rng=np.random.default_rng(4); z,g=np.polynomial.legendre.leggauss(40); ph=np.arange(80)*2*np.pi/80; st=np.sqrt(1-z*z)
P=np.stack([np.outer(st,np.cos(ph)).ravel(),np.outer(st,np.sin(ph)).ravel(),np.repeat(z,80)],1); W=np.repeat(g,80)*2*np.pi/80
def fun(A,B):
    """p2=<Ax,x>, p4=<Bx,x>^2 on the sphere: value, tangential gradient, covariant Hessian"""
    I=np.eye(3); q=np.einsum('ni,ij,nj->n',P,A,P); Dq=2*P@A; Hq=np.broadcast_to(2*A,(len(P),3,3)); b=np.einsum('ni,ij,nj->n',P,B,P); Db=2*P@B; r=b*b; Dr=2*b[:,None]*Db; Hr=2*Db[:,:,None]*Db[:,None,:]+2*b[:,None,None]*2*B
    return q+r, Dq+Dr-(2*q+4*r)[:,None]*P, Hq+Hr-(2*q+4*r)[:,None,None]*I     # Hessian: valid on the tangent plane
s=lambda M:(M+M.T)/2
y,v,Hy=fun(s(rng.normal(size=(3,3)))*.4,s(rng.normal(size=(3,3)))*.4); f,_,Hf=fun(s(rng.normal(size=(3,3))),s(rng.normal(size=(3,3)))*.6)
e1=np.cross(P,[.3,.5,.81]); e1/=np.linalg.norm(e1,axis=1)[:,None]; e2=np.cross(P,e1); T=np.stack([e1,e2],1); tan=lambda H: np.einsum('nai,nij,nbj->nab',T,H,T); H,N=tan(Hy),tan(Hf)+f[:,None,None]*np.eye(2); vt=np.einsum('nai,ni->na',T,v); Jv=np.stack([-vt[:,1],vt[:,0]],1); X=(vt**2).sum(1)
F,F1=np.sin(2*y)+y*y,2*np.cos(2*y)+2*y; q=lambda M,a: np.einsum('na,nab,nb->n',a,M,a)
L=(W*F*(X*np.trace(N,axis1=1,axis2=2)-q(N,vt))).sum(); R=(W*f*(2*F*X-F1*q(H,Jv)-2*F*np.linalg.det(H))).sum(); print('(7.4): left %.10f right %.10f'%(L,R))
