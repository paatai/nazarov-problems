# Curated by Paata Ivanisvili
# n017 B3, attack (6). Thin slab limit of R_1 in the plane: points x=(t_i,u_i), y=(s_j,v_j) with |t|,|s| << distances; kernel (t-s)K(u-v), K of order 3 (N=n+1=3).
# Maximizes  rho = |T|^2 / max( tests on 1_I(alpha+beta s) for T, on 1_I(alpha+beta t) for T*, A^2 )  over positions, t, s and masses (L-BFGS, gradient by batched differences).
# Theorem B9 (tests on intervals only are used in its proof) predicts: bounded for K>0. Compared with sign changing K.
import numpy as np, sys, time, warnings; warnings.filterwarnings('ignore')
from scipy.optimize import minimize
def K(u,kind):
    a=np.abs(u)**-3
    if kind=='pos': return a
    if kind=='sgn': return np.sign(u)*a
    if kind=='osc': return a*np.cos(np.pi*np.log2(np.abs(u)))
def gen(B,S,two):            # largest eigenvalue of the 2x2 pencil B - lam S (S possibly singular)
    a,b,c=B; p,q,r=S
    # orthonormalize: e1=1/sqrt(p); e2=(s-m)/sd, m=q/p, var=r-q^2/p
    m=q/p; var=np.maximum(r-q*m,0); ok=var>1e-13*(np.abs(r)+1e-300)
    A=a/p; C=np.where(ok,(c-2*m*b+m*m*a)/np.where(ok,var,1),0); D=np.where(ok,(b-m*a)/np.sqrt(p*np.where(ok,var,1)),0)
    return (A+C)/2+np.sqrt(((A-C)/2)**2+D*D)
def terms(P,pat,kind,n):
    # P: batch x dim ; pat: boolean array of length 2n (True = x point)
    b=P.shape[0]; g=P[:,:2*n-1]; ts=P[:,2*n-1:4*n-1]; lm=P[:,4*n-1:]
    pos=np.concatenate([np.zeros((b,1)),np.cumsum(np.exp(g),1)],1); m=np.exp(lm)
    ix=np.where(pat)[0]; iy=np.where(~pat)[0]
    u,v,t,s,w,sg=pos[:,ix],pos[:,iy],ts[:,ix],ts[:,iy],m[:,ix],m[:,iy]
    T=(t[:,:,None]-s[:,None,:])*K(u[:,:,None]-v[:,None,:],kind)
    M=np.sqrt(w)[:,:,None]*T*np.sqrt(sg)[:,None,:]
    N2=np.linalg.eigvalsh(M @ np.swapaxes(M,1,2))[:,-1]
    def tests(T,w,sg,s):     # output weight w (axis 1), input mass sg (axis 2)
        z=np.zeros((b,n,1)); c1=np.concatenate([z,np.cumsum(T*sg[:,None,:],2)],2); c2=np.concatenate([z,np.cumsum(T*(sg*s)[:,None,:],2)],2)
        i,j=np.triu_indices(n+1,1); m1=c1[:,:,j]-c1[:,:,i]; m2=c2[:,:,j]-c2[:,:,i]; W=w[:,:,None]
        B=((W*m1*m1).sum(1),(W*m1*m2).sum(1),(W*m2*m2).sum(1))
        z=np.zeros((b,1)); q=[np.concatenate([z,np.cumsum(sg*s**k,1)],1) for k in (0,1,2)]
        return gen(B,tuple(x[:,j]-x[:,i] for x in q),True)
    t1=tests(T,w,sg,s); t2=tests(np.swapaxes(T,1,2),sg,w,t)
    def Aq(u,w,t,v,sg,s):    # sup over intervals R=[p_a,p_b]: int_R int (t-s)^2 (l+|v-c|)^-6
        a,bb=np.triu_indices(2*n,1); l=pos[:,bb]-pos[:,a]; c=(pos[:,bb]+pos[:,a])/2
        z=np.zeros((b,1)); W=[np.concatenate([z,np.cumsum(w*t**k,1)],1) for k in (0,1,2)]
        isx=np.isin(np.arange(2*n),ix if u is u_ else iy).astype(int); cnt=np.concatenate([[0],np.cumsum(isx)])
        W=[x[:,cnt[bb+1]]-x[:,cnt[a]] for x in W]
        k=(l[:,:,None]+np.abs(v[:,None,:]-c[:,:,None]))**-6*sg[:,None,:]
        return (k*(W[2][:,:,None]-2*s[:,None,:]*W[1][:,:,None]+s[:,None,:]**2*W[0][:,:,None])).sum(2)
    u_=u; A1=Aq(u_,w,t,v,sg,s); A2=Aq(v,sg,s,u,w,t)
    return N2,t1,t2,A1,A2
def F(P,pat,kind,n,q=14.,useA=True):
    N2,t1,t2,A1,A2=terms(P,pat,kind,n)
    X=np.concatenate([t1,t2]+([A1,A2] if useA else []),1); X=np.maximum(X,1e-300); mx=X.max(1,keepdims=True)
    return np.log(N2)-(np.log(mx[:,0])+np.log(((X/mx)**q).sum(1))/q)
def ratio(p,pat,kind,n):
    N2,t1,t2,A1,A2=terms(p[None],pat,kind,n); return N2[0]/max(t1.max(),t2.max(),A1.max(),A2.max()),N2[0]/max(t1.max(),t2.max()),np.sqrt(max(A1.max(),A2.max())/N2[0])
def run(n,kind,rng,it,p0=None,pat=None):
    if pat is None:
        pat=np.zeros(2*n,bool); pat[rng.permutation(2*n)[:n]]=True
    if p0 is None:
        p0=np.concatenate([rng.uniform(-8,0,2*n-1),rng.normal(size=2*n)*10**rng.uniform(-1.5,.5,2*n),rng.normal(size=2*n)*2])
    d=len(p0); h=1e-6
    def fg(p):
        Q=np.concatenate([p[None],p[None]+h*np.eye(d)]); f=F(Q,pat,kind,n); g=(f[1:]-f[0])/h
        if not np.all(np.isfinite(f)): return 1e3,np.zeros(d)
        return -f[0],-g
    r=minimize(fg,p0,jac=True,method='L-BFGS-B',options=dict(maxiter=it,maxfun=int(1.3*it)),bounds=[(-14,3)]*(2*n-1)+[(-60,60)]*(2*n)+[(-60,60)]*(2*n))
    return ratio(r.x,pat,kind,n),r.x,pat
if __name__=='__main__':
    rng=np.random.default_rng(int(sys.argv[3]) if len(sys.argv)>3 else 1); T0=time.time(); lim=float(sys.argv[2]) if len(sys.argv)>2 else 60
    for n in [int(a) for a in sys.argv[1].split(',')]:
        for kind in ('pos','sgn','osc'):
            best=(0,0,0); cnt=0; t0=time.time()
            while time.time()-t0<lim:
                try: r,_,_=run(n,kind,rng,250)
                except np.linalg.LinAlgError: continue
                cnt+=1
                if r[0]>best[0]: best=r
            print('n=%2d K=%s: best |T|^2/max(tests,A^2)=%.3f  (|T|^2/max(tests)=%.3f, A/|T|=%.2f)  %d starts'%(n,kind,best[0],best[1],best[2],cnt),flush=True)
