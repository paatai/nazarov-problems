# Curated by Paata Ivanisvili
# general low-dimensional search for (M*) in the strong form sum B_i I_ii, B=1+kappa(1-C), measures invariant under a finite group (C and I diagonal)
import sys, time
from low import *
from hlp import LazyLP
def sphere_pts(G,ang,seed=0):
    # points of a fine Fibonacci net reduced to orbit representatives with angular distance > ang
    n=int(16/ang**2); i=np.arange(n)+0.5; ph=np.arccos(1-2*i/n); th=np.pi*(1+5**0.5)*i
    P=np.c_[np.sin(ph)*np.cos(th),np.sin(ph)*np.sin(th),np.cos(ph)]
    special=np.array([[1,0,0],[0,0,1],[1,1,0],[1,1,1],[0,1,0],[0,1,1],[1,0,1]],float); special/=np.linalg.norm(special,axis=1)[:,None]
    P=np.concatenate([special,P]); reps=[]
    for p in P:
        img=np.einsum('gij,j->gi',G,p)
        if all(np.min(np.linalg.norm(img-q,axis=1))>ang for q in reps): reps.append(p)
    return np.array(reps)
def circle_pts(G,ang):
    n=int(8*np.pi/ang); reps=[]
    for k in range(n):
        p=np.array([np.cos(2*np.pi*k/n),np.sin(2*np.pi*k/n)]); img=np.einsum('gij,j->gi',G,p)
        if all(np.min(np.linalg.norm(img-q,axis=1))>ang for q in reps): reps.append(p)
    return np.array(reps)
def polar_grid(G,d,R,h0,slope,off=1.3):
    X=[np.zeros(d)];H=[h0]; r=off*h0
    while r<R:
        h=max(h0,slope*r); A=sphere_pts(G,off*h/r) if d==3 else circle_pts(G,off*h/r)
        for a in A: X.append(r*a);H.append(h)
        r+=off*h
    return np.array(X),np.array(H)
class P3:
    def __init__(self,X,H,s,G,kappa,nt=30,tmax=None):
        self.X,self.H,self.s,self.G,self.kap=X,H,s,G,kappa; self.d=X.shape[1]; N=len(X)
        out=quad(X,H,s,G); self.Q=[(out[i,i]+out[i,i].T)/2 for i in range(self.d)]
        S,self.w=cov(X,H,s,G); self.S=np.array([S[:,i,i] for i in range(self.d)])
        self.th0=theta(np.zeros((1,self.d)),[1.0],X,H,s,G)[0]
        tmax=tmax or 4*np.linalg.norm(X,axis=1).max()**2
        ts=np.unique(np.concatenate([np.exp(np.linspace(np.log(0.35*H.min()**2),np.log(tmax),nt)),[0.7,0.8,0.9,0.95,1.05,1.1,1.2,1.35]]))
        Z=[];T=[]
        for t in ts:
            sel=(H**2<=6*t)&((np.linalg.norm(X,axis=1)**2<=60*t+4)|(H**2>=0.05*t))
            for x in X[sel]: Z.append(x);T.append(t)
        self.Z=np.array(Z);self.T=np.array(T); keep=~((np.linalg.norm(self.Z,axis=1)<1e-9)&(np.abs(self.T-1)<1e-9)); self.Z=self.Z[keep];self.T=self.T[keep]
        self.A=theta(self.Z,self.T,X,H,s,G); self.eq=np.array([self.th0,self.S.sum(0)-s*self.w])
        self.L=LazyLP(self.A,self.eq,[1.0,0.0])
    def B(self,m): return 1+self.kap*(1-self.S @ m)
    def J(self,m): b=self.B(m); return sum(b[i]*(m @ self.Q[i] @ m) for i in range(self.d))
    def grad(self,m):
        b=self.B(m); g=0
        for i in range(self.d): q=self.Q[i] @ m; g=g+2*b[i]*q-self.kap*(m @ q)*self.S[i]
        return g
    def lp(self,g): return self.L.solve(g)
    def slp(self,m,iters=40,tol=1e-6):
        val=self.J(m)
        for it in range(iters):
            x=self.lp(self.grad(m))
            if x is None: return None
            d=x-m; ls=np.linspace(0,1,201); v=np.array([self.J(m+l*d) for l in ls]); k=v.argmin()
            if v[k]>val-tol: break
            m=m+ls[k]*d; val=v[k]
        return val,m
if __name__=="__main__":
    kind=sys.argv[1]; s=float(sys.argv[2]); kf=float(sys.argv[3]); h0=float(sys.argv[4]); R=float(sys.argv[5]); slope=float(sys.argv[6]); starts=int(sys.argv[7])
    if kind=='Oh': G=groupOh()
    elif kind.startswith('D3h_'): G=groupDnh(int(kind[4:]))
    elif kind.startswith('D2_'): G=groupD(int(kind[3:]))
    d=G.shape[1]; X,H=polar_grid(G,d,R,h0,slope); t0=time.time(); P=P3(X,H,s,G,kf*(s-1)); print(kind,'s',s,'N',len(X),'cons',len(P.A),'setup %.0f'%(time.time()-t0),flush=True)
    rng=np.random.default_rng(2); best=None
    # value of the cone |x|^{-(d-s)}dx is a benchmark
    cone=np.linalg.norm(X,axis=1); vol=H**d; vol[0]*=0.5
    for st in range(starts):
        g=rng.standard_normal(len(X))*P.w*(1+ (rng.random()<0.5)*np.abs(X @ rng.standard_normal(d))) if st>0 else -P.w*np.exp(-0.1*cone**2)*0+P.Q[0].sum(0)
        if len(sys.argv)>8 and sys.argv[8]=='plane':
            z=np.abs(X[:,-1]); g=-P.w*(z<1e-6)*(1+0.3*rng.random(len(X))*(st>0))
            if st>=2: g=g-0.3*P.w*(z<2.5*h0)*rng.random(len(X))*np.exp(-0.5*(X**2).sum(1)*rng.random())
        m0=P.lp(g)
        if m0 is None: print('infeasible'); break
        r=P.slp(m0)
        if r is None: continue
        if best is None or r[0]<best[0]-1e-5:
            best=r; m=r[1]; w=P.w*m; o=np.argsort(-w)[:14]
            print('%s s=%.2f kappa=%.2f start %d J=%.5f  I_ii='%(kind,s,P.kap,st,r[0]),np.round([m @ q @ m for q in P.Q],4),'C=',np.round(P.S @ m,3),'(%.0fs)'%(time.time()-t0),[(np.round(X[i],2).tolist(),round(float(w[i]),3)) for i in o if w[i]>0.01],flush=True)
