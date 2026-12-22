# Audit A2, own program (evidence only): d(K) = 8-|Pi K|/|K|^2 for random zonotopes K near the cube, and its growth r = d(Pi K)/d(K).
# r >= 1 always (class reduction), r = 1 exactly for solutions.  Everything is computed from the generators, without sampling.
import numpy as np
rng=np.random.default_rng(3)
def Pi(G): i,j=np.triu_indices(len(G),1); return 4*np.cross(G[i],G[j])
def merge(G):                                  # parallel generators are added
    G=G[np.linalg.norm(G,axis=1)>0]; return G
def vol(G):
    s=0.
    for a in range(len(G)-2):
        C=np.cross(G[a],G[a+1:]); T=np.abs(C@G[a+1:].T); s+=np.triu(T,1).sum()
    return 8*s
def P(G): return vol(Pi(G))/vol(G)**2
def zon(eps,kind,k=2):
    P_=[]
    for r in range(3):
        for _ in range(k):
            v=rng.normal(size=3)*(eps if kind=='equal' else np.array([[0,eps**2,eps],[eps,0,eps**2],[eps**2,eps,0]])[r] if kind=='chain' else eps*10**(-rng.uniform(0,3,3))); v[r]=1; P_.append(v*rng.uniform(.3,.7))
    if kind=='large':
        for i in range(3): v=rng.uniform(-1,1,3); v[i]*=eps*rng.uniform(0,1); P_.append(v*eps*rng.uniform(.2,1))
    return np.array(P_)
if __name__=='__main__':
    for kind in('equal','chain','scales','large'):
        for eps in(3e-2,1e-2,3e-3):
            R=[]
            for _ in range(8 if kind!='large' else 3):
                G=zon(eps,kind); a=8-P(G); H=Pi(G); b=8-P(H); R.append((b/a,a))
            R=np.array(R); print('%-7s eps=%.0e: 8-P(K) from %.1e to %.1e; r=(8-P(Pi K))/(8-P(K)) from %.4f to %.4f'%(kind,eps,R[:,1].min(),R[:,1].max(),R[:,0].min(),R[:,0].max()),flush=True)
    # two steps: K0 with 6 generators, Pi K0 (15), Pi^2 K0 (105), Pi^3 K0 (5460 generators); the second quotient belongs to a body with many small deviations
    import time
    for kind,eps in (('equal',1e-2),('scales',1e-2),('equal',1e-3),('chain',1e-2)):
        t0=time.time(); G=zon(eps,kind); G/=np.abs(G).max(); G1=Pi(G); G1/=np.abs(G1).max(); G2=Pi(G1); G2/=np.abs(G2).max(); d0=8-P(G); d1=8-P(G1); G3=Pi(G2).astype(np.float64); d2=8-vol(G3)/vol(G2)**2
        print('two steps, %-6s eps=%.0e: 8-P = %.3e, %.3e, %.3e; quotients %.3f, %.3f (%.0f s)'%(kind,eps,d0,d1,d2,d1/d0,d2/d1,time.time()-t0),flush=True)
