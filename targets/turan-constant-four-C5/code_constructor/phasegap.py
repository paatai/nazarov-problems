# Curated by Paata Ivanisvili
# phase defect arg Theta for lists with all gaps <= 1 and |J| = fr*pi (zero count in strips of width pi: at most m), nodes in [0,|J|]
import numpy as np, sys, time
from phase import defect, nodes
rng=np.random.default_rng(int(sys.argv[1]))
for fr in (.7,.85,.95,.995,1.1):
    best=0; t0=time.time(); c=0; L=fr*np.pi
    while time.time()-t0<float(sys.argv[2]):
        m=int(rng.integers(2,13)); t=rng.integers(0,4)
        g=rng.random(m)**rng.choice([.1,.5,2]) if t<2 else np.where(rng.random(m)<rng.random(),1.,1e-3) if t==2 else np.concatenate([np.full(m//2,1e-3),np.ones(m-m//2)])
        lam=np.concatenate([[0],np.cumsum(g)]); Tp=nodes(rng,m-1)*L; v=np.sort(rng.random(3)) if rng.random()<.5 else np.array([0.,rng.random(),1.]); xs,x,q=v*L
        if rng.random()<.5: x,q=q,x
        if min(abs(xs-x),abs(x-q),abs(xs-q))<1e-3: continue
        try: d,_,_=defect(lam,xs,x,q,Tp)
        except Exception: continue
        c+=1
        if abs(d)>best: best=abs(d); keep=(np.round(g,2).tolist(),np.round(Tp/L,2).tolist(),round(xs/L,2),round(x/L,2),round(q/L,2))
    print("gaps<=1, |J|=%.3f pi: largest |arg Theta| %.4f = %.3f pi (%d samples) %s"%(fr,best,best/np.pi,c,keep),flush=True)
