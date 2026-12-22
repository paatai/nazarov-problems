# Curated by Paata Ivanisvili
# Check of the exact fractional tiling by balls: for finite Z and y in the interior of conv(Z), y not in Z,
#   sum_i sigma{ w : |y - z_i - T_i(w) w| < T_i(w) } = 1,   T_i(w) = exit time of the ray z_i + tau w from the Voronoi cell of z_i.
# For comparison the same sum for cubes (sup norm, cone measure), where it is not constant.
import numpy as np, sys
rng=np.random.default_rng(int(sys.argv[1]))
def dirs(n,S):
    if n==1: return np.array([[1.0],[-1.0]])
    if n==2:
        a=(np.arange(S)+rng.uniform())*2*np.pi/S; return np.stack([np.cos(a),np.sin(a)],1)
    w=rng.normal(size=(S,n)); return w/np.linalg.norm(w,axis=1)[:,None]
def ball_sum(n,Z,Y,S):
    tot=np.zeros(len(Y)); 
    for i in range(len(Z)):
        w=dirs(n,S); d=np.delete(Z,i,0)-Z[i]; s=w@d.T
        T=np.where(s>0,(d**2).sum(1)[None]/(2*np.where(s>0,s,1)),np.inf).min(1)
        fin=np.isfinite(T); 
        for k,y in enumerate(Y):
            e=y-Z[i]; sy=w@e
            tau0=np.where(sy>0,(e@e)/(2*np.where(sy>0,sy,1)),np.inf)
            tot[k]+=np.mean(fin&(tau0<T))
    return tot
def cube_sum(n,Z,Y,S):
    tot=np.zeros(len(Y))
    for i in range(len(Z)):
        w=rng.uniform(-1,1,(S,n)); f=rng.integers(0,n,S); w[np.arange(S),f]=rng.choice([-1,1],S)
        def tau(A):
            d=(A-Z[i])[None]
            with np.errstate(divide='ignore',invalid='ignore'):
                q=np.where(d>0,d/(1+w[:,None,:]),np.where(d<0,-d/(1-w[:,None,:]),0.0))
            return q.max(-1)
        T=tau(np.delete(Z,i,0)).min(1); t0=tau(Y)
        tot+=((t0<T[:,None])&np.isfinite(T)[:,None]).mean(0)
    return tot
for n,N,S in [(1,6,2),(2,12,40000),(2,40,20000),(3,30,40000),(4,60,20000),(6,200,8000)]:
    res=[];resc=[]
    for trial in range(4):
        Z=rng.normal(size=(N,n)); 
        lam=rng.dirichlet(np.ones(N),size=5); Y=lam@Z
        res+=list(ball_sum(n,Z,Y,S)); 
        if n>1: resc+=list(cube_sum(n,Z,Y,min(S,4000)))
    print("n",n,"N",N,"balls: min %.4f max %.4f"%(min(res),max(res)), "" if n==1 else "| cubes: min %.3f max %.3f"%(min(resc),max(resc)),flush=True)
