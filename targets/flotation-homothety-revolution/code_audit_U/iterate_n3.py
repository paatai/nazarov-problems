# Curated by Paata Ivanisvili
# n = 3: iteration K -> B_delta(K)/scale from unconditional bodies far from ellipsoids (evidence only).
# K is stored by x(v)=grad h(v) and the weights w = h dS_K at a grid of normals; all cap and section integrals are cone integrals over the boundary.
import numpy as np, time
nt,nph=22,22
gx,gw=np.polynomial.legendre.leggauss(nt); gx=(gx+1)/2; gw=gw/2; gp,gq=np.polynomial.legendre.leggauss(nph); gp=(gp+1)*np.pi/4; gq=gq*np.pi/4
Z,PH=np.meshgrid(gx,gp,indexing='ij'); S=np.sqrt(1-Z**2); U=np.stack([S*np.cos(PH),S*np.sin(PH),Z],-1).reshape(-1,3); W=(gw[:,None]*gq[None]).ravel()
sg=np.array([[a,b,c] for a in (1,-1) for b in (1,-1) for c in (1,-1)])
T1=np.cross(U,np.array([0.31,0.55,0.77])); T1/=np.linalg.norm(T1,axis=1)[:,None]; T2=np.cross(U,T1)
def step(x,w,D):
    X=(x[None]*sg[:,None]).reshape(-1,3); w8=np.tile(w,8); V=w8.sum()/3; nx=np.empty_like(x); det=np.empty(len(x)); h0=(x*U).sum(-1)
    for m in range(len(U)):
        s=X@U[m]; o=s>0; s=s[o]; ww=w8[o]; Y=X[o]; lo,hi=0,h0[m]
        for _ in range(40):
            t=(lo+hi)/2; r=t/s; a=(np.maximum(0,1-r**3)*ww).sum()/3
            if a>D*V: lo=t
            else: hi=t
        q=s>t; s=s[q]; ww=ww[q]; Y=Y[q]; r=t/s; nx[m]=((1-r**4)*ww)@Y/4/(D*V)
        A=(ww*r**2/s).sum(); p1=Y@T1[m]; p2=Y@T2[m]; c1=(ww*r**3/s*p1).sum()/A; c2=(ww*r**3/s*p2).sum()/A; k=ww*r**4/s
        det[m]=((k*p1*p1).sum()-A*c1*c1)*((k*p2*p2).sum()-A*c2*c2)-((k*p1*p2).sum()-A*c1*c2)**2
        det[m]/=(D*V)**2
    h=(nx*U).sum(-1); return nx,h*det*W
def fit(x):   # distance of h^2 from a diagonal quadratic form
    h2=(x*U).sum(-1)**2; c=np.linalg.lstsq(U**2/h2[:,None],np.ones(len(U)),rcond=None)[0]; return np.abs((U**2@c)/h2-1).max(),c
t0=time.time()
for D in (.3,.1,.03):
    for p in (5.,1.4):
        a=np.array([1.,1.6,.7]); q=p/(p-1); g=np.abs(a*U)**q; h=g.sum(1)**(1/q); x=g/U*h[:,None]**(1-q)
        d=(q-1)*np.abs(a)**q*U**(q-2)*h[:,None]**(1-q)     # Hessian = diag(d)-(q-1)/h x x^T
        H=np.einsum('ki,ij->kij',d,np.eye(3))-(q-1)*x[:,:,None]*x[:,None,:]/h[:,None,None]
        dd=np.einsum('ki,kij,kj->k',T1,H,T1)*np.einsum('ki,kij,kj->k',T2,H,T2)-np.einsum('ki,kij,kj->k',T1,H,T2)**2; w=h*dd*W; out=[fit(x)[0]]
        for it in range(9):
            x,w=step(x,w,D); s=(8*w.sum()/3)**(1/3); x/=s; w/=s**3; out.append(fit(x)[0])
        print('delta/|K|=%.2f p=%.1f  distance of h^2 from a quadratic form: '%(D,p)+' '.join('%.1e'%e for e in out)+'  (%.0f s)'%(time.time()-t0),flush=True)
