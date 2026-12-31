# Curated by Paata Ivanisvili
# Theorem P with l=0, S=[-1/2,1/2] (every interior x_1 is allowed): exponent A_x against |Sigma|u_S(x), |Sigma|=1
import numpy as np
from expo2 import pointwise
xs=[0.0137,.25,.4,.45,.48,.49,.496,.499]; us=np.array([np.sqrt(.25-x*x) for x in xs])
sigs={'2 equal, gap .02':[(-.51,-.01),(.01,.51)],'2 equal, gap .1':[(-.55,-.05),(.05,.55)],'2 equal, gap .6':[(-.8,-.3),(.3,.8)],'2 equal, gap 2':[(-1.5,-1),(1,1.5)],
 '3: .8 mid .1 .1 gap .05':[(-.55,-.45),(-.4,.4),(.45,.55)],'3: .8 mid .1 .1 gap .3':[(-.8,-.7),(-.4,.4),(.7,.8)],'3: .1 mid .45 .45 gap .1':[(-.6,-.15),(-.05,.05),(.15,.6)],'4 equal gap .3':[(-.95,-.7),(-.4,-.15),(.15,.4),(.7,.95)]}
ts=np.arange(16,49,4)
print('x:',xs); print('bound u_S:',np.round(us,4))
for nm,Sig in sigs.items():
    L=np.array([pointwise([(-.5,.5)],[],Sig,float(t),xs)[0] for t in ts]); T=np.array(ts,float)
    A=np.array([np.polyfit(2*np.pi*T,L[:,i]+0*np.log(T),1)[0] for i in range(len(xs))]); print(f"{nm:28s} fitted slope/bound {np.round(A/us,3)}",flush=True)
