# Curated by Paata Ivanisvili
# independent numerical checks: Lemma 3.4 (density of the projected torus), Lemma 9.1(c), period formula (3.7), means of f = (8/3)(x3^4-x1^4), first-order metric of the ellipsoid
import numpy as np
rng=np.random.default_rng(5)
b=lambda z: (z[...,0]**2-z[...,2]**2)*(1+z[...,1]**2)
def gradb(z):
    g=np.stack([2*z[...,0]*(1+z[...,1]**2),(z[...,0]**2-z[...,2]**2)*2*z[...,1],-2*z[...,2]*(1+z[...,1]**2)],-1)
    return g-(g*z).sum(-1,keepdims=True)*z
E=0.45
# integrate zeta' = zeta x grad b on {b=E}
th=np.arccos(np.sqrt(1-E))  # start: phi=0, beta(theta)=1-cos^4 = E -> cos^4 = 1-E
th=np.arccos((1-E)**0.25); z=np.array([np.sin(th),np.cos(th),0.]); assert abs(b(z)-E)<1e-12
f=lambda z: np.cross(z,gradb(z)); dt=1e-4; traj=[z.copy()]; per=None
for k in range(400000):
    k1=f(z);k2=f(z+dt/2*k1);k3=f(z+dt/2*k2);k4=f(z+dt*k3); zn=z+dt/6*(k1+2*k2+2*k3+k4); zn/=np.linalg.norm(zn)
    if k>100 and z[2]*zn[2]<0 and np.linalg.norm(zn-traj[0])<0.05: per=(k+1)*dt; break
    z=zn; traj.append(z.copy())
G=np.array(traj); 
# arc length integral dl/|grad b|
dl=np.linalg.norm(np.diff(np.vstack([G,G[:1]]),axis=0),axis=1); per2=(dl/np.linalg.norm(gradb(G),axis=-1)).sum()
print('period by flow %.4f, by the integral %.4f'%(per,per2))
Bp=2*np.pi/per2
# Monte Carlo: theta_1 uniform on the great circle, theta_2 uniform in time along Gamma_E
N,batches,r=2_000_000,40,0.03; pts=[np.array(x)/np.linalg.norm(x) for x in ([0.5,0.6,0.62],[0.3,-0.8,0.5],[0.7,0.5,-0.5])]; hits=np.zeros(3)
for _ in range(batches):
    zz=G[rng.integers(0,len(G),N)]; u=np.cross(zz,np.array([0.3,0.5,0.81])); u/=np.linalg.norm(u,axis=1,keepdims=True); w=np.cross(zz,u); a=rng.uniform(0,2*np.pi,N)[:,None]
    X=u*np.cos(a)+w*np.sin(a); hits+=[(X@x>np.cos(r)).sum() for x in pts]
cap=2*np.pi*(1-np.cos(r))
for x,hit in zip(pts,hits):
    mc=hit/(N*batches*cap)
    e1=np.cross(x,[0,0,1.]); e1/=np.linalg.norm(e1); e2=np.cross(x,e1); t=np.linspace(0,2*np.pi,200001); c=np.outer(np.cos(t),e1)+np.outer(np.sin(t),e2); v=b(c)-E; i=np.nonzero(v[:-1]*v[1:]<0)[0]
    sl=np.abs((v[i+1]-v[i])/(t[1]-t[0])); d=Bp/(4*np.pi**2*sl)
    print('x',np.round(x,3),'points',len(i),'slopes',np.round(sl,4),'density by the lemma %.5f, Monte Carlo %.5f, statistical error %.5f'%(d.sum()/2,mc,mc/np.sqrt(hit)))
# Lemma 9.1(c)
for _ in range(3):
    x=rng.normal(size=3); x/=np.linalg.norm(x); E1=rng.uniform(-.9,.9)
    e1=np.cross(x,[0,0,1.]); e1/=np.linalg.norm(e1); e2=np.cross(x,e1); t=np.linspace(0,2*np.pi,400001); c=np.outer(np.cos(t),e1)+np.outer(np.sin(t),e2)
    v=(c[:,0]**2-c[:,2]**2)/(c[:,0]**2+c[:,2]**2)-E1; i=np.nonzero(v[:-1]*v[1:]<0)[0]; sl=np.sort(np.abs((v[i+1]-v[i])/(t[1]-t[0])))
    print('9.1(c): points',len(i),'difference %.5f formula %.5f'%(sl[-1]-sl[0],4*(1-E1**2)*abs(x[0]*x[2])/abs(x[1])))
# mean of f
zeta=np.array([0.3,0.7,0.65]); zeta/=np.linalg.norm(zeta); e1=np.cross(zeta,[0,0,1.]); e1/=np.linalg.norm(e1); e2=np.cross(zeta,e1); t=np.arange(4096)*2*np.pi/4096; c=np.outer(np.cos(t),e1)+np.outer(np.sin(t),e2)
print('mean of f %.10f, b_2 %.10f'%((8/3*(c[:,2]**4-c[:,0]**4)).mean(),b(zeta)))
