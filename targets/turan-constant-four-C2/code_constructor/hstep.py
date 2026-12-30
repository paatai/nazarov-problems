# Curated by Paata Ivanisvili
# (H') by induction on prescribed positive zeros? V(p) = normalised (H') average at x0=0 (bound: V <= m). p_m has zeros t_1..t_m>0 (real), list e_0<...<e_m integers;
# test V(p_m) - V(p_{m-1}^{(j,k)}) <= 1 where frequency j and zero k are dropped.
import numpy as np, mpmath as mp
from multiprocessing import Pool
mp.mp.dps=60
def coeffs(ex,t):
    n=len(ex); A=[[mp.e**(1j*e*x) for e in ex] for x in t]; c=[]
    for j in range(n):
        M=mp.matrix([[r[k] for k in range(n) if k!=j] for r in A]) if n>1 else None
        d=mp.det(M) if n>1 else mp.mpf(1); c.append((-1)**j*d)
    m=max(abs(x) for x in c); return [x/m for x in c]
def V(ex,c):
    K=ex[-1]-ex[0]; co=[mp.mpc(0)]*(K+1)
    for e,x in zip(ex,c): co[e-ex[0]]=x
    rt=mp.polyroots(co[::-1],maxsteps=200,extraprec=200); s=0.
    for z in rt:
        a=float(mp.arg(z)); b=abs(float(mp.log(abs(z)))); 
        if b<1e-12: b=0.
        # sum over a+2 pi j of (1-(2/pi)|arg|)= (2/pi) sgn(a) arctan(|a|/b), symmetric regularisation
        J=np.arange(-4000,4001); x=a+2*np.pi*J
        v=np.where(b>0,(2/np.pi)*np.arctan2(x,b),np.sign(x)); 
        s+=v.sum()-2*a/(2*np.pi)*1.0  # symmetric cut |x|<R : correction for the shift a: sum over j=-J..J is not symmetric in x
    return s
def job(seed):
    rng=np.random.default_rng(seed); out=[]
    for _ in range(6):
        m=int(rng.integers(2,6)); K=int(rng.integers(m,18)); ex=sorted([0,K]+list(rng.choice(np.arange(1,K),m-1,replace=False))) if K>m else list(range(m+1)); ex=[int(e) for e in ex]
        t=np.sort(rng.random(m)**2*rng.choice([.3,1.,3.,6.])); 
        if np.diff(t).min()<1e-4: continue
        v=V(ex,coeffs(ex,t)); inc=[]
        for j in range(m+1):
            for k in range(m):
                e2=ex[:j]+ex[j+1:]; t2=np.delete(t,k); inc.append((v-V(e2,coeffs(e2,t2)),j,k))
        jj=[max(i for i in inc if i[1]==j) for j in range(m+1)]
        out.append((m,v,min(inc)[0],max(i[0] for i in inc if i[1]==0),max(i[0] for i in inc if i[1]==m),max(inc)[0],min(max(i[0] for i in inc if i[1]==0 and i[2]==k) for k in range(m)),ex,t.tolist()))
    return out
if __name__=="__main__":
    with Pool(8) as P: R=[x for r in P.map(job,range(80)) for x in r]
    print("samples",len(R),"max V/m",max(r[1]/r[0] for r in R)); 
    print("max over samples of: min_{j,k} increment %.4f ; drop lowest freq (worst k) %.4f ; drop highest (worst k) %.4f ; any (j,k) worst %.4f; drop lowest, best k %.4f"%tuple(max(r[i] for r in R) for i in (2,3,4,5,6)))
    w=max(R,key=lambda r:r[3]); print("worst for lowest:",w)
