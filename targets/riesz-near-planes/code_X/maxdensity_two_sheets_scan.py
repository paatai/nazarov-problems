# Curated by Paata Ivanisvili
import numpy as np
from maxdensity_two_sheets import comp
from scipy.special import i0e
exp=np.exp
rg,wr=comp(np.linspace(0,1,41),8); v=(1-rg**2)**2
zs=np.unique(np.concatenate([[0],np.linspace(0.05,2.5,50),np.linspace(0.8,1.3,51)])); ts=exp(np.linspace(np.log(2e-5),np.log(60),130))
Pv=np.zeros((zs.size,ts.size))
for i,z in enumerate(zs):
    for k,t in enumerate(ts): Pv[i,k]=np.sum(wr*rg*v*exp(-(rg-z)**2/(2*t))*i0e(rg*z/t))/t if t>3e-4 else (1-z*z)**2*(z<1)
Z,T=np.meshgrid(zs,ts,indexing='ij')
def PH(al,be,ga): return al/(al+T)*exp(-Z**2/(2*(al+T)))-ga*(al/be)*be/(be+T)*exp(-Z**2/(2*(be+T)))
pen=Pv/(2*T)
def sgn(t):
    x,w=comp([0,0.5,1],20); return np.sum(w*x*(1-x*x)*(x*x/t-1)*exp(-x*x/(2*t)))
print("sign function (needs <0):",[(t,round(sgn(t),4)) for t in (0.2,0.25,0.3,0.35,0.4,0.6,1,1.5)])
res=[]
for al in np.linspace(0.05,1.2,24):
  for be in al*np.array([1.2,1.5,2,3,5,8]):
    for ga in (1.05,1.1,1.2,1.3,1.5,2,3):
      rc2=2*np.log(be/(ga*al))/(1/al-1/be)
      if rc2<=0 or rc2>0.9: continue
      A=PH(al,be,ga); q=np.where(A>0,A/np.maximum(pen,1e-300),0); q=np.where((Z>=1)&(A<=0),0,q)
      i,k=np.unravel_index(np.argmax(q),q.shape)
      if i==0 and 0.25<ts[k]<8: 
          off=q[zs>0.2].max()/q[i,k]
          res.append((ts[k],al,be,ga,1/q[i,k],np.sqrt(rc2),off))
res.sort(); print(len(res)); 
for r in res[::max(1,len(res)//25)]: print("t0=%.3f al=%.3f be=%.3f ga=%.2f lam=%.3f rc=%.3f ratio_off=%.3f"%r)
