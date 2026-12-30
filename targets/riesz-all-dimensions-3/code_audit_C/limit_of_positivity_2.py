# Curated by Paata Ivanisvili
# Hostile audit of constructor_C.md: threshold of kappa for positive measures on arrays of equal clusters (run in this folder; floating point, not used in any proof)
import numpy as np, importlib.util, io, contextlib, warnings
warnings.filterwarnings('ignore')
src=open('limit_of_positivity.py').read().split('print(" lambda')[0]
exec(src)
for lam in [5,6,7,7.5,8,8.5,9,10]:
    b,a=worst(lam,.999*lam); print("kappa=0.999(s-1): s=%g min %.4f at (L,c)=(%.3f,%.4f)"%(2*lam+1,b,*a))
for lam in [10,15,20,30,50,100,200,500]:
    lo,hi=.5,.999
    for _ in range(12):
        m=(lo+hi)/2; b,a=worst(lam,m*lam)
        if b>0: lo=m
        else: hi=m
    print("s=%g: arrays stay positive up to kappa/(s-1) about %.3f, (kappa-s/2)=%.2f"%(2*lam+1,lo,lo*2*lam-lam-.5))
