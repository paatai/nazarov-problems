# Curated by Paata Ivanisvili
# d=infinity, family F=(q^2-r^2) S(p;q^2+r^2), S = Gaussian mixture <-> v on [0,inf), Psi(z)=Laplace transform of v.
# coefficient of (y.z)^l has multiplier (up to a positive factor) J_l(tau)=Re[4 l Psi(z-2) - z Psi(z)], z=s+l-1-i tau.
import numpy as np, sys
from scipy.optimize import linprog
s=float(sys.argv[1]); deg=int(sys.argv[2]) if len(sys.argv)>2 else 2
taus=np.concatenate([[0,1e-2,3e-2,0.1],np.linspace(0.2,30,120),np.geomspace(31,1e4,40)])
Ls=list(range(0,30))+[35,40,50,70,100,200,500,1000,10000]
alphas=np.unique(np.concatenate([np.linspace(-(s-2)+0.05,2,25),np.linspace(2,30,40),np.geomspace(31,1000,15)]))
def basis(z):
    cols=[1/(z+a) for a in alphas]+[z**j for j in range(deg+1)]
    return np.array(cols)
rows=[];wt=[]
for l in Ls:
    z=s+l-1-1j*taus
    B=np.real(4*l*(basis(z-2) if l>0 else 0*basis(z)) - z*basis(z))
    sc=np.abs(B).max(axis=0)
    rows.append((B/sc).T); wt.append(np.where(l==1,(1+taus)**-6.0,0.0))
A=np.vstack(rows);W=np.concatenate(wt)
cs=np.abs(A).max(axis=0);A=A/cs
n=A.shape[1]
r=linprog(np.r_[np.zeros(n),-1],A_ub=np.hstack([-A,W[:,None]]),b_ub=np.zeros(len(A)),bounds=[(-1,1)]*n+[(None,1)],method='highs-ds')
print('s',s,'deg',deg,'status',r.status,'delta',None if r.x is None else r.x[-1])
