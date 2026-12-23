# Curated by Paata Ivanisvili
# Sanity check (floating point, not part of a proof) of statement (F): int_K h_{Pi T} <= 1, T=(IK)^o, for some bodies in R^3.
# int_K h_{Pi T} = (1/4) int_{S^2} rho_K^4 h_{Pi T}; h_T(u)=1/A_K(u); |T|y^perp| = (1/2) int (h^2-h'^2) dtheta on the circle y^perp.
import numpy as np, itertools
def basis(y):
    a=np.array([1.,0,0]) if abs(y[0])<0.6 else np.array([0,1.,0]); e1=np.cross(y,a); e1/=np.linalg.norm(e1); return e1,np.cross(y,e1)
def value(gauge,nl=20,nf=40,nt=96,ns=360):
    t,w=np.polynomial.legendre.leggauss(nl); tot=0; vol=0
    th=2*np.pi*np.arange(nt)/nt; ph=np.pi*np.arange(ns)/ns; k=np.fft.fftfreq(nt,1/nt)
    for ct,wt in zip(t,w):
        if ct<0: continue                                   # symmetry y -> -y
        for f in 2*np.pi*np.arange(nf)/nf:
            y=np.array([np.sqrt(1-ct*ct)*np.cos(f),np.sqrt(1-ct*ct)*np.sin(f),ct]); e1,e2=basis(y); h=np.empty(nt)
            for i in range(nt//2):
                u=np.cos(th[i])*e1+np.sin(th[i])*e2; b1,b2=basis(u); q=np.outer(np.cos(ph),b1)+np.outer(np.sin(ph),b2)
                A=np.sum(gauge(q)**-2.)*np.pi/ns            # A_K(u)=(1/2) int_0^{2pi} rho^2
                h[i]=h[i+nt//2]=1/A
            dh=np.real(np.fft.ifft(1j*k*np.fft.fft(h))); area=0.5*np.mean(h*h-dh*dh)*2*np.pi
            r=1/gauge(y[None,:])[0]; c=2*wt*2*np.pi/nf; tot+=c*r**4*area/4; vol+=c*r**3/3
    return tot,vol
poly=lambda N:(lambda x:np.max(np.abs(x@N.T),axis=1))
rng=np.random.default_rng(1)
cube=np.eye(3); octa=np.array(list(itertools.product((-1,1),repeat=3)),float)
p,q=27/40,1/4; m=1-q/p; a=2-q; N=[]
for i in range(3):
    for j in range(3):
        if i!=j:
            for s in(1,-1):
                v=np.zeros(3); v[i]=1/a; v[j]=s*m/a; N.append(v); v=np.zeros(3); v[i]=.5; v[j]=s*.5; N.append(v)
E=np.array([[2,.3,0],[.1,1,.4],[0,.2,.6]])
tests=[('ellipsoid',lambda x:np.linalg.norm(x@E,axis=1)),('cube',poly(cube)),('octahedron',poly(octa)),('K_0 of Theorem C',poly(np.array(N))),
 ('l_4 ball',lambda x:np.sum(x**4,axis=1)**.25),('random polytope, 9 pairs of facets',poly(rng.normal(size=(9,3)))),('cylinder',lambda x:np.maximum(np.hypot(x[:,0],x[:,1]),abs(x[:,2])))]
for name,g in tests:
    v,vol=value(g); print('%-38s int_K h_PiT = %.5f   |K| = %.5f'%(name,v,vol),flush=True)
