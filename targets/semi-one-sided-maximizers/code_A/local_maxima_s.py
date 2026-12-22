# Curated by Paata Ivanisvili
"""Quotient max|v|^2/Psi_n(|v|^2) at local maxima of cost_mu(K) over measures of fixed mass, found by ascent from random starts (n <= 4, max K <= 20,
masses 0.37 to 12; runs for a fixed time).  Numerical evidence only."""
import time, warnings
from maxi import *
from smin_climb import psi
warnings.filterwarnings('ignore')
rng=np.random.default_rng(12); worst=[]; N=0
import time; t0=time.time()
while time.time()-t0<150:
    n=int(rng.integers(1,5)); top=int(rng.integers(n,21)); K=sorted(rng.choice(np.arange(1,top+1),n,replace=False).tolist()); M=float(np.exp(rng.uniform(-1,2.5)))
    J=int(rng.integers(1,min(top,7)+1)); t=rng.random(J); m=rng.dirichlet(np.ones(J))*M
    try: c,t,m=local(t,m,K,M)
    except Exception: continue
    v=solve(t,m,K); g=np.arange(256*max(K))/(256*max(K)); a=np.abs(val(v,g)); V2=a.max()**2
    at=np.abs(val(v,t))**2
    if at.min()<V2*(1-1e-4): continue       # not a critical point of the constrained problem (ascent not finished)
    N+=1; r=V2/psi(c,n); worst.append((r,K,round(M,3),len(t),round(V2/c,3)))
worst.sort(key=lambda x:-x[0]); print(N,'local maxima; largest V^2/Psi_n(c):')
for w in worst[:10]: print('  %.5f  K=%s M=%s atoms=%d U=%s'%w)
