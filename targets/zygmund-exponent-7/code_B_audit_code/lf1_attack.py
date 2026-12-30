# Curated by Paata Ivanisvili
# Audit of N133 (constructor B): attack on Theorem LF1. For a symmetric real spectrum (n = number of real dimensions = number of
# frequencies) maximise p(y), y in the middle fifth of I=[-1,1], subject to |p|<=1 on I\H, |H|=rho|I| (LP), and optimise H by swaps
# (points of H where |p| is smallest go out, constraint points with the largest dual multipliers go in).
# Printed: V = log sup, V/(n rho + 1), V/(n rho).
import numpy as np, sys, time
from scipy.optimize import linprog
def basis(kind,par,x,rng):
    cols=[]
    if kind=='poly':
        P=np.polynomial.legendre.legvander(x,par-1); return P
    if kind=='freq':      # list of frequencies >=0 (0 = constant)
        for f in par:
            if f==0: cols.append(np.ones_like(x))
            else: cols+= [np.cos(2*np.pi*f*x),np.sin(2*np.pi*f*x)]
        return np.array(cols).T
    if kind=='blocks':    # (list of centres >=0, degree d): e(+-c x) * polynomials of degree < d
        cs,d=par; L=np.polynomial.legendre.legvander(x,d-1)
        for c in cs:
            if c==0: cols+=[L[:,k] for k in range(d)]
            else: cols+=[L[:,k]*np.cos(2*np.pi*c*x) for k in range(d)]+[L[:,k]*np.sin(2*np.pi*c*x) for k in range(d)]
        return np.array(cols).T
def lp(B,iy,H):
    out=~H; Q,R=np.linalg.qr(B[out]); 
    try: by=np.linalg.solve(R.T,B[iy])
    except np.linalg.LinAlgError: return None
    A=np.vstack([Q,-Q]); s=np.sqrt(out.sum()); r=linprog(-by*s/np.abs(by).max(),A_ub=A*s,b_ub=np.ones(2*len(Q)),bounds=[(None,None)]*B.shape[1],method='highs')
    if r.status!=0: return None
    c=r.x*s; val=by @ c; full=np.empty(len(B)); full[out]=Q @ c; full[H]=B[H] @ np.linalg.solve(R,c)
    lam=-r.ineqlin.marginals; dual=np.zeros(len(B)); dual[out]=lam[:len(Q)]+lam[len(Q):]
    return val,full,dual
def climb(B,iy,H,it,frac=0.25):
    m=H.sum(); best=lp(B,iy,H)
    if best is None: return None,H
    f=frac
    for k in range(it):
        val,full,dual=best; k1=max(1,int(f*m)); inH=np.where(H)[0]; out=np.where(~H)[0]
        rem=inH[np.argsort(np.abs(full[inH]))[:k1]]; rem=rem[rem!=iy]; add=out[np.argsort(-dual[out])[:len(rem)]]
        if len(rem)==0: break
        H2=H.copy(); H2[rem]=False; H2[add]=True; new=lp(B,iy,H2)
        if new is not None and new[0]>val*(1+1e-9): best,H=new,H2
        else:
            f/=2
            if f*m<0.6: break
    return best[0],H
def holes(kind,N,iy,rho,rng):
    H=np.zeros(N,bool); m=int(round(rho*N))
    if kind=='interval': H[iy-m//2:iy-m//2+m]=True
    elif kind=='periodic':
        k=max(1,int(rng.integers(3,max(4,m//2+1)))); per=N/k; w=max(1,m//k)
        for j in range(-k,k+1):
            a=int(iy+j*per-w//2); 
            for t in range(a,a+w):
                if 0<=t<N: H[t]=True
    elif kind=='cantor':
        lev=int(rng.integers(2,5)); pts=np.array([0.0])
        for l in range(lev): pts=np.concatenate([pts-0.5*0.33**l,pts,pts+0.5*0.33**l]) if l<2 else np.concatenate([pts-0.5*0.33**l,pts+0.5*0.33**l])
        w=max(1,m//len(pts))
        for q in pts:
            a=int(iy+q*N/2-w//2)
            for t in range(a,a+w):
                if 0<=t<N: H[t]=True
    else: H[rng.choice(N,m,replace=False)]=True
    H[iy]=True
    d=m-H.sum()
    if d>0: H[rng.choice(np.where(~H)[0],d,replace=False)]=True
    elif d<0: 
        idx=np.where(H)[0]; idx=idx[idx!=iy]; H[rng.choice(idx,-d,replace=False)]=False
    return H
def attack(B,N,rho,rng,starts=('interval','periodic','cantor','random'),it=40):
    iy=N//2; res={}
    for s in starts:
        v,H=climb(B,iy,holes(s,N,iy,rho,rng),it)
        if v is not None: res[s]=np.log(v)
    return res
if __name__=='__main__':
    N=1500; x=(np.arange(N)+0.5)/N*2-1; rng=np.random.default_rng(int(sys.argv[1])); t0=time.time()
    for rho in (0.01,):
        for name,kind,par in [('poly n=20','poly',20),('poly n=40','poly',40),('poly n=80','poly',80)]:
            B=basis(kind,par,x,rng); r=attack(B,N,rho,rng); n=B.shape[1]; V=max(r.values()); print(name,'rho',rho,{k:round(v,3) for k,v in r.items()},'V/(n rho+1)=%.3f V/(n rho)=%.3f'%(V/(n*rho+1),V/(n*rho)),round(time.time()-t0,1),flush=True)
