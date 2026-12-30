# Curated by Paata Ivanisvili
# same test as circle.py (i), with refined nodes: the excess for one arc is a discretization effect and disappears; for two or more arcs the value is smaller
import numpy as np
from scipy.optimize import linprog
from circle_common import basis,TN
rng=np.random.default_rng(9)
def best(N,arcs,n):
    g=np.concatenate([(a+b)/2-(b-a)/2*np.cos(np.pi*np.arange(n+1)/n) for a,b in arcs]); A=basis(N,g); s=sum(b-a for a,b in arcs); m=0
    xs=np.concatenate([np.linspace(0,2*np.pi,48,endpoint=False),[(arcs[0][0]+arcs[-1][1])/2+np.pi]])
    for x in xs:
        r=linprog(-basis(N,np.array([x]))[0],A_ub=np.vstack([A,-A]),b_ub=np.ones(2*len(g)),bounds=(None,None),method='highs')
        if r.status==0: m=max(m,-r.fun)
    return m/TN(N,1/np.sin(s/4))
for N in (1,2,3,5,6):
    a=1.0; w=rng.uniform(.5,3); one=[best(N,[(a,a+w)],n) for n in (40,160,640)]
    two=[]
    for k in range(6):
        w1=rng.uniform(.1,w-.1); gap=10**rng.uniform(-2,0.2); two.append(best(N,[(a,a+w1),(a+w1+gap,a+w+gap)],160))
    print('N',N,'one arc, nodes 40/160/640:',np.round(one,5),' two arcs, max of 6:',round(max(two),5))
