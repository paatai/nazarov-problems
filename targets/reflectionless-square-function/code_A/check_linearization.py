# Curated by Paata Ivanisvili
# Check of the first-order formula (B.7) (with (B.8)) in Step 4 of the proof of Lemma B: nu = push-forward of (c+delta*rho(z'))dz' to the graph y''=delta*h(y')
import numpy as np
rng=np.random.default_rng(7)
# phi with int phi(t) t dt = 0, supported in (1/2,3)
def bump(t,a,b):
    x=(2*t-a-b)/(b-a); r=np.zeros_like(t); m=np.abs(x)<1; r[m]=np.exp(-1/(1-x[m]**2)); return r
tt=np.linspace(0,4,40001); dt=tt[1]-tt[0]
f1=bump(tt,.5,2.); f2=bump(tt,1.,3.)
al=(f1*tt).sum()/(f2*tt).sum()
phi=lambda t: bump(t,.5,2.)-al*bump(t,1.,3.)
print("int phi t dt =",(phi(tt)*tt).sum()*dt,"  int phi dt =",(phi(tt)).sum()*dt)
g=np.linspace(-3.2,3.2,641); hh=g[1]-g[0]
A,B=np.meshgrid(g,g,indexing='ij')
c=1.3
# smooth random rho and h: L=R^2 -> R^2 (d=4)
k=rng.normal(size=(3,3,2)); ph=rng.uniform(0,6,size=(3,3)); am=rng.normal(size=(3,3))
def field(i,x,y): return sum(am[i,j]*np.cos(k[i,j,0]*x+k[i,j,1]*y+ph[i,j]) for j in range(3))
def psi(name,u1,u2,v1,v2):
    r=np.sqrt(u1**2+u2**2+v1**2+v2**2)
    p={'1':1+0*r,'u1':u1,'v1':v1,'v2':v2,'v1(u1^2-u2^2)':v1*(u1**2-u2**2),'v1u1u2':v1*u1*u2,'v1u1':v1*u1,'v1^2-u1^2':v1**2-u1**2,'u1u2':u1*u2}[name]
    deg={'1':0,'u1':1,'v1':1,'v2':1,'v1(u1^2-u2^2)':3,'v1u1u2':3,'v1u1':2,'v1^2-u1^2':2,'u1u2':2}[name]
    with np.errstate(all='ignore'):
        q=np.where(r>0,phi(r.ravel()).reshape(r.shape)*p/r**deg,0.)
    return q
def U(name,y,t,de):
    # z'=y'+t*u'
    x1=y[0]+t*A; x2=y[1]+t*B
    v1=de*(field(1,x1,x2)-field(1,y[0],y[1]))/t; v2=de*(field(2,x1,x2)-field(2,y[0],y[1]))/t
    dens=c+de*field(0,x1,x2)
    return (psi(name,A,B,v1,v2)*dens).sum()*hh*hh
def pred(name,y,t):
    x1=y[0]+t*A; x2=y[1]+t*B; z=0*A
    e=1e-5
    dv1=(psi(name,A,B,z+e,z)-psi(name,A,B,z-e,z))/(2*e); dv2=(psi(name,A,B,z,z+e)-psi(name,A,B,z,z-e))/(2*e)
    s=(psi(name,A,B,z,z)*field(0,x1,x2)).sum()
    s+=c/t*(dv1*(field(1,x1,x2)-field(1,y[0],y[1]))+dv2*(field(2,x1,x2)-field(2,y[0],y[1]))).sum()
    return s*hh*hh
for name in ['1','u1','v1','v2','v1(u1^2-u2^2)','v1u1u2','v1u1','v1^2-u1^2','u1u2']:
    y=rng.normal(size=2); t=np.exp(rng.uniform(-1,.5))
    p=pred(name,y,t); a=[U(name,y,t,de)/de for de in (1e-2,1e-3,1e-4)]
    print("%-15s pred %.8f   U/delta: %s"%(name,p," ".join("%.8f"%x for x in a)))
