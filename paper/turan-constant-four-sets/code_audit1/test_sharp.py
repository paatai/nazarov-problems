# Curated by Paata Ivanisvili
# Remark 5.1: for p = (1-e^{iSt})^m, S = 2 pi M, and E = {|sin(pi M t)| <= sin(pi d/2)} the difference log|p(x0)| - mean_E log|p| equals m*beta(d),
# and every single step of the scheme (Lemma 2.5) costs beta(d): so the costs do occur in all steps at the same time.
import numpy as np
from math import comb
from scipy.integrate import quad
beta=lambda d: quad(lambda v:-np.log(np.sin(np.pi*v/2)),0,d,limit=200)[0]/d
def run(m,M,d,G=2000000):
    t=(np.arange(G)+.3819)/G; S0=2*np.pi*M; E=np.abs(np.sin(np.pi*M*t))<=np.sin(np.pi*d/2); x0=1/(2*M)
    lam=S0*np.arange(m+1); c=np.array([(-1)**j*comb(m,j) for j in range(m+1)],complex); ev=lambda lam,c,x: sum(a*np.exp(1j*l*x) for a,l in zip(c,lam))
    D=lambda lam,c: np.log(abs(ev(lam,c,x0)))-np.log(np.abs(ev(lam,c,t[E]))).mean()
    out=[D(lam,c)]; tot=out[0]; costs=[]
    while len(lam)>1:
        S=lam[-1]-lam[0]; best=max((abs(ev(np.delete(lam,k),np.delete(1j*(lam-lam[k])*c,k),x0)),k) for k in (0,len(lam)-1)); k=best[1]
        c1=np.delete(1j*(lam-lam[k])*c,k); l1=np.delete(lam,k); costs.append(D(lam,c)-D(l1,c1)); lam,c=l1,c1
    return E.mean(),tot,costs
for m,M,d in ((4,50,.3),(3,40,.1),(3,60,.7)):
    e,tot,co=run(m,M,d); print('m=%d d=%.1f |E|=%.4f  D=%.4f  m*beta=%.4f  drops of D in the steps: %s  beta=%.4f'%(m,d,e,tot,m*beta(d),' '.join('%.4f'%x for x in co),beta(d)))
