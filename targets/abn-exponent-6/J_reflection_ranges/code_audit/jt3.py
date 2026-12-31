# Curated by Paata Ivanisvili : Theorem J* for genuine partners T' with 2 and 3 components, |T'|=1: true exponents A_x(T,T') = slope in t of log K(x,x)/(2 pi t) (ball arithmetic) versus the bound.
import numpy as np,time,sys
from contents import expo
from jbound import bound
def A(T,Tp,xs,t1,t2):
    e1=expo(T,Tp,t1,xs); e2=expo(T,Tp,t2,xs); return (t2*e2-t1*e1)/(t2-t1),e2
xsK=[-.47,-.4,-.3,-.2,-.1,0.,.1,.2,.3,.4,.47]
ex=[('F right [.6,1.0]; T\' = two halves, gap .3',[(-.5,.5),(1.1,1.5)],[(0,.5),(.8,1.3)],10,20),
    ('F right [.6,1.0]; T\' interval (check: u_T)',[(-.5,.5),(1.1,1.5)],[(0,1.)],10,20),
    ('F right [.3,1.1] long; T\' = .6+.2+.2',[(-.5,.5),(.8,1.6)],[(0,.6),(.75,.95),(1.15,1.35)],8,16),
    ('F right [.7,.9], left [.5,1.1]; T\' = .7+.3, gap .15',[(-1.6,-1.),(-.5,.5),(1.2,1.4)],[(0,.7),(.85,1.15)],8,16)]
for name,T,Tp,t1,t2 in ex:
    t0=time.time(); F=[c for c in T if c!=(-.5,.5)]; pts=[a+f*(b-a) for a,b in F for f in (.1,.3,.5,.7,.9)]; s,e=A(T,Tp,xsK+pts,t1,t2)
    up=np.maximum(s,e); FR=[];FL=[]
    for i,(a,b) in enumerate(F):
        be=float(up[len(xsK)+5*i:len(xsK)+5*i+5].max()); (FR if a>0 else FL).append((a-.5,b-.5,be) if a>0 else (-.5-b,-.5-a,be))
    print(name,' beta:',[round(w,3) for _,_,w in FR],[round(w,3) for _,_,w in FL]); bd=[bound(x,FR,FL) for x in xsK]
    print('   x        ',xsK); print('   A_x slope',np.round(s[:len(xsK)],3)); print('   A_x t=%d '%t2,np.round(e[:len(xsK)],3)); print('   bound J* ',[round(b[0],3) for b in bd]); print('   smallest bound-A_x: %.3f   (%.0f s)'%(min(b[0]-v for b,v in zip(bd,s)),time.time()-t0),flush=True)
