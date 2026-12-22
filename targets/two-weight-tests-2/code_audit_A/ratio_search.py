# Curated by Paata Ivanisvili
# Search for a counterexample to Theorem 1 (evidence only): n = 2, s = 2, p in {2, 1.3, 4}, discrete measures with M atoms, common atoms allowed.
# Maximize  A / (T + T^t)  by a random local search over the masses (log scale) and the positions.
# T, T^t and A are computed with one square for each set of atoms that a square can cut out, T and T^t with 9 truncations; so the printed ratio is an approximation, not a bound.
import sys, numpy as np, time
rng=np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 0)
def chi(r):
    u=np.clip(r-1,0,1); return u*u*u*(10-15*u+6*u*u)
def kern(name,D):
    x,y=D[...,0],D[...,1]; r=np.hypot(x,y); r1=np.where(r>0,r,1); th=np.arctan2(y,x)
    if name=='beurling': K=(np.cos(2*th)/r1**2,-np.sin(2*th)/r1**2)
    elif name=='riesz': K=(x/r1**3,y/r1**3)
    elif name=='rot7': K=(np.cos(7*th)/r1**2,np.sin(7*th)/r1**2)
    elif name=='spiral': K=(np.cos(3*th+4*np.log(r1))/r1**2,np.sin(3*th+4*np.log(r1))/r1**2)
    elif name=='riesz1': K=(x/r1**3,)
    K=np.stack(K,-1); K[r==0]=0; return K,r
def squares(P):
    M=len(P); X=P[:,0]; Y=P[:,1]; e=1e-9
    hs=np.unique(np.round(np.concatenate([np.abs(X[:,None]-X).ravel(),np.abs(Y[:,None]-Y).ravel()]),12)); hs=np.concatenate([hs+e,hs[hs>0]-e])
    best={}
    for h in np.sort(hs):
        if h<=0: continue
        us=np.unique(np.concatenate([X-e/4,X-h+e/4])); vs=np.unique(np.concatenate([Y-e/4,Y-h+e/4]))
        inx=(X>=us[:,None])&(X<=us[:,None]+h); iny=(Y>=vs[:,None])&(Y<=vs[:,None]+h)
        inx,ix=np.unique(inx,axis=0,return_index=True); iny,iy=np.unique(iny,axis=0,return_index=True)
        for a,i in zip(inx,ix):
            for b,j in zip(iny,iy):
                m=a&b
                if not m.any(): continue
                k=m.tobytes()
                if k not in best: best[k]=(m,us[i]+h/2,vs[j]+h/2,h)
    B=np.array([v[0] for v in best.values()],float); c=np.array([[v[1],v[2],v[3]] for v in best.values()])
    return B,c
class Conf:
    def __init__(s,P,name,p):
        s.P=P; s.p=p; s.q=p/(p-1); s.B,s.c=squares(P); D=P[:,None,:]-P[None,:,:]; K,r=kern(name,D)
        rs=r[r>0]; s.A=np.geomspace(rs.min()*0.45,rs.max()*0.9,9); s.Ks=[chi(r/a)[...,None]*K for a in s.A]
        d=np.hypot(P[None,:,0]-s.c[:,0:1],P[None,:,1]-s.c[:,1:2]); s.D=(s.c[:,2:3]+d)**-2.0*(1-s.B)
    def ratio(s,ls,lw):
        sg=np.exp(ls); w=np.exp(lw); B=s.B; T=0; Tt=0; so=B@sg; wo=B@w
        for K in s.Ks:
            U=np.einsum('sj,ijc->sic',B*sg,K); V=np.sqrt((U**2).sum(-1)); T=max(T,(((V**s.p)*B)@w/so).max())
            U=np.einsum('si,ijc->sjc',B*w,K); V=np.sqrt((U**2).sum(-1)); Tt=max(Tt,(((V**s.q)*B)@sg/wo).max())
        T=T**(1/s.p); Tt=Tt**(1/s.q)
        A1=(so**(1/s.q)*((s.D**s.p)@w)**(1/s.p)).max(); A2=(wo**(1/s.p)*((s.D**s.q)@sg)**(1/s.q)).max()
        return (A1+A2)/(T+Tt)
def start(M,kind):
    if kind==0: return rng.normal(size=(M,2))
    if kind==1: return rng.normal(size=(M,2))*np.exp(rng.uniform(-5,0,size=(M,1)))
    c=rng.normal(size=(3,2)); return c[rng.integers(0,3,M)]+rng.normal(size=(M,2))*0.05
def search(name,M,p,tmax):
    t0=time.time(); best=0; bc=None
    while time.time()-t0<tmax:
        P=start(M,rng.integers(0,3)); C=Conf(P,name,p); ls=rng.normal(size=M)*2; lw=rng.normal(size=M)*2; r=C.ratio(ls,lw); fail=0
        while fail<250 and time.time()-t0<tmax:
            if rng.random()<0.25:
                P2=P.copy(); i=rng.integers(M); P2[i]+=rng.normal(size=2)*np.exp(rng.uniform(-6,0)); C2=Conf(P2,name,p); l2,w2=ls,lw
            else:
                C2=C; P2=P; l2=ls+rng.normal(size=M)*(rng.random(M)<0.3)*np.exp(rng.uniform(-3,1.5)); w2=lw+rng.normal(size=M)*(rng.random(M)<0.3)*np.exp(rng.uniform(-3,1.5))
            r2=C2.ratio(l2,w2)
            if r2>r*1.0001: C,P,ls,lw,r,fail=C2,P2,l2,w2,r2,0
            else: fail+=1
        if r>best: best=r; bc=(P,ls,lw)
    return best,bc
if __name__=='__main__':
    tm=float(sys.argv[2])
    for p in (2.0,1.3,4.0):
        for name in ('riesz','beurling','rot7','spiral','riesz1'):
            print('p',p,name,' '.join('M=%d: %.3g'%(M,search(name,M,p,tm)[0]) for M in (2,4,7,10)),flush=True)
