# Curated by Paata Ivanisvili
"""Random containment test of the interval code: for random boxes and random points in them the point values must lie in both
enclosures (natural extension and mean value form) of every tested quantity."""
import random
from ballad import *
import cert5_family as F, cert5_lemmaU as U
random.seed(7); tests=0; bad=0
def check(fun,balls,cen,pt):
    global tests,bad
    enc,gr=enclose(fun,balls,cen); val=fun([arb(x) for x in pt])
    for k in val:
        for e in (enc[k] if isinstance(enc[k],tuple) else (enc[k],)):
            if e.is_finite() and val[k].is_finite():
                tests+=1
                if not e.overlaps(val[k]): bad+=1; print('BAD',k,pt)
def box(rng,w): 
    lo=random.uniform(*rng); hi=lo+random.random()*w; x=random.uniform(lo,hi); return ball(lo,hi),arb((lo+hi)/2),x
for it in range(6000):
    w=10**random.uniform(-4,-.5)
    I,p,l=box((.2,2.9),w),box((.1,1.5),w),box((.2,6.2),w)
    if p[2]<I[2]/2: continue
    for mode in "BC": check(F.main_fun(mode),[I[0],p[0],l[0]],[I[1],p[1],l[1]],[I[2],p[2],l[2]])
    # with the additional variable g=gam(phi2)
    if p[2]>1: 
        gr=F.gam_range(max(1.0,float((p[0]).lower())),min(1.5707,float((p[0]).upper()))); g=float(F.gam(arb(p[2])).mid())
        check(F.main_fun("B"),[I[0],p[0],l[0],gr],[I[1],p[1],l[1],arb(gr.mid())],[I[2],p[2],l[2],g])
    x,e=box((.3,1.6),w),box((0,1.5),w)
    check(U.full if x[2]>e[2]+w else U.side,[x[0],e[0]],[x[1],e[1]],[x[2],e[2]])
    f=box((-1.5,1.5),w); check(U.Jf,[f[0]],[f[1]],[f[2]])
print('containment tests',tests,'violations',bad)
