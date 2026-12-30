# Curated by Paata Ivanisvili
# reduced version of crit.py for m = 20, 40: (UB), (UB'), (IR) at critical base points, and (IR-2): min cost + 2D/m <= 3 log(4L/|E|) at critical points and at b = min E
import numpy as np, sys, time
from rkl import *
from fam import lists
from crit import zerosE, critb
Es=[[(0,1)],[(0,.3)],[(0,.1),(.9,1)],[(0,.3),(.35,.7),(.8,1)]]
LN={"progression","two atoms","two atoms 1:4","atom + 1","random"}; ZN={"all at max E","min E, max E","equilibrium","random"}
m=int(sys.argv[1]); setprec(int(sys.argv[3])); rng=np.random.default_rng(11)
for s in eval(sys.argv[2]):
    W1=(0,);W2=(0,);W3=(-9,);W4=(-9,);cnt=0;t0=time.time()
    for ie,E in enumerate(Es):
        X,W,cap=eq(E,23 if len(E)==1 else 14); leb=sum(b-a for a,b in E); e=E[-1][1]
        for nl,lam in lists(m,s*m,rng):
            if nl not in LN: continue
            for nz,T in zerosE(m,E,rng):
                if nz not in ZN: continue
                try: bs=critb(lam,T,E)[:1]
                except Exception: continue
                P=np.concatenate([X,bs,[E[0][0]-1e-6]]); S=max(lam)-min(lam); H=[hk(lam,T,P,top,True) for top in (True,False)]
                for i in range(len(X),len(P)):
                    b=P[i]; L=e-b; V=np.log(4*L/leb); res=[]; tag=(nl,nz,"E%d"%ie,"SL/m=%.2f"%(S*L/m))
                    for (h,lq,lab),l in zip(H,(max(lam),min(lam))):
                        G=np.exp(W @ np.log(np.abs(h[:len(X)])))/cap; c=np.min(np.log(G)-np.log(np.abs(h[i])/np.abs(b-T)))
                        D=lab[i]-W @ (lab[:len(X)]-np.log(np.abs(X[:,None]-T[None,:])).sum(1))-m*np.log(cap); res.append((G.sum()/(4*L/leb*np.hypot(m/L,S/2)),G.sum()/(4*L/leb*abs(lq[i]-1j*l)),c-V,c+2*D/m-3*V))
                    w=min(r[3] for r in res)
                    if w>W4[0]: W4=(w,)+tag
                    if i<len(P)-1:
                        cnt+=1; u=max(r[0] for r in res); v=min(r[1] for r in res); c=min(r[2] for r in res)
                        if u>W1[0]: W1=(u,)+tag
                        if v>W2[0]: W2=(v,)+tag
                        if c>W3[0]: W3=(c,)+tag
    print("m=%d S|hull|/m=%.2f: %d critical points; (UB) %.4f %s | (UB') %.4f %s | min cost-V %.4f %s | (IR-2), also b = min E: %.4f %s [%.0fs]"%(m,s,cnt,W1[0],W1[1:],W2[0],W2[1:],W3[0],W3[1:],W4[0],W4[1:],time.time()-t0),flush=True)
