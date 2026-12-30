# Curated by Paata Ivanisvili
# LP value (Pick class + C1 + mass + T1 on conv E) minus log(4/delta) for two-interval sets, at s about the removal threshold s_R(delta)
import numpy as np, itertools
from multiprocessing import Pool
from dlp2 import solve
def val(args):
    dl,s,r,gm=args; c=1-dl*r; b=c-gm*dl; a=b-dl*(1-r)
    if a<=.01: return None
    E=[(a,b),(c,1.)]; best=(-9,None)
    h=max(.01,min(.02,dl*r/3,gm*dl/3)); 
    ys=np.linspace(b,c,7)[1:-1]
    for y in ys:
        v=solve(E,s,h0=h,R=6.,T1=y)
        if v is not None and v[0]>best[0]: best=(v[0],y,v[1])
    # T1 point may also be ... only gap points can carry the maximum of u on conv E if u<=-L on E and L>log(4/(1-a))
    v=solve(E,s,h0=h,R=6.)
    return (round(best[0]-np.log(4/dl),3),None if v is None else round(v[0]-np.log(4/dl),3)),dl,s,r,gm,best[1:]
if __name__=="__main__":
    for dl,s in ((.1,.7),(.2,.9),(.3,1.1),(.45,1.6),(.6,2.2)):
        jobs=[(dl,s,r,g) for r in (.05,.1,.2,.35,.5,.7) for g in (.05,.1,.2,.4,.7,1.2,2.) if dl*(1+g)<.97]
        with Pool(8) as P: R=[x for x in P.map(val,jobs,chunksize=1) if x]
        R.sort(key=lambda t:-t[0][0]); print("delta=%.2f s=%.1f: largest (with T1, without T1), (r, gap/delta):"%(dl,s),[(x[0],x[3],x[4]) for x in R[:6]],flush=True)
