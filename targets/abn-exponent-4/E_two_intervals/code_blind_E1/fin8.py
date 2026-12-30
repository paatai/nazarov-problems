# Curated by Paata Ivanisvili
# all bounds in closed form; fixed D per region
import numpy as np
from fin import a,heights,HN
def beta(q): return 1-q if q<=.1 else 1-q/2
def Hlow(q,k): r=np.sqrt((q+k)/(1+k)); return np.pi/4*q/np.arctan(r)*beta(q)
def nlog(q,k,N=3000):
    tau=q/k; R=q+k/2; t=np.exp(-np.linspace(0,np.log(2*tau+1),N)); Lam=2*np.arcsinh(np.sqrt(2*tau+1))
    return (np.sqrt((1-q+k/2+t*R)*R*(1-t))-np.sqrt(q*(1-q+k))*np.arccosh(np.maximum(1/t,1))/Lam).max()
def conds(q,k,D,n):
    H=Hlow(q,k); r2=(q+k)/(1+k); Z2=max(H,r2); l=1+2*D; m=min(k,(1+k)*max(H-q,0)/(1-q)); A=a(D)
    if H<l*n: return -1
    return min(2*A*Z2/k,4*A*(Z2-l*n)/k,(2*A*H/m if m>0 else 99),(4*A*(H-l*n)/m if m>0 else 99))
if __name__=="__main__":
    ks=np.r_[np.geomspace(1e-9,.02,60),np.linspace(.02,.5,97)]; ts=np.r_[np.geomspace(1e-9,.02,40),np.linspace(.02,1,99)]
    for D in (.25,.27,.3,.33):
        w=min((conds(k*t,k,D,k*t/(2*a(k))),k,t) for k in ks for t in ts if k*t<=.5); print('A: D=',D,'min ratio (ratio,k,tau)',w)
    qs=np.r_[np.geomspace(1e-9,.02,40),np.linspace(.02,.5,97)]
    for lo,hi,Ds in ((1,3,(.1,.12,.15,.18)),(3,30,(.05,.08,.1,.12)),(30,1000,(.02,.03,.04,.06))):
        for D in Ds:
            w=min((conds(q,q/t,D,min(q/(2*a(q/t)),nlog(q,q/t))),q,t) for q in qs for t in np.geomspace(lo,hi,40) if q/t<=.5); print('B: tau in',(lo,hi),'D=',D,'min ratio (ratio,q,tau)',w)
    print('nlog >= n on a grid:',min(nlog(q,q/t)-heights(q,q/t)[1] for q in (.5,.3,.1,.01) for t in (1,2,5,20,100,1000) if q/t<=.5))
