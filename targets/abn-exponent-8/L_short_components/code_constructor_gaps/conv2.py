# Curated by Paata Ivanisvili
# finite n: S = (0,.5)u(.68,1.18) (Boole flow through this S), T = 2S: E(s), slope/(2 pi|T|), second differences, E/s, E(2s)/(2E(s)).
import numpy as np
from conv import comps,eps0
a=np.array([0,.68]); b=np.array([.5,1.18]); sg=.5
# q = Prod (z-b)/(z-a), phi = sg(1+q)/(1-q): poles of phi where q = 1
A=np.poly(a); B=np.poly(b); D=np.poly1d(A-B); p=D.roots.real; num=np.poly1d(A+B); c=[-(sg*num(u)/D.deriv()(u)) for u in p]; off=0
# phi = sg*(A+B)/(A-B) = x - off - c/(x-p)
x0=.3; off=x0-sum(ck/(x0-pk) for ck,pk in zip(c,p))-sg*num(x0)/D(x0); print("p",p,"c",c,"off",off)
def S(s):
    from conv import preim
    A_=preim(-s+off,c,p); B_=preim(s+off,c,p); return list(zip(A_,B_))
print("S at s=.5:",S(.5)); T=[(0,1.),(1.36,2.36)]; tm=2.
ss=np.arange(.05,1.16,.05); E=np.array([-np.log(eps0(S(s),T)) for s in ss]); 
for i in range(1,len(ss)-1): print("s=%.2f n=%.2f E=%.4f E/(pi n)=%.4f slope/(2pi|T|)=%.4f E''/|T|^2=%.3f"%(ss[i],2*ss[i]*tm,E[i],E[i]/(np.pi*2*ss[i]*tm),(E[i+1]-E[i-1])/.1/(2*np.pi*tm),(E[i+1]+E[i-1]-2*E[i])/.0025/tm**2))
