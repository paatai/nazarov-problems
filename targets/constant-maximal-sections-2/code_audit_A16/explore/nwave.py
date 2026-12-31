# Curated by Paata Ivanisvili
# Small-amplitude limit of the flat cell equation: N characteristic directions (zeros of m) with free detunings a_j; profiles f_j with frequencies l*p_j (p_j primitive lattice vectors).
# Equation: for every xi = l p_j : sum_{z+e=xi, z,e on the N rays} (z.u)(e.u) c_z c_e + 2 a_j |xi| c_xi = 0 (c real, odd).  Own program (exploration, numerical).
import numpy as np, sys, itertools, time
from multiprocessing import Pool
def build(dirs,R,K):
    pts=[];ray=[]
    for j,p in enumerate(dirs):
        v=np.array(p)@R; l=1
        while l*np.linalg.norm(v)<=K+1e-9: pts.append((l*p[0],l*p[1])); ray.append(j); l+=1
    idx={}; 
    for i,p in enumerate(pts): idx[p]=(i,1.0); idx[(-p[0],-p[1])]=(i,-1.0)
    eq=[];er=[]
    for j,p in enumerate(dirs):
        v=np.array(p)@R; l=1
        while l*np.linalg.norm(v)<=2*K+1e-9: eq.append((l*p[0],l*p[1])); er.append(j); l+=1
    I=[];Z=[];E=[];A=[]
    full=list(idx.items())
    for i,x in enumerate(eq):
        X=np.array(x)@R; nx=np.linalg.norm(X); u=X/nx
        for z,(iz,sz) in full:
            e=(x[0]-z[0],x[1]-z[1])
            if e in idx:
                ie,se=idx[e]; co=(np.array(z)@R@u)*(np.array(e)@R@u)*sz*se
                if abs(co)>1e-12: I.append(i);Z.append(iz);E.append(ie);A.append(co)
    ln=np.array([np.linalg.norm(np.array(p)@R) for p in pts]); lx=np.array([np.linalg.norm(np.array(p)@R) for p in eq]); self_=np.array([idx[x][0] if x in idx else -1 for x in eq])
    return dict(n=len(pts),m=len(eq),I=np.array(I),Z=np.array(Z),E=np.array(E),A=np.array(A),ln=ln,lx=lx,ray=np.array(ray),er=np.array(er),self=self_,N=len(dirs),pts=pts)
def resid(S,c,sigma):
    q=S['A']*c[S['Z']]*c[S['E']]; E=np.bincount(S['I'],q,S['m']); L=np.where(S['self']>=0,2*S['lx']*c[S['self']],0.0); w=S['lx']**sigma
    num=np.bincount(S['er'],w*w*L*E,S['N']); den=np.bincount(S['er'],w*w*L*L,S['N'])+1e-300; a=-num/den; r=w*(E+a[S['er']]*L)
    J=np.zeros((S['m'],S['n'])); np.add.at(J,(S['I'],S['Z']),S['A']*c[S['E']]); np.add.at(J,(S['I'],S['E']),S['A']*c[S['Z']])
    k=np.nonzero(S['self']>=0)[0]; J[k,S['self'][k]]+=2*S['lx'][k]*a[S['er'][k]]; J*=w[:,None]; wl=w*L
    G=np.zeros((S['N'],S['n'])); np.add.at(G,S['er'],wl[:,None]*J); J-=wl[:,None]*(G/den[:,None])[S['er']]
    # normalisation: every wave has the same weight?  use total mean |grad g|^2
    en=2*np.sum(S['ln']**2*c*c); return r/en,J/en-np.outer(r,4*S['ln']**2*c)/en**2,a,en
def LM(S,c,sigma,it):
    lam=1e-2; r,J,a,en=resid(S,c,sigma); f=r@r
    for k in range(it):
        A=J.T@J; g=J.T@r; D=np.diag(A).copy()+1e-14; ok=False
        for t in range(12):
            d=np.linalg.solve(A+lam*np.diag(D+1e-3*D.mean()),-g); c2=c+d; r2,J2,a2,en2=resid(S,c2,sigma); f2=r2@r2
            if f2<f: ok=True; break
            lam*=4
        if not ok: break
        rel=(f-f2)/f; c=c2/np.sqrt(en2); r,J,a,en=resid(S,c,sigma); f=r@r; lam=max(lam/5,1e-13)
        if rel<1e-6 or f<1e-24: break
    return c,f,a
def job(a):
    dirs,R,K1,K2,seeds,sigma=a; S=build(dirs,R,K1); best=(9e9,None)
    for sd in range(seeds):
        rng=np.random.default_rng(sd); c=rng.normal(size=S['n'])*np.exp(-S['ln']/(1+2*rng.random()))/S['ln']; c/=np.sqrt(2*np.sum(S['ln']**2*c*c))
        try: c,f,an=LM(S,c,sigma,120)
        except Exception: continue
        if f<best[0]: best=(f,c)
    if best[1] is None: return (9e9,9e9,dirs,None,None)
    f1,c=best; T=build(dirs,R,K2); d=np.zeros(T['n']); pos={p:i for i,p in enumerate(S['pts'])}
    for i,p in enumerate(T['pts']):
        if p in pos: d[i]=c[pos[p]]
    try: d,f2,an=LM(T,d,sigma,200)
    except Exception: return (f1,9e9,dirs,None,None)
    amp=[float("%.2f"%np.sqrt(2*np.sum((T['ln']*d)[T['ray']==j]**2))) for j in range(T['N'])]
    return (f1,f2,dirs,amp,an)
if __name__=="__main__":
    lat=sys.argv[1]; N=int(sys.argv[2]); pool_n=int(sys.argv[3]); K1,K2=float(sys.argv[4]),float(sys.argv[5]); seeds=int(sys.argv[6])
    R=np.array([(1,0),(0,1)] if lat=='sq' else [(1,0),(-0.5,np.sqrt(3)/2)],float); P=[]
    for a in range(-6,7):
        for b in range(-6,7):
            if np.gcd(a,b)==1 and (a>0 or (a==0 and b>0)): P.append((np.linalg.norm(np.array((a,b))@R),(a,b)))
    P=[p for _,p in sorted(P)][:pool_n]; subs=[s for s in itertools.combinations(P,N) if s[0]==P[0]]
    t=time.time()
    with Pool(8) as p: res=p.map(job,[(s,R,K1,K2,seeds,1.0) for s in subs],chunksize=2)
    res.sort(key=lambda r:r[1]); print(lat,"N",N,"pool",pool_n,"subsets",len(subs),"K1,K2",K1,K2,"time %.0fs"%(time.time()-t))
    for r in res[:5]: print("  f(K1)=%.1e f(K2)=%.1e"%(r[0],r[1]),r[2],"amplitudes",r[3],"detunings",None if r[4] is None else np.round(r[4],3).tolist())
