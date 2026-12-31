# Curated by Paata Ivanisvili
# hill climbing: maximise u2/min(beta_a,beta_b) and max u/((h-M)/2+min beta) over cluster configurations (S = interval)
import numpy as np, sys
from mart import solve
from attack import params,beta_a,beta_b
def score(gaps,lens,mode):
    x=0.0; a=[];b=[]
    for i,l in enumerate(lens):
        a.append(x); b.append(x+l); x+=l+(gaps[i] if i<len(gaps) else 0)
    a=np.array(a);b=np.array(b); L,idx,d=params(a,b); H,_=solve(a,b,tol=11); be=min(beta_a(L,idx,d)[0],beta_b(L,idx,d)[0]); h=L[idx[0]];M=L[idx[1]]
    return H[idx[1:]].max()/be if mode==0 else (H.max()/((h-M)/2+be) if h>1.3*M and be>.15*h else H[idx[1:]].max()/be*0.0)
rng=np.random.default_rng(int(sys.argv[1])); best=[0,0]; cfg=[None,None]
for mode in (0,1):
    for start in range(14):
        P=int(rng.integers(2,10)); ll=rng.normal(0,1.2,P); lg=rng.normal(0,1.2,P-1); s=score(np.exp(lg),np.exp(ll),mode); st=.5
        for it in range(260):
            l2=ll+st*rng.normal(0,1,P)*(rng.random(P)<.5); g2=lg+st*rng.normal(0,1,P-1)*(rng.random(P-1)<.5)
            if max(l2.max(),g2.max())-min(l2.min(),g2.min())>7: continue
            s2=score(np.exp(g2),np.exp(l2),mode)
            if s2>s: s,ll,lg=s2,l2,g2
            else: st=max(st*.985,.03)
        if s>best[mode]: best[mode]=s;cfg[mode]=(np.round(np.exp(ll),3),np.round(np.exp(lg),3))
print('best u2/beta',best[0],cfg[0]); print('best pair ratio (h>1.3M, beta>.15h)',best[1],cfg[1])
