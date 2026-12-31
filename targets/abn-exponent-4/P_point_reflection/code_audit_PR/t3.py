# Curated by Paata Ivanisvili
# Theorem J+: bound against true exponents. beta_i := largest true exponent on the far component K_i (sharpest admissible choice)
import numpy as np, sys
from multiprocessing import Pool
from expo2 import pointwise
from jplus import bound
Ts={'E1':dict(NR=[(.05,.2)],NL=[],FR=[(.5,.8)],FL=[]),'E2':dict(NR=[],NL=[],FR=[(.4,.6)],FL=[(.5,.9)]),
    'E3':dict(NR=[],NL=[(.1,.3)],FR=[(.36,.5),(1.0,1.3)],FL=[]),'E4':dict(NR=[(.02,.1)],NL=[(.15,.33)],FR=[(.7,1.2)],FL=[])}
Sg={'int':[(-.5,.5)],'2g.1':[(-.55,-.05),(.05,.55)],'2g.6':[(-.8,-.3),(.3,.8)],'3 .6/.2':[(-.65,-.45),(-.3,.3),(.45,.65)],'3 .8/.1 g.05':[(-.55,-.45),(-.4,.4),(.45,.55)]}
def run(arg):
    tn,sn=arg; T=Ts[tn]; Sig=Sg[sn]; N=[(.5+a,.5+b) for a,b in T['NR']]+[(-.5-b,-.5-a) for a,b in T['NL']]
    F=[('R',a,b) for a,b in T['FR']]+[('L',a,b) for a,b in T['FL']]; S=sorted([(-.5,.5)]+N+[(.5+a,.5+b) if s=='R' else (-.5-b,-.5-a) for s,a,b in F])
    xK=[.0137,1/6,-1/6,.09,-.09,.3,.42,.48,-.3,-.42,-.48]; xN=[a+(b-a)*f for a,b in N for f in (.2513,.5127,.7489)]; xF=[[((.5+a)+(b-a)*f if s=='R' else -.5-b+(b-a)*f) for f in (.1512,.3337,.4871,.6443,.8391)] for s,a,b in F]
    xs=xK+xN+sum(xF,[]); ts=(10,13,16,19,22,25,28); L=np.array([pointwise(S,[],Sig,float(t),xs)[0] for t in ts]); A=np.array([np.polyfit(2*np.pi*np.array(ts,float),L[:,i],1)[0] for i in range(len(xs))])
    assert np.isfinite(L).all(),(tn,sn)
    k=len(xK)+len(xN); be=[]
    for f in xF: be.append(A[k:k+len(f)].max()); k+=len(f)
    fR=[(a,b,be[i]) for i,(s,a,b) in enumerate(F) if s=='R']; fL=[(a,b,be[i]) for i,(s,a,b) in enumerate(F) if s=='L']
    out=[]
    B={x1:sum(bound(x1,N,fR,fL)[:2]) for x1 in (.0137,1/6-1e-9,-1/6+1e-9,.09,-.09)}; Bp=sum(bound(1/6-1e-9,N,fR,fL,True)[:2]); Bm=sum(bound(1/6-1e-9,[(-b,-a) for a,b in N],fL,fR,True)[:2])
    ra=[A[i]/B[x] for i,x in enumerate((.0137,1/6-1e-9,-1/6+1e-9,.09,-.09))]; rc=[A[5+i]/Bp for i in range(3)]+[A[8+i]/Bm for i in range(3)]; rb=[A[len(xK)+i]/min(B.values()) for i in range(len(xN))]
    return tn,sn,np.round(A[0],3),np.round(B[.0137],3),np.round(be,3),round(max(ra),3),round(max(rb),3) if rb else None,round(max(rc),3)
if __name__=="__main__":
    with Pool(7) as p:
        print('T, partner | A at .0137, bound (a) | beta_i | max ratio (a), (b), (c)')
        for r in p.imap(run,[(a,b) for a in Ts for b in Sg]): print(*r,sep=' | ',flush=True)
