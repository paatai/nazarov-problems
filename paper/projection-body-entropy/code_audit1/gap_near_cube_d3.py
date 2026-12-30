# Curated by Paata Ivanisvili
# Theorem 1.3, d=3: Delta(N)=Ent(a_1)-Ent(X_1) for f = indicator (plus small constant) of caps around the axes; MC over triangles, exact circle integrals
import numpy as np
rng=np.random.default_rng(3)
def run(H,M=400000,rho=None,name=''):
    # H[i][k]: half width of xi_k in cap i (uniform in xi); caps with equal masses 1/3 ; density wrt dx: f = c_i * (1+|xi|^2)^{3/2} / (4 prod H)
    others={0:(1,2),1:(0,2),2:(0,1)}
    def sample(m):
        lab=rng.integers(0,3,m); x=np.zeros((m,3)); 
        for i in range(3):
            J=lab==i; n=J.sum(); x[J,i]=1
            for k in others[i]: x[J,k]=rng.uniform(-H[i][k],H[i][k],n)
        nrm=np.linalg.norm(x,axis=1,keepdims=True)
        return x/nrm,lab
    X=[sample(M) for _ in range(3)]
    P=np.stack([x for x,_ in X],1); det=np.abs(np.linalg.det(P)); Z=det.mean()
    idx=rng.choice(M,size=120000,p=det/det.sum()); P=P[idx]
    def dens(x): # f(x) wrt surface measure, total mass 1 (both signs together -> half each)
        out=np.zeros(x.shape[:-1])
        for i in range(3):
            j,k=others[i]
            with np.errstate(divide='ignore',invalid='ignore'):
                a=np.abs(x[...,j]/x[...,i])<=H[i][j]; b=np.abs(x[...,k]/x[...,i])<=H[i][k]
            c=1/(3*4*H[i][j]*H[i][k])/2
            out+=np.where(a&b,c*np.abs(x[...,i])**-3,0)
        return out
    # X1 entropy: density of X1 = f(x) * E|det(x,.,.)| / Z
    Y=[sample(4000)[0] for _ in range(2)]
    C=np.cross(Y[0],Y[1])
    a=np.cross(P[:,1],P[:,2]); a/=np.linalg.norm(a,axis=1,keepdims=True)
    x1=P[:,0]
    def Edet(x):
        r=np.empty(len(x))
        for s in range(0,len(x),4000): r[s:s+4000]=np.abs(x[s:s+4000] @ C.T).mean(1)
        return r
    pX=dens(x1)*Edet(x1)/Z
    # a1: law of a: density = |..|: p(a)= (1/Z) * E|X.a| * g(a), g(a)= 1/2 * int int |y x y'|^2 f f = det int f y y^T on a^perp  (law formula (2.3): 1/(2Z)|x.a||y^y'|^2 -> (1/(2Z))*2 det * E|X.a|)
    S=sample(20000)[0]
    def EX(a):
        r=np.empty(len(a))
        for s in range(0,len(a),4000): r[s:s+4000]=np.abs(a[s:s+4000] @ S.T).mean(1)
        return r
    # circle integral: the circle a^perp crosses cap i: parametrise analytically with fine grid inside each cap
    def G(a):
        M2=np.zeros((len(a),3,3)); n=400; g,w=np.polynomial.legendre.leggauss(24)
        for i in range(3):
            j,k=others[i]
            # line a_i + a_j xi_j + a_k xi_k = 0 inside the rectangle; use the coordinate with larger |a| as dependent
            swap=np.abs(a[:,j])>np.abs(a[:,k]); jj=np.where(swap,k,j); kk=np.where(swap,j,k)
            r=np.arange(len(a)); aj=a[r,jj]; ak=a[r,kk]; ai=a[:,i]
            Hj=np.where(jj==j,H[i][j],H[i][k]); Hk=np.where(kk==k,H[i][k],H[i][j])
            # xi_k = -(ai+aj xi_j)/ak in [-Hk,Hk]
            with np.errstate(divide='ignore',invalid='ignore'):
                lo=np.where(aj!=0,np.minimum((-Hk*np.abs(ak)-ai)/aj,(Hk*np.abs(ak)-ai)/aj),-np.inf); hi=np.where(aj!=0,np.maximum((-Hk*np.abs(ak)-ai)/aj,(Hk*np.abs(ak)-ai)/aj),np.inf)
            lo=np.maximum(lo,-Hj); hi=np.minimum(hi,Hj); L=np.maximum(hi-lo,0)
            ok=(L>0)&(ak!=0)
            t=lo[:,None]+L[:,None]*(g+1)/2
            with np.errstate(divide='ignore',invalid='ignore'):
                xk=-(ai[:,None]+aj[:,None]*t)/ak[:,None]
            y=np.zeros((len(a),24,3)); y[:,:,i]=1
            y[r[:,None],np.arange(24)[None,:],jj[:,None]]=t; y[r[:,None],np.arange(24)[None,:],kk[:,None]]=xk
            nr=np.linalg.norm(y,axis=2); 
            dy=np.zeros((len(a),3)); dy[r,jj]=1
            with np.errstate(divide='ignore',invalid='ignore'): dy[r,kk]=-aj/ak
            # arclength element |y x dy|/|y|^2 dt
            ds=np.linalg.norm(np.cross(y,dy[:,None,:]),axis=2)/nr**2
            c=1/(3*4*H[i][j]*H[i][k])/2
            f=c*nr**3
            W=np.where(ok[:,None],f*ds*(w/2)[None,:]*L[:,None],0)
            u=y/nr[:,:,None]; u=np.nan_to_num(u); W=np.nan_to_num(W)
            M2+=2*np.einsum('nq,nqa,nqb->nab',W,u,u)
        # det on a^perp = sum of principal 2x2 minors (third eigenvalue 0)
        tr=np.trace(M2,axis1=1,axis2=2); tr2=np.einsum('nab,nba->n',M2,M2)
        return (tr**2-tr2)/2
    pa=EX(a)*G(a)/Z
    D=-np.log(pa)+np.log(pX); 
    A=np.mean([np.min(np.minimum(np.linalg.norm(s[:,None]-np.eye(3)[None],axis=2),np.linalg.norm(s[:,None]+np.eye(3)[None],axis=2)),axis=1).mean() for s in (S,)])
    inv=np.linalg.inv(P); na=np.linalg.norm(inv,axis=1); AA=inv/na[:,None,:]; ELam=np.mean(np.log(np.abs(np.linalg.det(P)))-np.log(np.abs(np.linalg.det(AA))))
    print('%-28s A=%.5f Delta=%.5f +-%.5f  E Lambda=%.5f  I=%.5f  Delta/A=%.3f  I/(A log 1/A)=%.3f'%(name,A,D.mean(),D.std()/np.sqrt(len(D)),ELam,D.mean()+ELam,D.mean()/A,(D.mean()+ELam)/(A*np.log(1/A))))
for e in (0.2,0.1,0.05,0.02,0.01):
    run([[None,e,e],[e,None,e],[e,e,None]],name='square caps eps=%g'%e)
for e in (0.2,0.1,0.05,0.02):
    n=e*e*0.1; run([[None,e,n],[e,None,n],[n,n,None]],name='flat caps eps=%g eta=%g'%(e,n))
