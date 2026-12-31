# Curated by Paata Ivanisvili
# the case with quotient 1.005 of t4.py at larger t (Sigma = interval: the bound is exact by Phragmen-Lindeloef)
import numpy as np
from expo2 import pointwise
from jplus import bound
from t4 import merge
x1=.0137; N=[(.55,.7)]; u,E,P=bound(x1,N,[(.5,.8,.15)],[]); P=merge(P); S=[(-.5,.5)]+N
def L(ts): return np.array([pointwise(S,P,[(-.5,.5)],float(t),[x1],Amax=.75)[0][0] for t in ts])
for ts in ((7,9,11,13,15),(14,17,20,23,26),(24,28,32,36,40)):
    v=L(ts); print(ts,'slope/bound',round(np.polyfit(2*np.pi*np.array(ts,float),v,1)[0]/(u+E),4),flush=True)
