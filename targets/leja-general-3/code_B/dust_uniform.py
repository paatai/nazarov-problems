# Curated by Paata Ivanisvili
# uniformity in the level: min and max of J/(j rho^{-s}), J = kernel of -L^{1+s}, rho(z,w) = mu(smallest cluster containing z and w)
import numpy as np
from dust_check import gen
def rho(mu,m):
    n=len(mu); R=np.zeros((n,n)); idx=np.arange(n)
    # cantor() builds the points so that the index in base 4 lists the digits from the last generation (fast) to the first (slow)
    # P -> concatenation over (a,b) of P + shift: the slow digit is the LAST appended generation = smallest scale; so clusters = residues modulo 4^k
    for k in range(m-1,-1,-1):   # clusters of generation k : same first k digits = same residue mod 4^k ; go from fine to coarse
        lab=idx%(4**k); W=np.bincount(lab,weights=mu,minlength=4**k); same=lab[:,None]==lab[None,:]; R=np.where((R==0)&same,W[lab][:,None],R)
    np.fill_diagonal(R,np.nan); return R
if __name__=="__main__":
  for q in (0.2,0.25,0.33,0.45):
      for m in (3,4,5):
          P,mu,M,A0,L,fun=gen(q,m,0); n=len(P); R=rho(mu,m); off=~np.eye(n,dtype=bool); j=A0/np.outer(mu,mu); out=[]
          out.append('j rho^2 in [%.2f, %.2f]'%((j*R*R)[off].min(),(j*R*R)[off].max()))
          for s in (0.005,0.02,0.05,0.1):
              J=-fun(1+s)/mu[None,:]; J=(J+J.T)/2; x=(J/(j*R**(-s)))[off]; out.append('s=%.3f: [%.2f, %.2f]'%(s,x.min(),x.max()))
          print('ratio %.2f n=%d: %s'%(q,n,'; '.join(out)),flush=True)
