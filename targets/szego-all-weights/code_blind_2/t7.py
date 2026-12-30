# Curated by Paata Ivanisvili
"""Lemma 5 for A=(2-y)^4: H_A(t^2 u(tj)) = t^11 (E+O(t)), u=+-c exp(-X^2); and the effect of w=-(u')^2/32."""
import mpmath as mp
from hA import *
from t1 import run
A4=poly_from_factors([[2,-1]]*4)
for sc in [1,-1,3,-3]:
    r=[]; rc=[]
    for t in ['0.1','0.05','0.025']:
        h=run(A4,t,False,sc); hc=run(A4,t,True,sc); T=mp.mpf(t)
        r.append(mp.nstr(h/T**11,9)); rc.append(mp.nstr((h-hc)/T**11,7))
    print(sc,'H/t^11',r,' (H-H_corrected)/t^11',rc,' predicted',mp.nstr(mp.mpf(256)/2048*sc**4*mp.mpf(12)/32*mp.sqrt(mp.pi),7))
