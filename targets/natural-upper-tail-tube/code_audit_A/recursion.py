"""Curated by Paata Ivanisvili.
Evidence only, for Lemma 5.1, Step 3 of constructor_A.md: the extremal sequence g(0)=1, g(t+1)=min(g(t), w_{t+1} g(t)^theta), w_t = s/(log 16 + t log 2),
theta=(d-1)/(2d), for 70 values of s from log 16 to about 150.  Checks g(t) <= C_p w_t^p for t >= T and the explicit bound
sum g <= 1 + s/log 2 + C_p (1 + s/((p-1) log 2)), C_p = 2^(p^2), p = 2d/(d+1).
"""
import math
for d in (2,3,4,6):
    th=(d-1)/(2*d); p=1/(1-th); Cp=2**(p*p)
    worst=0; ok=True
    for i in range(0,70):
        s=math.log(16)*(1.06**i)
        g=1.0; S=1.0; t=0
        w=lambda t: s/(math.log(16)+t*math.log(2))
        T=next(t for t in range(10**7) if w(t)<=1)
        N=int(2000+60*s)
        for t in range(N):
            g=min(g,w(t+1)*g**th)          # extremal sequence for (5.3) and monotonicity
            S+=g
            if t+1>=T and g>Cp*w(t+1)**p*(1+1e-12): ok=False
        # tail of the majorant beyond N
        lam=math.log(16)+N*math.log(2); S+=Cp*s**p*lam**(1-p)/((p-1)*math.log(2))
        bound=1+s/math.log(2)+Cp*(1+s/((p-1)*math.log(2)))
        worst=max(worst,S/bound)
    print("d=%d p=%.3f C_p=%.3f: claim g<=C_p w^p for t>=T: %s; max (sum g)/(explicit bound) = %.3f"%(d,p,Cp,ok,worst))
