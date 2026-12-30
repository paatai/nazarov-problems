# Curated by Paata Ivanisvili
# Theorem E: closing a gap of F for lists that are NOT symmetric. q = q_T, T in F^m; F_- and the zeros in F_- move right with speed 1.
# Phi(tau) = max_{[0,a+tau]}|q| / max_{F_tau}|q| must not decrease while it is > 1.
import numpy as np, flint, sys, time
from flint import acb, acb_mat, arb
flint.ctx.prec=600; I_=acb(0,1)
def q_abs(lam,T,X):
    lam=[arb(repr(float(a))) for a in lam]; T=[arb(repr(float(t))) for t in T]; m=len(T); ex=lambda l,x:(I_*acb(l*x)).exp()
    A=acb_mat([[ex(l,t) for l in lam[:m]] for t in T]); c=A.inv()*acb_mat([[ex(lam[m],t)] for t in T]); out=[]
    for x in X:
        x=arb(repr(float(x))); out.append(float(abs(ex(lam[m],x)-sum((c[j,0]*ex(lam[j],x) for j in range(m)),acb(0))).log()))
    return np.array(out)
def Phi(lam,Tm,Tp,Fm,Fp,tau):
    a=Fm[0]+tau; X0=np.linspace(0,a,60); XF=np.concatenate([np.linspace(Fm[0]+tau,Fm[1]+tau,45),np.linspace(Fp[0],Fp[1],45)])
    v=q_abs(lam,np.concatenate([Tm+tau,Tp]),np.concatenate([X0,XF])); return v[:60].max()-v[60:].max()
rng=np.random.default_rng(int(sys.argv[1])); t0=time.time(); res={}
while time.time()-t0<float(sys.argv[2]):
    m=int(rng.integers(3,12)); s=float(rng.choice([2.,2.5,3.,4.,5.,7.])); n=m+1; t=rng.integers(0,3)
    lam=np.sort(rng.random(n)) if t==0 else np.sort(np.where(rng.random(n)<rng.random(),0,1)+1e-3*rng.random(n)) if t==1 else np.sort(rng.random(n)**3)
    if lam[-1]-lam[0]<.3: continue
    lam=(lam-lam[0])/(lam[-1]-lam[0])*s*m
    c=np.sort(rng.random(3)); Fm=(c[0],c[1]); Fp=(c[2],1.)
    if c[1]-c[0]<.03 or c[2]-c[1]<.03 or 1-c[2]<.03: continue
    k=int(rng.integers(0,m+1)); Tm=np.sort(rng.uniform(Fm[0],Fm[1],k)); Tp=np.sort(rng.uniform(Fp[0],Fp[1],m-k)); g=c[2]-c[1]
    try: v=[Phi(lam,Tm,Tp,Fm,Fp,g*u) for u in (0,.2,.4,.6,.8,.98)]
    except Exception: continue
    d=[v[i+1]-v[i] for i in range(5) if v[i]>1e-9]; r=res.setdefault(s,[0,9.]); 
    if d: r[0]+=1; r[1]=min(r[1],min(d))
for s in sorted(res): print("s=%.1f: %d runs with Phi>1, smallest increment of log Phi %.2e"%(s,res[s][0],res[s][1]))
