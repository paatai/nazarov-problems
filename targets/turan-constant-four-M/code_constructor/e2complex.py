# Curated by Paata Ivanisvili
# (E2) for complex zeros t: Delta = avg log|q(x)/q(0)| - sum_{Re t > x/2} log|(x-t)/t|  >= 0 ?  clusters
import numpy as np, sys
from multiprocessing import Pool
from kernelE import *
def solveC(cl,T,prec,shift=0.017):
    n=sum(k for _,k in cl); ctx.prec=prec; F=Fam.__new__(Fam); F.cl=cl; F.n=n; F.c=arb(0.5)
    A=acb_mat([F.ev(acb(arb(float(t.real)),arb(float(t.imag)))) for t in T]+[F.ev(acb(arb(-0.21),arb(shift)))]); b=acb_mat(n,1); b[n-1,0]=acb(1); X=A.solve(b); F.q=[X[r,0] for r in range(n)]; return F
def job(q):
    cl,T,name,s,H=q; n=sum(k for _,k in cl); T=np.array(T)
    try: F=solveC(cl,T,3600)
    except Exception as e: return None
    c=2.2/(n*max(s,1.0)/3.0) if s>1 else 0.5/n
    h=(np.arange(12)+.5)/12*2-1; ly=np.array([F.logq(float(c*u)) for u in h]); out=[]
    for x in np.linspace(0.1,1.2,34):
        A=T.real>x/2; lx=np.array([F.logq(float(x+c*u)) for u in h])
        d=np.mean([lx[i]-np.log(np.abs(x+c*u-T[A])).sum() for i,u in enumerate(h)])-np.mean([ly[i]-np.log(np.abs(c*u-T[A])).sum() for i,u in enumerate(h)])
        out.append((d/n,float(x)))
    return min(out),name
def make(rng,n,s,k,H):
    while True:
        w=rng.dirichlet(np.ones(k)*rng.choice([.5,1,3])); m=np.maximum(1,np.round(w*n).astype(int)); m[-1]=n-m[:-1].sum()
        if m[-1]<1: continue
        mu=np.sort(rng.random(k)); mu=(mu-mu[0])/(mu[-1]-mu[0])*s; cl=[(float(np.round(a*n*64)/64),int(b)) for a,b in zip(mu,m)]
        c=rng.integers(1,5); cc=(rng.random(c)*1.4-.2)+1j*H*(rng.random(c)-.5); ww=rng.dirichlet(np.ones(c))
        T=np.concatenate([a+rng.choice([.01,.05,.1])*((rng.random(1+int(round(b*n)))-.5)+1j*(rng.random(1+int(round(b*n)))-.5)) for a,b in zip(cc,ww)])
        if len(T)<n-1: continue
        T=rng.permutation(T)[:n-1]; return cl,list(T),"%s atoms %s w %s"%([(round(a/n,2),b) for a,b in cl],np.round(cc,2),np.round(ww,2)),s,H
if __name__=="__main__":
    rng=np.random.default_rng(int(sys.argv[1])); n=int(sys.argv[2]); k=int(sys.argv[4]); N=int(sys.argv[5]); H=float(sys.argv[6])
    for s in [float(z) for z in sys.argv[3].split(',')]:
        with Pool(8) as P: res=[r for r in P.imap(job,[make(rng,n,s,k,H) for _ in range(N)]) if r]
        res.sort(key=lambda r:r[0][0]); print("s=%.2f k=%d H=%.1f (%d): min Delta: "%(s,k,H,len(res)),"; ".join("%.4f at x=%.2f %s"%(r[0][0],r[0][1],r[1]) for r in res[:3]),flush=True)
