# Curated by Paata Ivanisvili
import numpy as np, sys
from scipy.optimize import least_squares
from symbody import Sym
name=sys.argv[1]; L=int(sys.argv[2]); N=int(sys.argv[3]); seeds=int(sys.argv[4])
S=Sym(name,L,N=N)
E=lambda f:S.w@f
print(name,'degrees',S.deg[:20],'nb',S.nb,flush=True)
def parts(c):
    geo=S.geom(c); h,x,f,lam=geo
    a0,a,_=S.section(c,-1.,geo)
    A=a0+a@S.B
    return h,A,lam,f,x
def phi_coef(x,h,f):
    r=np.linalg.norm(x,axis=1); Bw=S.basis_at(x/r[:,None]); m=S.w*h*f/r**3      # d sigma_w
    ph=np.log(r); tot=m.sum()
    mean=(m@ph)/tot; var=(m@(ph-mean)**2)/tot
    return mean,var,(Bw@(m*(ph-mean)))
def res(c,full=False,pen=30.):
    h,A,lam,f,x=parts(c)
    if h.min()<=.2 or A.min()<=.05: return np.full(S.nb+len(h),1e3)
    H=np.log(h)+np.log(A); H=H-E(H)
    mean,var,pc=phi_coef(x,h,f)
    nr=np.sqrt(max(var,1e-14))
    sc=1/nr
    if full: return H,var,lam.min(),pc,h,A
    return np.concatenate([np.sqrt(S.w)*H*sc, pen*np.sqrt(S.w)*np.minimum(lam-1e-3,0)])
rng=np.random.default_rng(int(sys.argv[5]) if len(sys.argv)>5 else 0)
best=[]
for t in range(seeds):
    amp=10**rng.uniform(-2,-.7)
    c=rng.normal(size=S.nb)*amp*6/ (S.deg*(S.deg+1.))*rng.uniform(.5,3)
    r=least_squares(res,c,method='trf',max_nfev=120,x_scale=1/(S.deg*(S.deg+1.)))
    H,var,lm,pc,h,A=res(r.x,True)
    val=E(H**2)/var
    best.append((val,np.sqrt(var),lm,r.x))
    print(t,'|H|^2/|phi|^2=%.5f'%val,'|phi|=%.4f'%np.sqrt(var),'minlam=%.3f'%lm,'h range',round(h.min(),3),round(h.max(),3),'phi_k^2/|phi|^2',[(int(k),round(float(p*p/var),3)) for k,p in zip(S.deg,pc) if p*p/var>.01],flush=True)
best.sort(key=lambda z:z[0])
np.save('best_%s_%d.npy'%(name,L),best[0][3])
