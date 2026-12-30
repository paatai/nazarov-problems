# Curated by Paata Ivanisvili
from vlp import *
for s,E in ((2.,[(.5,1.)]),(0.,[(.5,1.)])):
    v,sol=solve(E,s,R=4.,h0=.025,h1=.125,cplx=True,verbose=True); print(s,E,v,flush=True)
