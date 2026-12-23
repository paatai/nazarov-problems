# Audit A, own program: Lemma 3.2 (factor r(w)/Z), Lemma 4.1 (first moment under the mixing map), for random even measures nu on the circle
import numpy as np
from scipy.optimize import minimize
rng=np.random.default_rng(7)
cr=lambda a,b:a[...,0]*b[...,1]-a[...,1]*b[...,0]
def H(p,U,m): return np.abs(cr(p[...,None,:],U))@m
def r_over_Z(w,U,m):
    A=np.abs(cr(U[:,None],U[None])); Z=m@A@m; h=H(U,U,m); b=np.abs(cr(w[:2],U)); a=abs(w[2])*A; B=b[:,None]*h[None,:]
    return (m@(np.minimum(a,B)+np.minimum(a,B.T))@m)/(Z*min(abs(w[2]),H(w[:2],U,m)))
def inf_r(U,m,grid=(120,81)):
    best=(9,)
    for t in np.r_[np.linspace(0,np.pi,grid[0],endpoint=False),np.arctan2(U[:,1],U[:,0])]:
        d=np.array([np.cos(t),np.sin(t)]); h=H(d,U,m)
        for s in np.r_[np.linspace(-6,6,grid[1])]:
            v=r_over_Z(np.r_[d/h,np.exp(s)],U,m)
            if v<best[0]: best=(v,t,s)
    f=lambda q:r_over_Z(np.r_[np.array([np.cos(q[0]),np.sin(q[0])])/H(np.array([np.cos(q[0]),np.sin(q[0])]),U,m),np.exp(q[1])],U,m)
    o=minimize(f,best[1:],method='Nelder-Mead',options=dict(xatol=1e-7,fatol=1e-10,maxiter=2000)); return min(best[0],o.fun)
def U_(t): return np.c_[np.cos(t),np.sin(t)]
print('Lemma 3.2: inf_w r(w)/Z')
print('   parallelograms:',[round(inf_r(U_(rng.uniform(0,np.pi,2)),rng.uniform(.2,1,2)),6) for _ in range(4)])
for k in(3,4,6): v=[inf_r(U_(rng.uniform(0,np.pi,k)),rng.uniform(.1,1,k),(60,41)) for _ in range(20)]; print('   20 random measures with %d directions: smallest %.4f, median %.4f'%(k,min(v),np.median(v)))
print('   parallelogram + third direction of mass e: e, (inf r/Z - 1)/e:',[(e,round((inf_r(U_(np.array([.1,1.5,.8])),np.array([1,.7,e]))-1)/e,3)) for e in(.3,.1,.03,.01,.003)])
print('   disc (48 directions):',round(inf_r(U_(np.arange(48)*np.pi/48),np.ones(48),(48,81)),4))
print('   bound 2(1-varpi_0) at the zero set of Phi, and the value just outside it, for 5 random measures:')
for _ in range(5):
    k=3; U=U_(rng.uniform(0,np.pi,k)); m=rng.uniform(.1,1,k); A=np.abs(cr(U[:,None],U[None])); Z=m@A@m; varpi=m*H(U,U,m)/Z
    near=min([r_over_Z(np.r_[U[i],1e-7],U,m) for i in range(k)]+[r_over_Z(np.r_[1e-7*np.array([np.cos(t),np.sin(t)]),1],U,m) for t in np.linspace(0,np.pi,721)]); print('      varpi_0=%.4f  2(1-varpi_0)=%.4f  smallest value near the zero set=%.4f'%(varpi.max(),2*(1-varpi.max()),near))
def mix(L,p,U,m):                  # exact law of l_12 for finitely supported omega
    n,k=len(L),len(U); D=cr(U[:,None],U[None]); X=L@U.T; at=[]; pr=[]
    for i in range(k):
        for j in range(k):
            if abs(D[i,j])<1e-12: continue
            x=X[:,i][:,None]; y=X[:,j][None]; l=np.stack([(x*U[j,1]-y*U[i,1])/D[i,j],(-x*U[j,0]+y*U[i,0])/D[i,j]],-1).reshape(-1,2); at.append(l); pr.append((abs(D[i,j])*m[i]*m[j]*p[:,None]*p[None]).ravel())
    pr=np.concatenate(pr); return np.vstack(at),pr/pr.sum()
def N1(L,p,U,m): L=L-p@L; return p@(np.abs(L@U.T)@m)
print('Lemma 4.1: ratio of the first moments N(omega_12)/N(omega) (mean removed), exact for finitely supported omega')
for k in(2,3,4,6):
    v=[]
    for _ in range(300):
        U=U_(rng.uniform(0,np.pi,k)); m=rng.uniform(.1,1,k); n=rng.integers(2,7); L=rng.normal(size=(n,2))*np.exp(rng.normal(size=(n,1))); p=rng.dirichlet(np.ones(n)*rng.choice([.3,1,3])); v.append(N1(*mix(L,p,U,m),U,m)/N1(L,p,U,m))
    print('   %d directions: smallest %.8f  largest %.4f'%(k,min(v),max(v)))
U=U_(np.array([0,np.pi/3,2*np.pi/3])); m=np.ones(3); l0=np.array([-U[0,1],U[0,0]])
L,p=np.array([l0,-l0]),np.array([.5,.5]); print('   hexagon, omega=(delta_l+delta_-l)/2 with l orthogonal to one direction: ratios of the first steps',end=' ')
for s in range(3): L2,p2=mix(L,p,U,m); print('%.5f'%(N1(L2,p2,U,m)/N1(L,p,U,m)),end=' '); L,i=np.unique(np.round(L2,9),axis=0,return_inverse=True); p=np.bincount(i.ravel(),p2)
print()
