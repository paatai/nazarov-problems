# Curated by Paata Ivanisvili
# Own value iteration for finite trees (arbitrary probabilities, multipliers +-1), lower bounds for U*.
# State (a,b,s) on a grid, m=1.  One sweep: on every plane b=const the least concave majorant in (a,s) of the grid values
# (3D convex hull: every new value is realized by a split into at most 3 grid points), then the jump over s=Q in the limit
# W -> infinity:  U(z,s) >= U(z,s')+(s-s')*max_{z' on the line} U(z',Q)/Q ; then the same with a and b exchanged.
# Start: U=s-|x| for min(a,b)=0 (Lemma 1(b)), U=-|x| otherwise.  No formula of the paper is used.
import sys, numpy as np
from scipy.spatial import ConvexHull
def run(Q,B,n,m,sweeps,tolstop=2e-7):
    # grid: finer near 0 .. uniform; diagonal points are grid points
    g=np.linspace(0,B,n+1); s=1+(Q-1)*np.linspace(0,1,m+1)
    U=np.zeros((n+1,n+1,m+1)); X=np.abs(g[:,None]-g[None,:])/2
    U[:]=-X[:,:,None]
    U[0,:,:]=s[None,:]-g[:,None]/2; U[:,0,:]=s[None,:]-g[:,None]/2
    AA,SS=np.meshgrid(g,s,indexing='ij'); P=np.stack([AA.ravel(),SS.ravel()],1)
    # affine normalisation for qhull
    Pn=np.stack([P[:,0]/B,(P[:,1]-1)/(Q-1)],1)
    for it in range(sweeps):
        old=U.copy()
        for j in range(1,n+1):
            z=U[:,j,:].ravel()
            floor=z.min()-10*(1+abs(z).max())
            corners=np.array([[0,0,floor],[1,0,floor],[0,1,floor],[1,1,floor]])
            pts=np.concatenate([np.column_stack([Pn,z]),corners])
            H=ConvexHull(pts,qhull_options='QJ1e-13' if False else 'Qt').equations
            up=H[H[:,2]>1e-12]
            val=-(Pn@up[:,:2].T+up[:,3][None,:])/up[:,2][None,:]
            env=np.maximum(z,val.min(1)-1e-13).reshape(n+1,m+1)
            Gb=env[:,m].max()/Q
            for k in range(1,m+1): env[:,k]=np.maximum(env[:,k],env[:,k-1]+(s[k]-s[k-1])*Gb)
            env[0,:]=s-g[j]/2
            U[:,j,:]=env
        U=np.maximum(U,U.transpose(1,0,2))
        d=(U-old).max()
        if it%20==0: print("sweep",it,"max change %.2e"%d,flush=True)
        if d<tolstop: break
    print("sweeps",it+1,"last change %.2e"%d,flush=True)
    return g,s,U
if __name__=="__main__":
    Q=float(sys.argv[1]); B=float(sys.argv[2]); n=int(sys.argv[3]); m=int(sys.argv[4]); sw=int(sys.argv[5])
    g,s,U=run(Q,B,n,m,sw); np.savez(sys.argv[6],g=g,s=s,U=U)
