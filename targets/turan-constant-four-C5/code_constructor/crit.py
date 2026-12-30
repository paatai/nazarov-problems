# Curated by Paata Ivanisvili
# (UB) at a CRITICAL base point b (Re(q'/q)(b) = -m/L, L = max E - b, b <= min E), multiprecision, m = 10..40.
# output: (UB)  = LHS/((4L/|E|)(m^2/L^2+S^2/4)^{1/2})  for both extreme lambda (max), and (UB') with |F_lambda(b)|, best lambda; also the true one-step gain min_{k} cost - log(4L/|E|)
import numpy as np, sys, time
from rkl import *
from fam import lists
def zerosE(m,E,rng):
    e=3e-4; k=np.arange(m); a0,b0=E[0][0],E[-1][1]; 
    def put(c,r,side): return c+side*(1e-4+e*np.arange(r)/m*5)
    yield "all at max E", put(b0,m,-1)
    yield "all at min E", put(a0,m,1)
    h=m//2; yield "min E, max E", np.concatenate([put(a0,h,1),put(b0,m-h,-1)])
    h=m//4; yield "min E, max E 1:3", np.concatenate([put(a0,h,1),put(b0,m-h,-1)])
    X,W,_=eq(E,40); o=np.argsort(X); c=np.cumsum(W[o]); yield "equilibrium", np.interp((k+.5)/m,c-W[o]/2,X[o])
    L=np.array([b-a for a,b in E]); u=np.sort(rng.random(m))*L.sum(); cum=np.concatenate([[0],np.cumsum(L)]); i=np.minimum(np.searchsorted(cum,u,side='right')-1,len(E)-1); yield "random", np.array([E[j][0]+x-cum[j] for x,j in zip(u,i)])
    if len(E)>1: 
        r=[m//len(E)]*len(E); r[-1]+=m-sum(r); yield "left end of each component", np.concatenate([put(E[j][0],r[j],1) for j in range(len(E))]); yield "right end of each component", np.concatenate([put(E[j][1],r[j],-1) for j in range(len(E))])
def critb(lam,T,E):
    e=E[-1][1]; a0=E[0][0]; g=np.concatenate([[1e-6],np.geomspace(1e-3,4,60)]); B=a0-g
    h,lq=hk(lam,T,B,True); f=lq.real+len(T)/(e-B); s=[]       # f<0 near E, zero = critical (local max of log|q(b)|-m log(e-b))
    for i in range(len(B)-1):
        if f[i]*f[i+1]<0: s.append((B[i]*abs(f[i+1])+B[i+1]*abs(f[i]))/(abs(f[i])+abs(f[i+1])))
    return s[:2]
if __name__=="__main__":
    rng=np.random.default_rng(5); setprec(int(sys.argv[3]))
    Es=[[(0,1)],[(0,.5)],[(0,.2)],[(0,.1),(.9,1)],[(0,.25),(.75,1)],[(0,.05),(.5,.55),(.95,1)],[(0,.3),(.35,.7),(.8,1)]]
    for m in eval(sys.argv[1]):
        for s in eval(sys.argv[2]):
            W1=(0,);W2=(0,);W3=(-9,);cnt=0;t0=time.time()
            for E in Es:
                X,W,cap=eq(E,30); leb=sum(b-a for a,b in E)
                for nl,lam in lists(m,s*m,rng):
                    for nz,T in zerosE(m,E,rng):
                        try: bs=critb(lam,T,E)
                        except Exception: continue
                        for b in bs:
                            L=E[-1][1]-b; sc=1/L       # spread normalised: S L/m = s : rescale the list so that S L = s m at this b
                            res=[]
                            for top in (True,False):
                                h,lq=hk(lam,T,np.concatenate([X,[b]]),top); l=max(lam) if top else min(lam); S=max(lam)-min(lam)
                                G=np.exp(W @ np.log(np.abs(h[:-1])))/cap; F=abs(lq[-1]-1j*l); Rb=np.abs(h[-1])/np.abs(b-np.sort(T) if False else b-T)
                                res.append((G.sum()/(4*L/leb*np.hypot(m/L,S/2)),G.sum()/(4*L/leb*F),np.min(np.log(G)-np.log(Rb))-np.log(4*L/leb)))
                            cnt+=1; tag=(nl,nz,"E%d"%Es.index(E),"SL/m=%.2f"%(S*L/m))
                            u=max(r[0] for r in res); v=min(r[1] for r in res); c=min(r[2] for r in res)
                            if u>W1[0]: W1=(u,)+tag
                            if v>W2[0]: W2=(v,)+tag
                            if c>W3[0]: W3=(c,)+tag
            print("m=%d S|hull|/m=%.2f: %d critical points; (UB) both lambda %.4f %s | (UB') %.4f %s | min cost-log(4L/|E|) %.4f %s [%.0fs]"%(m,s,cnt,W1[0],W1[1:],W2[0],W2[1:],W3[0],W3[1:],time.time()-t0),flush=True)
