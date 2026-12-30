# Curated by Paata Ivanisvili
# Scope of the Corollary: general product measures. min over mean zero f of  sum_j (E|f|^p - E|E_j f|^p) / E|f|^p  (>= 1 would be the analogue)
import numpy as np
from scipy.optimize import minimize
rng=np.random.default_rng(7)
def val(z,ws,P):
    sh=[len(w) for w in ws]; f=z.reshape(sh); W=ws[0]
    for w in ws[1:]: W=np.multiply.outer(W,w)
    f=f-(W*f).sum(); den=(W*np.abs(f)**P).sum(); s=0
    for j,w in enumerate(ws):
        m=np.tensordot(f,w,axes=(j,0)); Wm=np.ones(()) 
        o=[ws[i] for i in range(len(ws)) if i!=j]; Wm=o[0] if o else np.array(1.)
        for v in o[1:]: Wm=np.multiply.outer(Wm,v)
        s+=den-(Wm*np.abs(m)**P).sum()
    return s/den
for P in (2.2,3.0,4.0,8.0):
    out=[]
    for sh in ((2,2),(3,3),(2,2,2),(4,4)):
        best=(9,None)
        for t in range(60):
            ws=[rng.dirichlet(np.ones(k)*rng.choice([.3,1,3])) for k in sh]
            r=minimize(val,rng.normal(size=int(np.prod(sh))),args=(ws,P),method="BFGS",options=dict(maxiter=400))
            if r.fun<best[0]: best=(r.fun,[np.round(w,4).tolist() for w in ws],np.round(r.x/np.abs(r.x).max(),4).tolist())
        out.append((sh,round(best[0],7)))
        if best[0]<0.9999: print("  below 1: p,shape",P,sh,best)
    print("p",P,out,flush=True)
