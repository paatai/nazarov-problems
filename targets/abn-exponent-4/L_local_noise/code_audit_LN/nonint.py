# Curated by Paata Ivanisvili
# exponents for non-interval S, three clusters: lower estimates (1/2 pi t) log(1/delta) and local slopes, against (h-M)m(S)+beta|S|
import sys; import os; sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','E_two_intervals','code_blind_E1'))
import numpy as np
from expo import delta
from mart import solve
from attack import params,beta_a,beta_b
rng=np.random.default_rng(5); worst=0
for case in range(8):
    S=[];x=0
    for i in range(rng.integers(1,4)): l=rng.uniform(.2,.6); S.append((x,x+l)); x+=l+rng.uniform(.02,.4)
    G=[];x=0
    for i in range(3): l=rng.uniform(.15,1.0); G.append((x,x+l)); x+=l+rng.uniform(.05,.5)
    a=np.array([g[0] for g in G]);b=np.array([g[1] for g in G]); L,idx,d=params(a,b); be=min(beta_a(L,idx,d)[0],beta_b(L,idx,d)[0]); h=L[idx[0]];M=L[idx[1]]
    mS=solve([s[0] for s in S],[s[1] for s in S])[0].max(); aS=sum(s[1]-s[0] for s in S); B=(h-M)*mS+be*aS; hull=b[-1]-a[0]; e=[]
    for t in (4,8):
        n=int(hull*t*.7+26); prec=int(220+12*t*aS*hull); dl=delta(S,G,t,n,prec)[0]; e.append(-float(dl.log().mid()))
    A=((e[1]+.5*np.log(8))-(e[0]+.5*np.log(4)))/(2*np.pi*4); worst=max(worst,A/B); print(f"|S|={aS:.2f} ({len(S)}) Sigma lengths {np.round(L,2)} slope A~{A:.3f} bound {B:.3f} ratio {A/B:.3f} ; 2m(S)m(Sigma)={2*mS*solve(a,b)[0].max():.3f}",flush=True)
print('largest ratio',worst)
