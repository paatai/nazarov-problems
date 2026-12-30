# Curated by Paata Ivanisvili
# adversarial test of Lemma S' (threshold rule): maximize (1-s)|J|+2(1+h)sup_{Sigma\J}u subject to 2max u>1/(1+h), |Sigma|=1
import numpy as np
from scipy.optimize import differential_evolution
from comb2 import comb
def cost(x,h,s,v,nl,nr):
    n=nl+nr; w=np.exp(x[:n]);g=np.exp(x[n:]); main=1-w.sum()
    if main<.4: return 0.
    S=[(0.,main)]
    for i in range(nr): a=S[-1][1]+g[i];S.append((a,a+w[i]))
    for i in range(nl): b=S[0][0]-g[nr+i];S.insert(0,(b-w[nr+i],b))
    try: H=comb(S)[0]
    except Exception: return 0.
    if not np.all(np.isfinite(H)) or 2*H.max()>1.0005: return 0.
    pen=max(0.,1/(1+h)-2*H.max())
    T=[j for j in range(len(S)) if H[j]>v]
    if not T: return 0.
    J=S[T[-1]][1]-S[T[0]][0]; out=[H[j] for j in range(len(S)) if j<T[0] or j>T[-1]]
    return -((1-s)*J+2*(1+h)*(max(out) if out else 0))+40*pen
for h,s,v in ((.0366,.193,.055),(.02,.164,.048)):
    for nl,nr in ((0,1),(1,1),(0,2),(1,2)):
        n=nl+nr; r=differential_evolution(cost,[(-7,-.8)]*n+[(-7,1.)]*n,args=(h,s,v,nl,nr),maxiter=60,popsize=12,seed=2,tol=1e-8); print('h',h,'comps left/right',nl,nr,'max cost %.4f'%(-r.fun),np.round(np.exp(r.x),4),flush=True)
