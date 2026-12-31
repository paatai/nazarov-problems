# Curated by Paata Ivanisvili
# Lower bounds for U^(d) (dyadic cubes in R^d, multipliers +-1): as trees.py, but the jump over s=Q has probability 2^-d:
# g(P) >= v g(P+) + (1-v) max_k [ U(P-,s_k) + p(Q-s_k) ],  p=g(P+)/Q>0, P=vP+ +(1-v)P-, on coordinate lines (Lemma 1(a) with w-=s_k).
import sys, numpy as np
from scipy.spatial import ConvexHull
GR=np.array([0,1/64,1/32,1/16,1/8,3/16,1/4,5/16,3/8,7/16,1/2,5/8,3/4,7/8,1,1.25,1.5,1.75,2,2.25,2.5,3,3.5,4,5,6,8.0])
def SR(Q):
    x=np.concatenate([2.0**-np.arange(0,13),[0],[3/4,3/8,3/16,7/8,5/8]]); return np.sort(np.unique(Q-(Q-1)*x))
def run(Q,B,n,m,d,sweeps,tolstop=1e-6):
    v=2.0**-d; g=GR.copy(); n=len(g)-1; B=g[-1]; s=SR(Q); m=len(s)-1
    U=np.zeros((n+1,n+1,m+1)); U[:]=-(np.abs(g[:,None]-g[None,:])/2)[:,:,None]
    U[0,:,:]=s[None,:]-g[:,None]/2; U[:,0,:]=s[None,:]-g[:,None]/2
    AA,SS=np.meshgrid(g,s,indexing='ij'); Pn=np.stack([AA.ravel()/B,(SS.ravel()-1)/(Q-1)],1)
    neg=-np.array([0.5,1,2,4])                                       # some points b+<0, where g=Q-(a-b+)/2
    for it in range(sweeps):
        old=U.copy()
        for j in range(1,n+1):                                        # plane a=g[j] fixed, second coordinate moves
            z=U[j,:,:].ravel(); fl=z.min()-10*(1+abs(z).max())
            pts=np.concatenate([np.column_stack([Pn,z]),np.array([[0,0,fl],[1,0,fl],[0,1,fl],[1,1,fl]])])
            H=ConvexHull(pts).equations; up=H[H[:,2]>1e-12]
            env=np.maximum(z,(-(Pn@up[:,:2].T+up[:,3][None,:])/up[:,2][None,:]).min(1)-1e-13).reshape(n+1,m+1)
            env[0,:]=s-g[j]/2
            bp=np.concatenate([neg,g]); gp=np.concatenate([Q-(g[j]-neg)/2,env[:,m]])
            bm=(g[:,None]-v*bp[None,:])/(1-v)                         # P- for (b,b+)
            ok=(gp[None,:]>0)&(bm>=0)&(bm<=B)
            i0=np.clip(np.searchsorted(g,bm,side='right')-1,0,n-1); f=np.clip((bm-g[i0])/(g[i0+1]-g[i0]),0,1)
            Um=(1-f)[:,:,None]*env[i0,:]+f[:,:,None]*env[i0+1,:]
            p=gp/Q; cand=v*gp[None,:]+(1-v)*(Um+p[None,:,None]*(Q-s)[None,None,:]).max(2)
            cand=np.where(ok,cand,-1e9).max(1)
            env[:,m]=np.maximum(env[:,m],cand); env[0,:]=s-g[j]/2
            U[j,:,:]=env
        U=np.maximum(U,U.transpose(1,0,2)); dd=(U-old).max()
        if dd<tolstop: break
    D=np.array([U[i,i,m] for i in range(n+1)]); pos=np.where(D>1e-7)[0].max()
    kap=1-1/Q; ia=[1,2,3]; bs=[1.5,1,0.75,0.5,0.375,0.25,0.1875]
    for i in ia: print("  a=%.4f: [ab/4-h]/(kap a^2) at b=1.5,1,3/4,1/2,3/8,1/4,3/16: "%g[i]+" ".join("%.4f"%((g[i]*b/4-(U[i,int(np.argmin(abs(g-b))),m]-Q+(g[i]+b)/2))/(kap*g[i]**2)) for b in bs))
    print("Q=%g d=%d n=%d m=%d sweeps %d last %.1e: g(b,b) at b=4,4.5,5,5.5,6: %s ; largest b with g>0: %.3f (%.2e)"%(Q,d,n,m,it+1,dd," ".join("%.5f"%np.interp(x,g,D) for x in (4,4.5,5,5.5,6)),g[pos],D[pos]),flush=True)
if __name__=="__main__": run(float(sys.argv[1]),float(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]),int(sys.argv[6]))
