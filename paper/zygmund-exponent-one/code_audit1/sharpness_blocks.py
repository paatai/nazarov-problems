# Curated by Paata Ivanisvili
# own check of Proposition 1.2: R(Lambda)=1 for the union of the first blocks (exact integers), and the constants of Step 1
import math
P=[3,5,7,11,13,17,19,23,29,31,37]
def S(p): return [2*p*k+(k*k%p) for k in range(p)]
b=1; L=[]; D=[]
for p in P:
    Di=2*p*p*b; B=[2*Di+b*l for l in S(p)]; assert min(B)>=2*Di and max(B)<3*Di; L+=B; b=3*Di+1
seen={}
bad=0
for x in L:
    for y in L:
        if x>y:
            d=x-y
            if d in seen: bad+=1
            seen[d]=(x,y)
print('blocks',len(P),'elements',len(L),'differences',len(seen),'repeated',bad)
# constants: |J_p| bounds and (8.1): e^{2(p-1)}/(p|J_p|) >= e^{2p}
for p in P+[10007]:
    J=(p-1)/(2*math.pi*math.e**2*p*p)
    assert 1/(3*math.pi*math.e**2*p)<=J*(1+1e-12) and J<=1/(2*math.pi*math.e**2*p) and 1/(p*J)>=math.e**2
print('constants ok')
# Taylor bound checked with high precision for small p: c_l = signed inverse Vandermonde weights
from mpmath import mp, mpf, exp, pi
mp.dps=80
for p in (3,5,7,11,13):
    s=S(p); c=[mpf(1)/mp.fprod([mpf(x-y) for y in s if y!=x]) for x in s]; nn=mp.sqrt(sum(t*t for t in c)); c=[t/nn for t in c]
    J=mpf(p-1)/(4*pi*mp.e**2*p*p); m=max(abs(sum(ci*mp.expjpi(2*l*x) for ci,l in zip(c,s))) for x in [J*k/200 for k in range(201)])
    print(p,'max|f_p| on J_p / bound:',mp.nstr(m/(mp.sqrt(p)*mp.e**(-(p-1))),5))
