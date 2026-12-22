# Curated by Paata Ivanisvili
# Test of the constant in Lemma 1 (evidence only): for the rotating kernels e^{iN th}/r^2 in the plane the LP value t_min of lemma1_lp.py
# for increasing N; it should decrease with N (the modulus of continuity gets worse), but stay positive.
import numpy as np, lemma1_lp as L
for N in (1,2,3,5,8,12):
    L.KER['rot']=lambda x,y,r,th,N=N:(np.cos(N*th)/r**2,np.sin(N*th)/r**2)
    print('N=%d'%N,'t_min (grid 11, 13): %.2e %.2e'%(L.run(5,6,'rot','lemma1')[0],L.run(6,6,'rot','lemma1')[0]),flush=True)
# without the family of truncations (only the smallest a): t_min can be much smaller or 0
for name in ('beurling e^{-2i th}/r^2','rotating e^{7i th}/r^2'):
    print('one truncation only |',name,'| %.2e %.2e'%(L.run(5,6,name,'lemma1',onea=True)[0],L.run(6,6,name,'lemma1',onea=True)[0]),flush=True)
