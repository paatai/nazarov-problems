# Curated by Paata Ivanisvili
"""Short proof of (3.3) in Theorem 3 without cells (interval arithmetic only for the final numbers).  With q0 = 0.11, mu = 3/4+P(|G1G2|<q0)/4, Delta = E_d-E_{d-1}, b = Delta(1-S_d/(2 pi)):
q <= q0:  left side of (3.3) >= b - E(1-sqrt(1-(Delta(mu S_d-1)/E)^2));      q >= q0:  left side >= b + q0(1-mu)Delta S_d - E(1-sqrt(1-(Delta(S_d-1)/E)^2)),   E = E_{d-1}."""
from theorem3_own import *
ER,ED={},{}
for k in range(2,8): ER[k],ED[k]=maximum(E,dE,k,PI/2)[0],maximum(Es,dEs,k,PI/6)[0]
q0=I('0.11'); L=iv.log(q0/2); P=(2/PI)*q0*(-L-EUL+1)+(2/PI)*q0**3/12*(-L-EUL+I(4)/3)+I([0,'1e-6']); mu=I(3)/4+P/4     # P(X<q0)=(2/pi) int_0^q0 K_0; the terms k>=2 of the series are < 1e-6
import mpmath; print("P(X<0.11) in",mpmath.nstr(lo(P),7),mpmath.nstr(hi(P),7)," control:",2/mp.pi*mp.quad(lambda x: mp.besselk(0,x),[0,.01,.11]),"  mu <=",mpmath.nstr(hi(mu),6))
one=lambda E0,A: E0*(1-iv.sqrt(1-(A/E0)**2))
for d in range(3,8):
    S=2*iv.sqrt(I(d)) if d%2 else 2*I(d+1)/iv.sqrt(I(d+2))
    for n,T in (("R",ER),("diam",ED)):
        E0=T[d-1]; De=T[d]-E0; b=De*(1-S/(2*PI)); c1=b-one(E0,De*(mu*S-1)); c2=b+q0*(1-mu)*De*S-one(E0,De*(S-1)); c0=b-one(E0,De*(S-1))
        print("d=%d %-4s Delta=%.5f b=%.5f : q<=0.11: %.6f ; q>=0.11: %.6f ; with m'<=1 only: %.5f  %s"%(d,n,lo(De),lo(b),lo(c1),lo(c2),lo(c0),"OK" if lo(c1)>0 and lo(c2)>0 else "FAILS"))
