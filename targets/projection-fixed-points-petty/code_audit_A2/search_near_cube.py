# Audit A2, own program (evidence only): is there an approximate solution near the cube?  For a zonotope K with generators v_i (atoms of N)
#   Theta(x) = 8|K| - h_{Pi^2K}(x)/h_K(x) = (16/3) int m(x.z) dN^4 / h_K(x).   K is a solution iff Theta is constant; Theta = 0 for prisms.
# We minimise q = 1 - min Theta / max Theta over zonotopes with n generators; dev = sum of weight * |second largest component| / sum of weights measures the distance from the cube
# (up to prisms).  Every component is 1e-7*sinh(p), so all scales and signs are open to the search (evolution strategy with diagonal covariance).
import numpy as np, itertools, sys, time
rng=np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 0)
def grid(k): i=np.arange(k)+.5; z=1-i/k; ph=np.pi*(1+5**.5)*i; s=np.sqrt(1-z*z); return np.c_[s*np.cos(ph),s*np.sin(ph),z]
X0=np.vstack([grid(90),[v for v in itertools.product([-1,0,1],repeat=3) if v>(0,0,0)]]).astype(float); X0/=np.linalg.norm(X0,axis=1)[:,None]
def fine():                                     # directions near the coordinate planes and near the axes, on the scales 10^-1, ..., 10^-5: generic grids do not see them
    R=[]; g=np.random.default_rng(99)
    for i in range(3):
        for s in range(1,6):
            for _ in range(8): t=g.uniform(0,2*np.pi); x=np.insert([np.cos(t),np.sin(t)],i,10.**-s*g.uniform(.3,3)*g.choice([-1,1])); R.append(x)
            for u in range(s,6): R.append(np.insert(np.array([10.**-s,10.**-u])*g.uniform(.3,3,2)*g.choice([-1,1],2),i,1)); R.append(np.insert(np.array([10.**-u,10.**-s])*g.uniform(.3,3,2)*g.choice([-1,1],2),i,1))
    R=np.array(R); return R/np.linalg.norm(R,axis=1)[:,None]
if len(sys.argv)>3: X0=np.vstack([X0,fine()])
def theta(V,X=X0):
    n=len(V); C=np.array(list(itertools.combinations(range(n),4))); a,b,c,d=(V[C[:,k]] for k in range(4)); det=lambda p,q,r: np.einsum('ij,ij->i',p,np.cross(q,r)); P=X@V.T
    q=np.stack([det(b,c,d)*P[:,C[:,0]],-det(a,c,d)*P[:,C[:,1]],det(a,b,d)*P[:,C[:,2]],-det(a,b,c)*P[:,C[:,3]]]); pos=(q>0).sum(0); m=np.where((pos==2)&((q<0).sum(0)==2),np.abs(q).min(0),0)
    return 16/3*24*m.sum(1)/np.abs(P).sum(1)
def build(p,reg):
    p=p.reshape(-1,3); V=np.zeros((len(p),3)); o=np.array([[1,2],[0,2],[0,1]])[reg]; r=np.arange(len(p)); V[r,reg]=1; Y=np.clip(1e-7*np.sinh(np.clip(p[:,1:],-17,17)),-1,1); V[r[:,None],o]=Y; w=np.exp(np.clip(p[:,0],-14,1)); return V*w[:,None],w,np.abs(Y)
def f(p,reg,lim,full=False):
    V,w,Y=build(p,reg); t=theta(V); dev=(w*Y.max(1)).sum()/w.sum(); q=1-t.min()/max(t.max(),1e-300); M=np.array([w[reg==i].sum() for i in range(3)]); pen=max(0,np.log(dev/lim))*3+max(0,-np.log(M.min()/M.max()/.05))+(3 if t.max()<1e-13*np.abs(V).sum()**3 else 0)
    return (q,dev,t.min(),t.max()) if full else q+pen
def es(reg,lim,T):
    d=3*len(reg); L=16; mu=8; W=np.log(mu+.5)-np.log(np.arange(1,mu+1)); W/=W.sum(); me=1/(W**2).sum(); cs=(me+2)/(d+me+5); ds=1+cs; cc=4/(d+4); c1=2/((d+1.3)**2+me)*(d+2)/3; cm=min(1-c1,2*(me-2+1/me)/((d+2)**2+me)*(d+2)/3); chi=np.sqrt(d)*(1-1/(4*d)+1/(21*d*d))
    m=np.c_[rng.normal(size=len(reg))-1,rng.uniform(4,14,(len(reg),2))*rng.choice([-1,1],(len(reg),2))].ravel(); s=1.; C=np.ones(d); ps=np.zeros(d); pc=np.zeros(d); t0=time.time(); best=(9,m)
    while time.time()-t0<T and s>1e-7:
        Z=rng.normal(size=(L,d)); Y=Z*np.sqrt(C); F=np.array([f(m+s*y,reg,lim) for y in Y]); o=F.argsort()[:mu]
        if F[o[0]]<best[0]: best=(F[o[0]],m+s*Y[o[0]])
        y=W@Y[o]; m=m+s*y; ps=(1-cs)*ps+np.sqrt(cs*(2-cs)*me)*y/np.sqrt(C); pc=(1-cc)*pc+np.sqrt(cc*(2-cc)*me)*y; C=(1-c1-cm)*C+c1*pc**2+cm*(W@Y[o]**2); s*=np.exp(cs/ds*(np.linalg.norm(ps)/chi-1))
    return best
if __name__=='__main__':
    tot=float(sys.argv[2]) if len(sys.argv)>2 else 60
    for lim in ((3.,.3,.1,.03,.01,.003) if len(sys.argv)<4 else (3.,.3,.1,.03,.01)):
        res=[]; t0=time.time()
        while time.time()-t0<tot:
            n=int(rng.choice([9,12,14])); reg=np.sort(np.r_[0,1,2,rng.integers(0,3,n-3)]); b,p=es(reg,lim,tot/3); res.append((f(p,reg,lim,True),n))
        res.sort(key=lambda z:z[0][0]); q,dev,lo,hi=res[0][0]; print('dev <= %.3f: %2d runs, smallest 1-minTheta/maxTheta = %.4f (dev=%.4f, max Theta=%.2e, n=%d); other runs: %s'%(lim,len(res),q,dev,hi,res[0][1],[round(z[0][0],3) for z in res[1:6]]),flush=True)
