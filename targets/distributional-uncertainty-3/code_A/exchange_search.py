# Curated by Paata Ivanisvili
# Numerics only (guide, not a claim). Exchange search for exceptional sets E, S of fixed size in the finite model of rate_hp.py:
# minimises log(V/mu), V = min_f { deficit^2 + mu ||f||^2 : <f, Gaussian at 0> = 1 }, mu = exp(-2 M0); seed 0 starts from the intervals next to 0.
# numerics only: greedy exchange search for exceptional sets, exact rank-one updates from the inverse
import numpy as np, sys, time
from flint import acb_mat, acb, arb, ctx
ctx.prec=330
def setup(N):
    pi=arb.pi(); tab=[acb(0,-2*pi*arb(j)/(4*N)).exp() for j in range(4*N)]
    sc=(arb(1)/N).sqrt(); o=[2*(k-N//2)+1 for k in range(N)]
    F=acb_mat(N,N,[tab[(o[k]*o[j])%(4*N)]*sc for k in range(N) for j in range(N)])
    x=[arb(o[k])/2/arb(N).sqrt() for k in range(N)]
    phi=[(-pi*t*t).exp() for t in x]; nn=sum(p*p for p in phi).sqrt()
    return F,F.conjugate().transpose(),acb_mat(N,1,[acb(p/nn) for p in phi]),np.array([float(t.mid()) for t in x])
def mats(F,FH,Gt,Gf,mu,N):
    rows=[i for i in range(N) if Gf[i]]
    B=acb_mat(len(rows),N,[F[i,j] for i in rows for j in range(N)]); A=B.conjugate().transpose()*B
    for i in range(N): A[i,i]=A[i,i]+(1 if Gt[i] else 0)+mu
    return A
def lg(v): 
    v=arb(v.mid()); return float(v.log().mid()) if v>0 else -1e9
def step(F,FH,phi,E,S,neg,mu,N):
    A=mats(F,FH,neg&~E,neg&~S,mu,N); R=A.inv(nonstop=True) if False else A.solve(acb_mat(N,N,[acb(1) if i==j else acb(0) for i in range(N) for j in range(N)]),algorithm="approx")
    y=R*phi; c=sum((phi[i,0].conjugate()*y[i,0]).real for i in range(N)); yh=F*y; Rh=F*R*FH
    out=[]
    for (T,z,Q) in ((E,y,R),(S,yh,Rh)):
        add=[(-1e99,-1)]; rem=[(1e99,-1)]
        for i in range(N):
            if not neg[i]: continue
            a2=abs(z[i,0])**2
            if T[i]: rem.append((lg(a2/(1+Q[i,i].real)),i))
            else: add.append((lg(a2/(1-Q[i,i].real)),i))
        out.append((sorted(add,reverse=True)[:3],sorted(rem)[:3]))
    return lg(c),out
if __name__=="__main__":
    N=int(sys.argv[1]); na=int(sys.argv[2]); nb=int(sys.argv[3]); M0=float(sys.argv[4]); seeds=[int(s) for s in sys.argv[5].split(",")]; tmax=float(sys.argv[6])
    F,FH,phi,x=setup(N); neg=x<0; mu=(arb(-2*M0)).exp(); h=N//2; t0=time.time()
    show=lambda s:"".join("#" if t else "." for t in s[:h])
    for sd in seeds:
        rng=np.random.default_rng(sd); E=np.zeros(N,bool); S=np.zeros(N,bool)
        if sd==0: E[h-na:h]=True; S[h-nb:h]=True
        else:
            E[rng.choice(np.arange(h-4*na,h),na,replace=False)]=True; S[rng.choice(np.arange(h-4*nb,h),nb,replace=False)]=True
        hist=[]; best=None; stall=0
        for it in range(60):
            lc,out=step(F,FH,phi,E,S,neg,mu,N); hist.append(2*M0-lc)
            if best is None or lc>best[0]+1e-6: best=(lc,E.copy(),S.copy()); stall=0
            else: stall+=1
            if stall>=2 or time.time()-t0>tmax: break
            for T,(add,rem) in ((E,out[0]),(S,out[1])):
                k=0 if stall==0 else rng.integers(0,3)
                if add[k][1]>=0 and rem[k][1]>=0 and add[k][0]>rem[k][0]: T[add[k][1]]=True; T[rem[k][1]]=False
        print("seed %d: log(V/mu) start %.2f end %.2f (%d it, %.0f s)"%(sd,hist[0],2*M0-best[0],it,time.time()-t0)); print("  E",show(best[1])); print("  S",show(best[2]),flush=True)
        if time.time()-t0>tmax: break
