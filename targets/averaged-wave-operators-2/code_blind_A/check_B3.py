# Curated by Paata Ivanisvili
# Numerical check of the construction of Section 6 on finite trees of depth M:
# solve L_v(z)=0 for all nodes, then print operator norms and the values <D_N 1, 1_Q>/P(Q).
import numpy as np, sys
t=np.array([0,9,10,12.]); kap=float(sys.argv[1]) if len(sys.argv)>1 else 1e-6
gam=np.array([kap,kap,kap,kap**2**.5]); dl=np.sqrt(4*gam)
z0=np.array([[132,-105,48,0],[0,1,2,-4],[-2058,291,67,0.]])
def Lam(z):
    a,g,h=z; K=np.zeros((4,4))
    for i in range(4):
        for j in range(4):
            if i!=j: K[i,j]=(a[i]-a[j]+h[j]*(g[i]-g[j]))/(t[i]-t[j])
    return np.r_[K.sum(1),K.sum(0)]/4
J=np.zeros((8,12))
for q in range(12):
    e=np.zeros(12); e[q]=1e-3; J[:,q]=(Lam(z0+e.reshape(3,4))-Lam(z0-e.reshape(3,4)))/2e-3
B=np.linalg.pinv(J,rcond=1e-9)              # inverse onto a complement of the kernel
def build(z,M):                              # list of the operators K_l * 4^-M , l=1..M, and x-differences
    n=4**M; dig=np.array([[(w//4**(M-1-k))%4 for w in range(n)] for k in range(M)])
    A=np.zeros(n);R=np.zeros(n);H=np.zeros(n);X=np.zeros(n); ops=[];dif=[]
    logD=np.zeros((M+1,n)); logD[0]=np.log(kap)
    for k in range(M): logD[k+1]=logD[k]+np.log(gam[dig[k]])
    for k in range(M-1,-1,-1):
        v=np.arange(n)//4**(M-k); i=dig[k]; a,g,h=(z[k][v,c,i] for c in range(3)); d=dl[i]
        A=a+d*d*A-h*d*R; R=g+d*R; H=h+d*H; X=t[i]+gam[i]*X
        same=(v[:,None]==v[None,:])&(i[:,None]!=i[None,:])
        Nn=A[:,None]-A[None,:]+H[None,:]*(R[:,None]-R[None,:]); dx=X[:,None]-X[None,:]
        ops.append(np.where(same,4.**k*Nn/np.where(same,dx,1),0)/n)
        dif.append(np.where(same,dx,0))
    return ops[::-1],dif[::-1],logD
for M in range(1,int(sys.argv[2])+1 if len(sys.argv)>2 else 6):
    z=[np.tile(z0,(4**k,1,1)) for k in range(M)]
    for it in range(60):
        ops,dif,logD=build(z,M); err=0; rs=np.zeros(4**M); cs=np.zeros(4**M)
        for k in range(M):
            r_old,c_old=rs.copy(),cs.copy(); rs=rs+ops[k].sum(1); cs=cs+ops[k].sum(0)
            m=lambda f,q:f.reshape(4**q,-1).mean(1)
            L=np.c_[(m(rs,k+1).reshape(-1,4)-m(r_old,k)[:,None]),(m(cs,k+1).reshape(-1,4)-m(c_old,k)[:,None])]
            err=max(err,abs(L).max()); z[k]=z[k]-(L@B.T).reshape(-1,3,4)
        if err<1e-9: break
    X=sum(ops); dev=max(abs(z[k]-z0).max() for k in range(M))
    nrm=np.linalg.norm(X,2) if M<6 else np.sqrt(np.linalg.eigvalsh(X.T@X)[-1])
    raw=[np.tile(z0,(4**k,1,1)) for k in range(M)]; Xr=sum(build(raw,M)[0])
    print(f"M={M} iterations={it} residual={err:.1e} |z-z0|={dev:.3g} norm={nrm:.3f} (without compensation {np.linalg.norm(Xr,2) if M<6 else float('nan'):.3f})",flush=True)
    if M>=4:
        m1=-(np.log(gam)).mean(); lam=np.pi*(-462)/(16*m1)
        th=lambda u:(1-np.cos(u))/np.where(u==0,1,u)
        lo,hi=-logD[1].min(),-logD[M-1].max()
        res=[]
        for y in np.linspace(lo,hi,41):
            S=sum(2*th(np.exp(np.clip(y+logD[k],-40,40))[:,None]*dif[k])*ops[k] for k in range(M))
            res.append(S.sum(1).reshape(4,-1).mean(1))
        res=np.array(res); print("   Im <D_N 1,1_Q>/P(Q), averaged over log N, four Q:",np.round(res.mean(0),2)," predicted (kappa->0)",round(lam,2),flush=True)
