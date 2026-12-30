# Curated by Paata Ivanisvili
# Hostile audit of constructor_C.md, Section 10 of the report: comparison of the exponents (floating point).
import numpy as np
rng=np.random.default_rng(0); bad=0
for _ in range(200000):
    s=rng.uniform(2.001,60); k=rng.uniform(1.0001,s-1.0001) if s>2.01 else 1.0005
    b=(s-1+k)/2; d=(s+1-k)/2
    G=b/(2*d) if k>2 else min(b/(2*d),k-1)
    ok = G<=k+1e-12 and G<b and (G<=b/(d+1)+1e-12 if k>2 else True) and d>1 and (k-1)/b<1 and 2-1/(2*d)-(k-1)/b>0 and 2-(k-2)/b>0
    bad+= (not ok)
print("violations of G<=min(kappa,beta,beta/(delta+1)) and of the signs of the powers of A:",bad)
def Gall(s):
    if s<=3: return s-2
    if s<=5: return (s-1)/2
    if s<=7: return (s+3)/(2*(s-3))
    return (3*s-1)/(2*(s+1))
def bstar(s):
    a=np.linspace(1e-6,1/s-1e-6,200001); return (a/(1+(s-a)*(1+(2+a)*(s-2)/(1-a*s)))).max()
print("  s   all large R (new)  (s-1)/2   sheet (8)(ii)   sheet (a) 2k/(3s+3-2k)   s/2   upper limit v1, v2")
for s in [2.5,3,3.5,4,4.5,5,6,7,8,10,15,30]:
    k=int(np.ceil(s)); 
    v1=(s+1)/2 if s>=7 else min(4,s+.5-np.sqrt(s+.25)); v2=s-1 if s<=5 else ((s+3)/2 if s<7 else (3*s-1)/4)
    print("%5.1f  %8.3f %12.3f %12.4f %14s %14.2f %10.2f %6.2f"%(s,Gall(s),(s-1)/2,bstar(s),("%.3f"%(2*k/(3*s+3-2*k)) if k!=s else "-"),s/2,v1,v2))
