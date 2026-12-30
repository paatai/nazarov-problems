# Curated by Paata Ivanisvili
# Independent test of Lemma 5 (cone): is there lambda >= 0 on C = R_1 u R_2 (angle om), p = e_2, with
#   psi(x) + int log((|x-Y|+eta)/|x-p|) dlambda(Y) <= -c'/|x-p|  on C\{p} and at the two points at infinity,
# psi = 2/T^2 on R_1, psi = -cs/(T(T+1)) + (1-2s)^+ (2/T^2+cs/(T(T+1))) on R_2 ?
import numpy as np, sys
from scipy.optimize import linprog
def pts(lo,n,hi=1e3):
    a=np.concatenate([[0.0],np.logspace(-3,np.log10(hi),n)])            # R_1
    d=np.logspace(np.log10(lo),0,n)
    s=np.concatenate([1-d,1+d,1+np.logspace(0,np.log10(hi),n//2)])
    s=np.unique(s[s>1e-12]); return a,s
def run(om,cs,lo,n=70,eta=None):
    e1=np.exp(1j*om); e2=1.0; p=1.0
    a,s=pts(lo,n); Y=np.concatenate([a*e1,s*e2]); 
    if eta is None: eta=lo*0.05
    af,sf=pts(lo*0.02,4*n,1e5); X=np.concatenate([af*e1,sf*e2]); side=np.concatenate([np.ones(len(af)),2*np.ones(len(sf))])
    sv=np.concatenate([af,sf]); T=np.abs(X-p); k=T>0; X,side,sv,T=X[k],side[k],sv[k],T[k]
    psi=np.where(side==1,2/T**2,-cs/(T*(T+1))+np.maximum(0,1-2*sv)*(2/T**2+cs/(T*(T+1))))
    A=T[:,None]*np.log((np.abs(X[:,None]-Y[None,:])+eta)/T[:,None]); b=-T*psi
    Ainf=np.array([eta-((Y-p)*np.conj(e1)).real, eta-((Y-p)*np.conj(e2)).real]); A=np.vstack([A,Ainf]); b=np.concatenate([b,[0,0]])
    # maximize c' <= 1
    c=np.zeros(len(Y)+1); c[-1]=-1; A=np.hstack([A,np.ones((len(b),1))])
    r=linprog(c,A_ub=A,b_ub=b,bounds=[(0,None)]*len(Y)+[(None,1.0)],method='highs')
    if r.status!=0: return r.status,None,None
    lam=r.x[:-1]; return r.status,r.x[-1],lam.sum()
if __name__=="__main__":
  for om in [np.pi/6,np.pi/2,2.6]:
      for cs,lo in [(0.6,1e-3),(0.4,1e-3),(0.4,1e-4),(0.3,1e-5)]:
          print("omega=%.3f cs=%.2f lo=%.0e  status,c',|lambda| ="%(om,cs,lo),run(om,cs,lo),flush=True)
