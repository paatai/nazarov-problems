# Audit A, own program: Pi^2 near prisms, for random polytopes K = conv of the perturbed vertices of a prism. No Monte Carlo: all generators are computed.
# K1 = Pi^2K/(8|K|), K2 = Pi^2K1/(8|K1|).  F = min over (l,tau) of the integral of min(|v3-l.v'|,H(v'-v3 tau)) dN.  A solution K1 would have F(K2)/F(K1) = kappa <= 1.
import numpy as np
from scipy.spatial import ConvexHull
from scipy.optimize import minimize
rng=np.random.default_rng(5)
def facet_gens(V):
    h=ConvexHull(V); c=V.mean(0); G=[]
    for s,e in zip(h.simplices,h.equations):
        n=.5*np.cross(V[s[1]]-V[s[0]],V[s[2]]-V[s[0]]); n*=np.sign(n@e[:3]); G.append(n)
    G=np.array(G); k=(G[:,2]>1e-12)|((abs(G[:,2])<=1e-12)&((G[:,1]>1e-12)|((abs(G[:,1])<=1e-12)&(G[:,0]>0)))); return G[k],h.volume      # Pi K = sum over the pairs of [-n,n]
def Pi(G):                                                     # generators of Pi(sum [-v,v])
    i,j=np.triu_indices(len(G),1); return 4*np.cross(G[i],G[j])
def vol(G): return abs(np.einsum('ia,jb,kc,abc->ijk',G,G,G,EPS)).sum()*4/3
EPS=np.array([[[ (a-b)*(b-c)*(c-a)/2 for c in range(3)] for b in range(3)] for a in range(3)])
def F(G,U,m):
    def f(q,g=G):
        a=np.abs(g[:,2]-g[:,:2]@q[:2]); p=g[:,:2]-g[:,2:]*q[2:]; h=np.zeros(len(g))
        for u,w in zip(U,m): h+=w*np.abs(p[:,0]*u[1]-p[:,1]*u[0])
        return np.minimum(a,h).sum()
    # merge almost parallel generators only for the search of the minimiser; the value is computed with all generators
    best=None; g=G if len(G)<3000 else G[rng.choice(len(G),3000,p=(w:=np.linalg.norm(G,axis=1))/w.sum())]
    if len(G)>=3000: g=g/np.linalg.norm(g,axis=1)[:,None]*w.sum()/3000
    for s in range(3):
        o=minimize(f,rng.normal(size=4)*1e-4*s,args=(g,),method='Powell',options=dict(xtol=1e-7,ftol=1e-10,maxiter=4000)); best=o if best is None or o.fun<best.fun else best
    if len(G)>=3000:
        o=minimize(f,best.x,method='Nelder-Mead',options=dict(initial_simplex=best.x+np.vstack([np.zeros(4),np.eye(4)*3e-4]),maxfev=(60 if len(G)<10**6 else 12))); return min(o.fun,f(best.x),f(np.zeros(4)))
    return best.fun
def run(name,t,m,eta,trials):
    U=np.c_[np.cos(t),np.sin(t)]; m=np.array(m,float); S=np.array(np.meshgrid(*[[-1,1]]*len(t))).reshape(len(t),-1).T@(U*m[:,None]); S=S[ConvexHull(S).vertices]; out=[]
    for _ in range(trials):
        top=np.c_[S,np.ones(len(S))]+eta*rng.normal(size=(len(S),3)); V=np.vstack([top,-top]); G,v=facet_gens(V); G1=Pi(G)/(8*v); v1=vol(G1); G2=Pi(Pi(G1))/(8*v1) if len(G1)<100 else None
        f1=F(G1,U,m); f2=F(G2,U,m); out.append((f1,f2/f1))
    r=np.array(out)[:,1]; print('%-34s eta=%.0e  F(K1) from %.1e to %.1e   F(K2)/F(K1): smallest %.4f  median %.4f  largest %.4f'%(name,eta,min(o[0] for o in out),max(o[0] for o in out),r.min(),np.median(r),r.max()),flush=True)
for eta in(1e-2,1e-3,1e-4):
    run('regular hexagon',[0,np.pi/3,2*np.pi/3],[1/3]*3,eta,8)
    run('hexagon with one short side',[.1,.8,1.6],[.5,.15,.45],eta,8)
    run('hexagon, almost a parallelogram',[.1,.8,1.6],[.5,.03,.47],eta,8)
    run('square (parallelepiped)',[0,np.pi/2],[.5,.5],eta,8)
run('regular octagon',[0,np.pi/4,np.pi/2,3*np.pi/4],[1/4]*4,1e-2,2)
