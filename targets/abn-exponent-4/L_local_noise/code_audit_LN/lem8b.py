# Curated by Paata Ivanisvili
# Lemma 8 with accurate quadrature (graded Gauss panels, tail by the 1/x^2 expansion); n=1 must give equality
import numpy as np, sys
import os; sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','E_two_intervals','code_blind_E1'))
from k4test_f import mart
gx,gw=np.polynomial.legendre.leggauss(12)
def panels(p):  # integrate over panels p[i],p[i+1]
    m=(p[1:]+p[:-1])/2; h=(p[1:]-p[:-1])/2; return (m[:,None]+h[:,None]*gx).ravel(),(h[:,None]*gw).ravel()
rng=np.random.default_rng(2); res={1:[],2:[],3:[],4:[]}
for it in range(400):
    n=int(rng.integers(1,5)); ln=10**rng.uniform(-1,.5,n); gp=10**rng.uniform(-1.5,.7,n-1); H,xi,L,R=mart(list(ln),list(gp)); S=ln.sum(); s=10**rng.uniform(-1.5,1.5); D=10**rng.uniform(-1.5,1.5); I=0
    def f(side,i,z):   # point at distance z right of R[i] (side=1) or left of L[i] (side=-1)
        x=(R[i]+z) if side==1 else (L[i]-z); lg=np.zeros_like(z)
        for j in range(n):
            lg+=np.log(np.abs(x-xi[j]))-.5*np.log(np.where((side==1)&(j==i),z,np.abs(x-R[j])))-.5*np.log(np.where((side==-1)&(j==i),z,np.abs(x-L[j])))
        return np.minimum(s,.5*D*np.expm1(lg))
    grid=np.r_[0,np.geomspace(1e-14,1,900)]
    for i in range(n-1):
        z,w=panels(grid*gp[i]/2); I+=(w*f(1,i,z)).sum()+(w*f(-1,i+1,z)).sum()
    big=np.r_[0,np.geomspace(1e-14,1e5,1800)]*S; z,w=panels(big); q1=f(1,n-1,z);q2=f(-1,0,z); I+=(w*(q1+q2)).sum()+(q1[-1]+q2[-1])*z[-1]
    res[n].append((np.sqrt(s*(s+D))*S-(s*S+I))/(np.sqrt(s*(s+D))*S))
for n in res: print('components',n,'cases',len(res[n]),'min relative (right-left):',min(res[n]),'max',max(res[n]))
