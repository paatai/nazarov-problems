# Curated by Paata Ivanisvili
# Search (heuristic, cutting planes) for a pointwise proof that int B(grad w) decreases in t, dimension n, m equal functions, field of i = M.
# Data at a point (s = t = 1): X = m(mA+G), y = grad s = m b, delta = m(m-1) tr A, h = w_tt = kappa-1, -delta_t = m(m-1)|b|^2 (at least),
#   A >= 0, kappa A >= b b^T, G >= -I, tr G = (1-kappa)/m - tr A.   Unknown: homogeneous functions rho^d P(c), c = s/rho, P polynomials.
import numpy as np, sys
from numpy.polynomial import polynomial as Po
from scipy.optimize import linprog
n=int(sys.argv[1]); m=int(sys.argv[2]); q=float(sys.argv[3]); deg=int(sys.argv[4]); rounds=int(sys.argv[5]); seed=int(sys.argv[6]) if len(sys.argv)>6 else 0
rng=np.random.default_rng(seed); eps_top=0.05; use=sys.argv[7] if len(sys.argv)>7 else 'MBNZST'   # blocks: B=B_3, M, N=beta, Z=zeta, S,T = space-time forms; B_2 = |F|^q is fixed
def ds(d,P): return Po.polyadd(d*np.concatenate([[0],P]),Po.polysub(Po.polyder(P) if len(P)>1 else [0.],np.concatenate([[0,0],Po.polyder(P) if len(P)>1 else [0.]])))   # f_s = rho^{d-1}(d c P+(1-c^2)P')
def dr(d,P): return Po.polysub(d*np.asarray(P,float),np.concatenate([[0],Po.polyder(P) if len(P)>1 else [0.]]))                                                 # f_r = r rho^{d-2}(dP-cP')
def val(d,P,rho,c): return rho**d*Po.polyval(c,P)
def sample(K):
    kind=rng.integers(0,4,K); L=rng.normal(size=(K,n,n))*(10**rng.uniform(-1.5,0,(K,1,n))); L[kind==1,:,1:]=0; A=L @ L.transpose(0,2,1)*rng.uniform(0,1,(K,1,1))**2*rng.choice([.02,.2,1.],(K,1,1)); 
    tra=np.trace(A,axis1=1,axis2=2); cap=n+1/m; f=np.where(tra>.98*cap,.98*cap/np.maximum(tra,1e-9)*rng.uniform(0,1,K),1.); A=A*f[:,None,None]; L=L*0; tra=np.trace(A,axis1=1,axis2=2)
    kmax=1+m*(n-tra); kap=kmax*np.where(rng.random(K)<.3,rng.uniform(0,1,K),np.where(rng.random(K)<.5,10**rng.uniform(-3,0,K),1-10**rng.uniform(-3,0,K)))
    g=rng.normal(size=(K,n)); w,U=np.linalg.eigh(A); half=(U*np.sqrt(np.maximum(w,0))[:,None,:]); u=g/np.linalg.norm(g,axis=1)[:,None]*np.where(rng.random(K)<.6,1,rng.random(K))[:,None]; b=np.sqrt(kap)[:,None]*np.einsum('kij,kj->ki',half,u)
    tr=(1-kap)/m-tra+n; Q=rng.normal(size=(K,n,n)); k2=rng.integers(0,3,K); Q[k2==1,:,1:]=0; S=Q @ Q.transpose(0,2,1); S=S/np.trace(S,axis1=1,axis2=2)[:,None,None]*np.maximum(tr,0)[:,None,None]; S[k2==2]=np.eye(n)*(np.maximum(tr,0)[k2==2]/n)[:,None,None]
    G=S-np.eye(n); return A,b,G,kap
r_grid=np.concatenate([[1e-3],np.geomspace(.05,60,30)])
def features(A,b,G,kap,r):
    X=m*(m*A+G); y=m*b; de=m*(m-1)*np.trace(A,axis1=1,axis2=2); h=kap-1; T=np.trace(X,axis1=1,axis2=2); mdt=m*(m-1)*(b**2).sum(1)
    Xee=X[:,0,0]; Xe=X[:,0,:]; ye=y[:,0]; y2=(y**2).sum(1); X2=(X**2).sum((1,2)); Xe2=(Xe**2).sum(1); eXy=(Xe*y).sum(1); rho=np.sqrt(1+r*r); c=1/rho
    f=[]
    def B2(P):      # second-order functional with full N=B_s (M=0)
        Ps=ds(q,P);Pr=dr(q,P); Bs=val(q-1,Ps,rho,c); Brr_r=val(q-2,Pr,rho,c); Bss=val(q-2,ds(q-1,Ps),rho,c); Bsr=r*val(q-3,dr(q-1,Ps),rho,c); Brr=Brr_r+r*r*val(q-4,dr(q-2,Pr),rho,c)
        tr2=Brr*(Xe2+ye**2)+Brr_r*(X2-Xe2+y2-ye**2)+2*Bsr*(eXy+h*ye)+Bss*(y2+h*h)
        return tr2-de*(Brr*Xee+Brr_r*(T-Xee)+Bsr*ye)+Bs*de-de*(Bss*h+Bsr*ye)
    def MM(P):      # M(-delta_t) - [M delta - delta(M_s h+M_r y_e)]
        M=val(q-1,P,rho,c); Ms=val(q-2,ds(q-1,P),rho,c); Mr=r*val(q-3,dr(q-1,P),rho,c); return M*mdt-M*de+de*(Ms*h+Mr*ye)
    def B1(P): Bs=val(q-1,ds(q,P),rho,c); Br=r*val(q-2,dr(q,P),rho,c); return Bs*(de-T)+Br*ye
    def Nb(P): be=val(q-1,P,rho,c); return be*T+r*val(q-2,ds(q-1,P),rho,c)*ye+r*r*val(q-3,dr(q-1,P),rho,c)*Xee
    def Nz(P):      # zeta = r*rho^{q-2}P
        z_r=val(q-2,P,rho,c); zs=r*val(q-3,ds(q-2,P),rho,c); zr=z_r+r*r*val(q-4,dr(q-2,P),rho,c); return zs*(eXy-T*ye)+zr*(Xe2-T*Xee)+z_r*((X2-T*T)-(Xe2-T*Xee))
    Kee=Xe2+ye**2-de*Xee; trK=X2+y2-de*T; Kxe=-eXy-h*ye+de*ye; Ktt=y2+h*h-de*h
    def S1(P): z_r=val(q-2,P,rho,c); zs=r*val(q-3,ds(q-2,P),rho,c); zr=z_r+r*r*val(q-4,dr(q-2,P),rho,c); return -r*z_r*ye+zr*Kee+z_r*(trK-Kee)-zs*Kxe
    def S2(P): z2=val(q-1,P,rho,c); return (h-de)*z2+r*val(q-3,dr(q-1,P),rho,c)*Kxe-val(q-2,ds(q-1,P),rho,c)*Ktt
    mon=[np.eye(deg+1)[j] for j in range(deg+1)]
    for op in (B2,B1,MM,Nb,Nz,S1,S2): f+= [op(p) for p in mon]
    size=(X2+y2+h*h+de)*rho**(q-2); f.append(-size); return np.array(f).T
D=deg+1; nv=7*D; cg=np.linspace(0,1,41); V=np.array([cg**j for j in range(D)]).T
rows=[]; NV=nv+1
BD=[]
for blk in ('2','B','M','N','Z','S','T'):
    for j in range(D):
        BD.append((1.,1.) if (blk=='2' and j==0) else ((0.,0.) if (blk=='2' or blk not in use) else (-200.,200.)))

x_mu=0.
def add(K,x=None,keep=60):
    out=[]; worst=0
    for r in r_grid:
        F=features(*sample(K),r); nr=np.abs(F).max(1)+1e-9; F=F/(nr[:,None]) if False else F/((1+r*r)**((q-1)/2)); 
        if x is None: out.append(F[rng.integers(0,K,keep)])
        else:
            v=F @ np.append(x,x_mu); i=np.argsort(v)[:keep]; worst=min(worst,v[i[0]]); out.append(F[i[v[i]<1e-9]])
    return np.vstack(out),worst
R,_=add(400,None,60); rows.append(R)
for it in range(rounds):
    Ro=np.vstack(rows); A_ub=-Ro; b_ub=np.zeros(len(Ro))
    # B1 = B_2+B_3 between eps and 1 on [0,1]; M >= 0
    Z=np.zeros((41,5*D)); A2=np.hstack([-V,-V,Z,np.zeros((41,1))]); A3=np.hstack([V,V,Z,np.zeros((41,1))]); A4=np.hstack([np.zeros((41,2*D)),-V,np.zeros((41,4*D)),np.zeros((41,1))])
    A_all=np.vstack([A_ub,A2,A3,A4]); b_all=np.concatenate([b_ub,-eps_top*np.ones(41),np.ones(41),np.zeros(41)])
    cc=np.zeros(nv+1); cc[-1]=-1; Aabs=np.vstack([np.hstack([A_all,np.zeros((len(A_all),nv))]),np.hstack([np.eye(nv),np.zeros((nv,1)),-np.eye(nv)]),np.hstack([-np.eye(nv),np.zeros((nv,1)),-np.eye(nv)])]); babs=np.concatenate([b_all,np.zeros(2*nv)]); cc=np.concatenate([cc,1e-5*np.ones(nv)])
    res=linprog(cc,A_ub=Aabs,b_ub=babs,bounds=BD+[(-50,50)]+[(0,200)]*nv,method='highs')
    if res.x is None: print('it',it,'LP',res.message); break
    x=res.x[:nv]; x_mu=res.x[nv]; R,worst=add(20000,x,40); rows.append(R); print('it',it,'constraints',len(Ro),'mu',round(res.x[nv],5),'worst violation found',round(worst,5),flush=True)
np.save('/tmp/pw_%d_%d.npy'%(n,m),x); np.set_printoptions(suppress=True,linewidth=170); print(np.round(x.reshape(7,D),3))
