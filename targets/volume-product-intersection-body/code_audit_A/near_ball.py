# Smooth bodies that are EXACTLY isotropic: rho^5 = 1 + eps Y with Y of degree 4 or 6 (then (rho^5)_2=0).  S(K)=int rho (rho^2+|grad rho|^2)^(1/2); sections by quadrature.  Convexity is tested.
import numpy as np
x,w=np.polynomial.legendre.leggauss(160); m=240; ph=(np.arange(m)+.5)*2*np.pi/m
Z,F=np.meshgrid(x[x>0],ph,indexing='ij'); s=np.sqrt(1-Z**2); u=np.stack([s*np.cos(F),s*np.sin(F),Z],-1).reshape(-1,3); W=np.repeat(w[x>0][:,None],m,1).ravel()/m
polys={'degree 4, cubic':(lambda v:(v**4).sum(-1)-.6*(v**2).sum(-1)**2, lambda v:4*v**3-2.4*(v**2).sum(-1)[...,None]*v,4),
       'degree 4, zonal':(lambda v:(35*v[...,2]**4-30*v[...,2]**2*(v**2).sum(-1)+3*(v**2).sum(-1)**2)/8, lambda v:np.stack([(-60*v[...,2]**2+12*(v**2).sum(-1))*v[...,0],(-60*v[...,2]**2+12*(v**2).sum(-1))*v[...,1],140*v[...,2]**3-60*v[...,2]*(v**2).sum(-1)-60*v[...,2]**3+12*(v**2).sum(-1)*v[...,2]],-1)/8,4),
       'degree 6, cubic':(lambda v:v[...,0]**2*v[...,1]**2*v[...,2]**2-(v**2).sum(-1)*(v[...,0]**2*v[...,1]**2+v[...,1]**2*v[...,2]**2+v[...,2]**2*v[...,0]**2)/11+(v**2).sum(-1)**3*2/231,None,6)}
def grad(f,v,h=1e-5): return np.stack([(f(v+h*e)-f(v-h*e))/(2*h) for e in np.eye(3)],-1)
t=np.arange(96)*np.pi/96
def bas(u): a=np.where(np.abs(u[:,:1])<.9,np.array([[1,0,0.]]),np.array([[0,1,0.]])); p=np.cross(u,a); p/=np.linalg.norm(p,axis=1)[:,None]; return p,np.cross(u,p)
p,q=bas(u); C=np.cos(t)[None,:,None]*p[:,None]+np.sin(t)[None,:,None]*q[:,None]
rng=np.random.default_rng(0); g=rng.normal(size=(1500,3)); g/=np.linalg.norm(g,axis=1)[:,None]
for name,(f,df,k) in polys.items():
    print(name); mx=np.abs(f(u)).max()
    for e in (1e-3,.05,.1,.2,.3,.4,.5,.6,-1e-3,-.05,-.1,-.2,-.3,-.4,-.5,-.6):
        e/=mx; R=lambda v: (1+e*f(v))**.2; y=f(u); G=(df or (lambda v:grad(f,v)))(u); G=G-(G*u).sum(1)[:,None]*u; r=R(u); gr=e*G*(.2*(1+e*y)**-.8)[:,None]
        nrm=r[:,None]*u-gr; h=r**2/np.sqrt(r**2+(gr**2).sum(1)); nv=nrm/np.linalg.norm(nrm,axis=1)[:,None]; X=(R(g)[:,None]*g)
        conv=((X@nv[::7].T).max(0)<=h[::7]*(1+1e-9)).all()
        S=W@(r*np.sqrt(r**2+(gr**2).sum(1))); A=(R(C)**2).mean(1); L=np.log(S)-2/3*np.log(W@r**3); J=np.log(W@A**4)-4/3*np.log(W@A**3); print(f'   sup of rho^5-1 {abs(e*mx):.3f} sign {int(np.sign(e)):+d}: L={L:.4e} J={J:.4e} L/J={L/J:.4f}','convex' if conv else 'NOT convex (inequality tested only for the star body)')
