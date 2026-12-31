# Curated by Paata Ivanisvili
# four point identity behind (C1): off-diagonal part = sum of weighted AM-GM defects
import numpy as np
rng=np.random.default_rng(1); worst=0
for _ in range(20000):
    a=rng.uniform(.02,1); al,be,ga,de=np.exp(rng.normal(size=4)*rng.choice([.3,2]))
    def F(x,y,z): # x^{1+a}[(A1-B1)(aA2+B2)+(A2-B2)(aA1+B1)]
        r,s=y/x,z/x; A1,A2,B1,B2=1-r,1-s,1-r**a,1-s**a
        return x**(1+a)*((A1-B1)*(a*A2+B2)+(A2-B2)*(a*A1+B1))
    S=F(al,be,ga)+F(be,al,de)+F(ga,de,al)+F(de,ga,be); m=be*ga; k=al*de
    R=2*((al**(a-1)+de**(a-1))*(a*m+(1-a)*k-m**a*k**(1-a))+(be**(a-1)+ga**(a-1))*(a*k+(1-a)*m-k**a*m**(1-a)))
    worst=max(worst,abs(S-R)/(abs(R)+al**(1+a)+be**(1+a)+ga**(1+a)+de**(1+a)))
print("max relative deviation",worst)
