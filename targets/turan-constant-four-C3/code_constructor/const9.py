# Curated by Paata Ivanisvili
# constants for the absolute constant 9: Y=5, R=3/4, v<=log 21
import numpy as np
from scipy.integrate import quad
from onept import Jcost
Y=5.; R=.75; v=np.log(21.)
ell=lambda r: np.log(.5+r) if r>.5 else 0.
kap=lambda r:(r*r-Y*Y)/(r*r+Y*Y)**2/np.pi
w1=lambda r:2*Y*r/(r*r+Y*Y)**2/np.pi
def layer(w,lo,hi,side,n=20000):
    rs=np.concatenate([np.linspace(lo,min(hi,6*Y),40001),np.geomspace(min(hi,6*Y),hi,8000)[1:]]) if hi>6*Y else np.linspace(lo,hi,40001)
    W=w(rs); k=W.argmax(); top=W[k]; lv=(np.arange(n)+.5)/n*top; ex=0.
    r1=np.interp(lv,W[:k+1],rs[:k+1]) if k>0 else np.full(n,lo); r2=np.interp(-lv,-W[k:],rs[k:])
    for a0,b0 in zip(r1,r2):
        if side=='sym': J=[(.5-b0,.5+b0)]
        elif side=='left': J=[(.5-b0,.5-a0)]
        else: J=[(.5+a0,.5+b0)]
        for a,b in J: ex+=(b-a)*max(0.,Jcost(a,b))*top/n
    return ex
O_out=2*Y*quad(lambda r:kap(r)*ell(r),Y,np.inf,limit=400)[0]; In=Y*layer(lambda r:np.maximum(-kap(r),0),0,Y,'sym')
O_in=2*Y*quad(lambda r:-kap(r)*ell(r),.5,Y,limit=400)[0]; Ex=Y*(layer(lambda r:np.maximum(kap(r),0),Y,4000.,'left')+layer(lambda r:np.maximum(kap(r),0),Y,4000.,'right'))
O1=Y*quad(lambda r:w1(r)*ell(r),.5,np.inf,limit=400)[0]; I1=Y*max(layer(w1,0,4000.,'left'),layer(w1,0,4000.,'right'))
cup=v/np.pi+O_out+In; clow=v/np.pi+O_in+Ex; r=v/np.pi+O1+I1; A1=np.hypot(max(cup,clow),r)
q=np.sqrt(.25+Y*Y)/((R-.5)*np.sqrt(R*R+Y*Y)); k0=np.sqrt(.25+Y*Y)/np.pi*quad(lambda r:1/((r-.5)*np.sqrt(r*r+Y*Y)),R,np.inf,limit=400)[0]
print("O_out %.4f In %.5f O_in %.4f Ex %.4f O1 %.4f I1 %.4f"%(O_out,In,O_in,Ex,O1,I1)); print("c_up %.4f c_low %.4f r %.4f A1 %.4f q %.4f kappa0 %.4f"%(cup,clow,r,A1,q,k0))
tau=(np.arange(4000)+.5)/4000
def Theta(s,e,A1=A1):
    mu=1+s*R/np.pi-e; B=A1/Y+mu/Y+e*q+s*k0; return np.log(np.sqrt(4*mu*mu/tau**2+s*s)+B).mean()-.5*np.log(1+s*s/4)
best=max((Theta(s,e),s,e) for s in np.concatenate([np.linspace(0,8,161),np.geomspace(8,1e5,60)]) for e in np.linspace(0,1+s*R/np.pi,26))
print("max Theta %.5f at s=%.3f e=%.3f ; log 9 = %.5f, exp=%.4f"%(best[0],best[1],best[2],np.log(9),np.exp(best[0])))
for A in (1.8,2.,2.2,2.4): print(A,max((Theta(s,e,A),s,e) for s in np.linspace(0,8,81) for e in np.linspace(0,1+s*R/np.pi,11)))
print([ (s,round(max(Theta(s,e) for e in np.linspace(0,1+s*R/np.pi,26)),4)) for s in (0,.5,1,1.5,2,2.5,3,4,6,10,100,1e4)])
