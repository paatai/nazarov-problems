# Curated by Paata Ivanisvili
# upper bound for int_0^inf e^{-x} log|Phi|dx if Phi = Q'-is, |Q'(z)|<=1/Im z, |Phi|>=s/2 in H:  LP over points z=x+iy: sum A_j P_{z_j}(x) >= e^{-x} 1_{x>0}, minimise sum A_j log((s+1/y_j)/(s/2)) ; bound = log(s/2)+min
import numpy as np
from scipy.optimize import linprog
c4=np.log(4)
X=np.unique(np.concatenate([np.linspace(0,1,161),np.linspace(1,6,161),np.linspace(6,14,60)]))
px=np.concatenate([np.linspace(-.6,3,55),np.linspace(3.2,10,24)]); py=np.geomspace(.01,6,26); P=np.array([(a,b) for a in px for b in py])
K=(P[:,1]/np.pi)/((X[:,None]-P[:,0])**2+P[:,1]**2)
for kap in (1.,1.5,2.):
    print("|Q'|<=%.1f/y:"%kap,end=' ')
    for s in (.5,1.,1.5,2.,3.,4.,6.,10.,20.,50.):
        cost=np.log((s+kap/P[:,1])/(s/2)); r=linprog(cost,A_ub=-K,b_ub=-np.exp(-X),bounds=[(0,None)]*len(P),method='highs')
        need=c4+.5*np.log(c4**2+s*s/4); print("s=%g: %.3f (need<%.3f)"%(s,np.log(s/2)+r.fun,need),end='; ')
    print()
